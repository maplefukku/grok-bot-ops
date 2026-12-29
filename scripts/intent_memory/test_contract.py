#!/usr/bin/env python3
from __future__ import annotations

import os
import sys
import unittest
from datetime import datetime, timedelta, timezone
from pathlib import Path

_SCRIPTS = Path(__file__).resolve().parents[1]
if str(_SCRIPTS) not in sys.path:
    sys.path.insert(0, str(_SCRIPTS))

from intent_memory import (  # noqa: E402
    EDGE_URL_KEYS,
    FEELING_TTL_DAYS,
    HUMAN_DELETE_ACTORS,
    HUMAN_KINDS,
    HUMAN_WRITE_ACTORS,
    READ_ACL,
    AtomDraft,
    ContractError,
    DeleteAclHold,
    IngestOff,
    Kind,
    MemoryStore,
    ReadAclHold,
    Source,
    WriteAclHold,
)
from intent_memory.trend_log import drafts_from_trend_log  # noqa: E402

ROOT = Path(__file__).resolve().parents[2]
SCHEMA = ROOT / "docs" / "intent-memory" / "schema.sql"
FAR_FUTURE = datetime(2100, 1, 1, tzinfo=timezone.utc)
PAST = datetime(2020, 1, 1, tzinfo=timezone.utc)
NOW = datetime(2026, 9, 4, tzinfo=timezone.utc)


def _draft(**kwargs) -> AtomDraft:
    values = dict(
        kind=Kind.INTENT,
        tags=("fleet",),
        body="body",
        actor="pdm",
        embedding=(1.0, 0.0, 0.0, 0.0),
        source=Source.HUMAN,
    )
    values.update(kwargs)
    return AtomDraft(**values)


class TestIsolation(unittest.TestCase):
    def test_by_tags_human_never_returns_bot_row_even_when_tags_match(self):
        store = MemoryStore()
        store.append(
            _draft(tags=("fleet", "lock"), body="human lock", embedding=(1.0, 0.0))
        )
        store.seed_fixture(
            _draft(
                kind=Kind.CRITIQUE_BOT,
                source=Source.BOT,
                tags=("fleet", "lock"),
                body="bot lock",
                actor="bot",
                embedding=(0.0, 1.0),
            )
        )
        rows = store.by_tags(("fleet", "lock"), source=Source.HUMAN, reader="planner")
        self.assertTrue(rows)
        self.assertTrue(all(atom.source is Source.HUMAN for atom in rows))
        self.assertTrue(all(atom.kind is not Kind.CRITIQUE_BOT for atom in rows))
        self.assertTrue(all(atom.body != "bot lock" for atom in rows))

    def test_similar_human_never_returns_bot_row_even_when_bot_vector_is_closer(self):
        store = MemoryStore()
        query = (1.0, 0.0, 0.0)
        human = store.append(
            _draft(tags=("fleet",), body="far human", embedding=(0.0, 1.0, 0.0))
        )
        store.seed_fixture(
            _draft(
                kind=Kind.CRITIQUE_BOT,
                source=Source.BOT,
                tags=("fleet",),
                body="near bot",
                actor="bot",
                embedding=(1.0, 0.0, 0.0),
            )
        )
        rows = store.similar(query, source=Source.HUMAN, reader="planner", limit=5)
        self.assertEqual([atom.id for atom in rows], [human.id])
        self.assertTrue(all(atom.source is Source.HUMAN for atom in rows))
        self.assertTrue(all(atom.body != "near bot" for atom in rows))


class TestIngest(unittest.TestCase):
    def test_append_rejects_critique_bot(self):
        store = MemoryStore()
        with self.assertRaises(IngestOff):
            store.append(
                _draft(
                    kind=Kind.CRITIQUE_BOT,
                    source=Source.BOT,
                    body="bot critique",
                    actor="bot",
                )
            )

    def test_append_rejects_source_bot(self):
        store = MemoryStore()
        with self.assertRaises(IngestOff):
            store.append(_draft(source=Source.BOT, actor="bot"))

    def test_seed_fixture_inserts_bot_critique_for_isolation_tests(self):
        store = MemoryStore()
        atom = store.seed_fixture(
            _draft(
                kind=Kind.CRITIQUE_BOT,
                source=Source.BOT,
                tags=("fleet",),
                body="seeded bot",
                actor="bot",
                embedding=(0.0, 1.0, 0.0, 0.0),
            )
        )
        self.assertIs(atom.kind, Kind.CRITIQUE_BOT)
        self.assertIs(atom.source, Source.BOT)
        human_rows = store.by_tags(("fleet",), source=Source.HUMAN, reader="planner")
        bot_rows = store.by_tags(("fleet",), source=Source.BOT, reader="pdm")
        self.assertEqual(human_rows, [])
        self.assertEqual([row.id for row in bot_rows], [atom.id])


class TestTtl(unittest.TestCase):
    def test_expired_feeling_omitted_from_reads(self):
        store = MemoryStore()
        store.append(
            _draft(
                kind=Kind.FEELING,
                tags=("mood",),
                body="stale feeling",
                embedding=(1.0, 0.0),
                expires_at=PAST,
            )
        )
        live = store.append(
            _draft(
                kind=Kind.FEELING,
                tags=("mood",),
                body="live feeling",
                embedding=(0.0, 1.0),
                expires_at=NOW + timedelta(days=1),
            )
        )
        tagged = store.by_tags(("mood",), source=Source.HUMAN, reader="planner", now=NOW)
        near = store.similar((0.0, 1.0), source=Source.HUMAN, reader="planner", limit=5, now=NOW)
        self.assertEqual([atom.body for atom in tagged], ["live feeling"])
        self.assertEqual([atom.id for atom in near], [live.id])

    def test_critique_human_visible_when_now_is_far_future(self):
        store = MemoryStore()
        atom = store.append(
            _draft(
                kind=Kind.CRITIQUE_HUMAN,
                tags=("fail",),
                body="human critique stays",
                embedding=(1.0, 0.0),
            )
        )
        self.assertIsNone(atom.expires_at)
        tagged = store.by_tags(("fail",), source=Source.HUMAN, reader="planner", now=FAR_FUTURE)
        near = store.similar((1.0, 0.0), source=Source.HUMAN, reader="planner", limit=5, now=FAR_FUTURE)
        self.assertEqual([row.id for row in tagged], [atom.id])
        self.assertEqual([row.id for row in near], [atom.id])

    def test_feeling_default_ttl_is_90_days(self):
        store = MemoryStore()
        created = datetime(2026, 1, 1, tzinfo=timezone.utc)
        atom = store.append(
            _draft(
                kind=Kind.FEELING,
                tags=("mood",),
                body="default ttl",
                embedding=(1.0, 0.0),
                created_at=created,
            )
        )
        self.assertEqual(FEELING_TTL_DAYS, 90)
        self.assertEqual(atom.expires_at, created + timedelta(days=90))


class TestTagsAndPairing(unittest.TestCase):
    def test_tag_filter_is_exact_names_and(self):
        store = MemoryStore()
        both = store.append(
            _draft(tags=("fleet", "lock"), body="both", embedding=(1.0, 0.0, 0.0))
        )
        store.append(
            _draft(tags=("fleet",), body="fleet-only", embedding=(0.0, 1.0, 0.0))
        )
        store.append(
            _draft(tags=("lock",), body="lock-only", embedding=(0.0, 0.0, 1.0))
        )
        store.append(
            _draft(
                tags=("fleet-ops", "lock"),
                body="near name",
                embedding=(1.0, 1.0, 0.0),
            )
        )
        rows = store.by_tags(("fleet", "lock"), source=Source.HUMAN, reader="planner")
        self.assertEqual([atom.id for atom in rows], [both.id])
        fleet = store.by_tags(("fleet",), source=Source.HUMAN, reader="planner")
        self.assertEqual({atom.body for atom in fleet}, {"both", "fleet-only"})
        with self.assertRaises(ContractError):
            store.by_tags((), source=Source.HUMAN, reader="planner")

    def test_pairing_critique_bot_iff_source_bot(self):
        store = MemoryStore()
        with self.assertRaises(ContractError):
            store.seed_fixture(
                _draft(
                    kind=Kind.CRITIQUE_BOT,
                    source=Source.HUMAN,
                    body="mismatched critique_bot",
                )
            )
        ok = store.seed_fixture(
            _draft(
                kind=Kind.CRITIQUE_BOT,
                source=Source.BOT,
                body="paired bot",
                actor="bot",
            )
        )
        self.assertIs(ok.source, Source.BOT)

    def test_pairing_other_kinds_iff_source_human(self):
        others = (
            Kind.INTENT,
            Kind.DECISION,
            Kind.BELIEF,
            Kind.FEELING,
            Kind.CRITIQUE_HUMAN,
        )
        for kind in others:
            with self.subTest(kind=kind):
                store = MemoryStore()
                extra = {}
                if kind is Kind.FEELING:
                    extra["expires_at"] = NOW + timedelta(days=90)
                with self.assertRaises(ContractError):
                    store.seed_fixture(
                        _draft(
                            kind=kind,
                            source=Source.BOT,
                            body="mismatched human-kind",
                            actor="bot",
                            **extra,
                        )
                    )


class TestNoNetwork(unittest.TestCase):
    def test_fixture_vectors_no_openai_client_or_api_key(self):
        os.environ.pop("OPENAI_API_KEY", None)
        for name in ("openai", "httpx", "requests"):
            self.assertNotIn(name, sys.modules)
        store = MemoryStore()
        store.append(_draft(embedding=(1.0, 0.0)))
        rows = store.similar((1.0, 0.0), source=Source.HUMAN, reader="planner", limit=1)
        self.assertEqual(len(rows), 1)
        for name in ("openai", "httpx", "requests"):
            self.assertNotIn(name, sys.modules)
        contract_path = Path(__file__).with_name("contract.py")
        source = contract_path.read_text(encoding="utf-8")
        self.assertNotIn("openai", source.lower())
        self.assertNotIn("OpenAI", source)


class TestSchemaSql(unittest.TestCase):
    def test_schema_sql_encodes_extension_table_source_and_checks(self):
        text = SCHEMA.read_text(encoding="utf-8")
        self.assertIn("CREATE EXTENSION", text)
        self.assertIn("vector", text)
        self.assertIn("intent_atom", text)
        self.assertRegex(text, r"\bsource\b")
        lower = text.lower()
        pairing_ok = (
            "intent_atom_pairing" in lower
            or ("critique_bot" in lower and "source" in lower)
        )
        feeling_ok = "intent_atom_feeling" in lower or (
            "feeling" in lower and "expires_at" in lower
        )
        critique_ok = (
            "intent_atom_critique_human" in lower or "critique_human" in lower
        )
        self.assertTrue(pairing_ok, "schema must encode pairing")
        self.assertTrue(feeling_ok, "schema must encode feeling expiry")
        self.assertTrue(critique_ok, "schema must encode critique_human")
        self.assertIn("cardinality(requested) >= 1", text)
        self.assertIn("related_ids uuid[]", text)
        self.assertNotRegex(text, r"\bsource_url\s+text\b")
        self.assertNotRegex(text, r"\bgithub_url\s+text\b")
        self.assertNotRegex(text, r"\bgb_url\s+text\b")


class TestReadApiShape(unittest.TestCase):
    def test_by_tags_and_similar_require_source(self):
        store = MemoryStore()
        with self.assertRaises(TypeError):
            store.by_tags(("fleet",))
        with self.assertRaises(TypeError):
            store.similar((1.0, 0.0), limit=1)
        with self.assertRaises(TypeError):
            store.by_tags(("fleet",), source=Source.HUMAN)
        with self.assertRaises(TypeError):
            store.similar((1.0, 0.0), source=Source.HUMAN, limit=1)


class TestCli(unittest.TestCase):
    def test_cli_similar_human_default_omits_closer_bot_row(self):
        import json
        import subprocess

        proc = subprocess.run(
            [
                sys.executable,
                str(ROOT / "scripts" / "intent_memory" / "read.py"),
                "--vector",
                "1",
                "0",
                "0",
                "0",
                "--n",
                "5",
                "--fixture",
                str(ROOT / "scripts" / "intent_memory" / "fixtures.json"),
            ],
            check=True,
            capture_output=True,
            text=True,
        )
        rows = json.loads(proc.stdout)
        self.assertTrue(rows)
        self.assertTrue(all(row["source"] == "human" for row in rows))
        self.assertTrue(all(row["kind"] != "critique_bot" for row in rows))
        self.assertTrue(
            all(row["body"] != "Bot row must not leak into human reads." for row in rows)
        )


class TestHumanIngest(unittest.TestCase):
    def test_append_accepts_each_human_kind(self):
        for kind in HUMAN_KINDS:
            with self.subTest(kind=kind):
                store = MemoryStore()
                extra = {}
                if kind is Kind.FEELING:
                    extra["expires_at"] = NOW + timedelta(days=90)
                atom = store.append(_draft(kind=kind, body=kind.value, **extra))
                self.assertIs(atom.source, Source.HUMAN)
                self.assertIs(atom.kind, kind)
                rows = store.by_tags(
                    ("fleet",), source=Source.HUMAN, reader="planner", now=NOW
                )
                self.assertEqual([row.id for row in rows], [atom.id])

    def test_human_kinds_exclude_critique_bot(self):
        self.assertNotIn(Kind.CRITIQUE_BOT, HUMAN_KINDS)


class TestEdges(unittest.TestCase):
    def test_related_ids_and_body_url_fields_round_trip(self):
        store = MemoryStore()
        related = "11111111-1111-1111-1111-111111111111"
        atom = store.append(
            _draft(
                body="edge body",
                related_ids=(related,),
                source_url="https://example.com/primary",
                github_url="https://github.com/maplefukku/grok-bot-ops/issues/18#issuecomment-5543719022",
                gb_url="https://github.com/maplefukku/grok-bot-ops/issues/18",
            )
        )
        self.assertEqual(atom.related_ids, (related,))
        self.assertEqual(atom.source_url, "https://example.com/primary")
        self.assertEqual(
            atom.github_url,
            "https://github.com/maplefukku/grok-bot-ops/issues/18#issuecomment-5543719022",
        )
        self.assertEqual(
            atom.gb_url, "https://github.com/maplefukku/grok-bot-ops/issues/18"
        )
        for key in EDGE_URL_KEYS:
            self.assertIn(f"{key}:", atom.body)
        tagged = store.by_tags(("fleet",), source=Source.HUMAN, reader="planner")
        self.assertEqual(tagged[0].source_url, atom.source_url)

    def test_fixture_human_filter_keeps_url_edges(self):
        import json
        import subprocess

        proc = subprocess.run(
            [
                sys.executable,
                str(ROOT / "scripts" / "intent_memory" / "read.py"),
                "--tags",
                "fleet",
                "lock",
                "--n",
                "5",
                "--fixture",
                str(ROOT / "scripts" / "intent_memory" / "fixtures.json"),
            ],
            check=True,
            capture_output=True,
            text=True,
        )
        rows = json.loads(proc.stdout)
        self.assertTrue(rows)
        self.assertTrue(all(row["source"] == "human" for row in rows))
        self.assertTrue(all(row["kind"] != "critique_bot" for row in rows))
        self.assertTrue(any(row.get("source_url") for row in rows))
        self.assertTrue(any(row.get("related_ids") for row in rows))


class TestTrendLogDryRun(unittest.TestCase):
    def test_trend_log_maps_to_bot_decision_and_append_rejects(self):
        text = (ROOT / "docs" / "decisions" / "trend-log.md").read_text(
            encoding="utf-8"
        )
        drafts = drafts_from_trend_log(text)
        self.assertTrue(drafts)
        store = MemoryStore()
        for draft in drafts:
            self.assertIs(draft.kind, Kind.DECISION)
            self.assertIs(draft.source, Source.BOT)
            self.assertEqual(draft.actor, "bot:Planner")
            self.assertIn("trend-adopt", draft.tags)
            self.assertIn("source_url:", draft.body)
            self.assertIsNone(draft.expires_at)
            with self.assertRaises(IngestOff):
                store.append(draft)
        self.assertEqual(store.by_tags(("trend-adopt",), source=Source.HUMAN, reader="planner"), [])

    def test_trend_log_cli_dry_run_prints_bot_drafts_only(self):
        import json
        import subprocess

        proc = subprocess.run(
            [
                sys.executable,
                str(ROOT / "scripts" / "intent_memory" / "trend_log.py"),
                "--dry-run",
                "--path",
                str(ROOT / "docs" / "decisions" / "trend-log.md"),
            ],
            check=True,
            capture_output=True,
            text=True,
        )
        rows = json.loads(proc.stdout)
        self.assertTrue(rows)
        self.assertTrue(all(row["source"] == "bot" for row in rows))
        self.assertTrue(all(row["kind"] == "decision" for row in rows))


def _disposition(**kwargs):
    from adv_closer import Kind as ThemeKind
    from adv_closer import Skip, Theme, ThreadRef, Url
    from intent_memory.disposition import Disposition

    values = dict(
        thread=ThreadRef(
            "https://github.com/maplefukku/sauna-master/pull/297#discussion_r3952453491"
        ),
        theme=Theme(file="leftover/GFM GazeSweep", lines=None, kind=ThemeKind.SECURITY),
        claim="TeX color",
        disposition="reject",
        verdict=Skip(
            reason="quiet-test の SoT は fleet WRAP である",
            ref=Url("https://github.com/maplefukku/sauna-master/pull/297"),
        ),
    )
    reason = kwargs.pop("reason", None)
    ref = kwargs.pop("ref", None)
    if reason is not None or ref is not None:
        values["verdict"] = Skip(
            reason=reason or values["verdict"].reason,
            ref=Url(ref or values["verdict"].ref),
        )
    values.update(kwargs)
    return Disposition(**values)


BOUNDARY = "https://github.com/maplefukku/grok-bot-ops/issues/140"


class TestDispositionDryRun(unittest.TestCase):
    def test_given_each_disposition_when_mapped_then_bot_closer_decision_and_append_ingest_off(
        self,
    ):
        from intent_memory.disposition import (
            CLOSER_ACTOR,
            DISPOSITIONS,
            draft_from_disposition,
        )

        self.assertEqual(DISPOSITIONS, ("reject", "oos", "invalid"))
        store = MemoryStore()
        for disposition in DISPOSITIONS:
            with self.subTest(disposition=disposition):
                draft = draft_from_disposition(
                    _disposition(disposition=disposition, ref=BOUNDARY)
                )
                self.assertIs(draft.kind, Kind.DECISION)
                self.assertIs(draft.source, Source.BOT)
                self.assertEqual(draft.actor, CLOSER_ACTOR)
                self.assertEqual(
                    draft.tags,
                    ("adv", f"disposition:{disposition}", "product:sauna-master"),
                )
                self.assertIn(
                    "theme: leftover/GFM GazeSweep × security × TeX color", draft.body
                )
                self.assertIsNone(draft.expires_at)
                with self.assertRaises(IngestOff):
                    store.append(draft)
        self.assertEqual(store.by_tags(("adv",), source=Source.BOT, reader="pdm"), [])
        self.assertEqual(store.by_tags(("adv",), source=Source.HUMAN, reader="pdm"), [])

    def test_given_closer_draft_when_human_approves_then_append_keeps_acl(self):
        from dataclasses import replace

        from intent_memory.disposition import draft_from_disposition

        draft = draft_from_disposition(_disposition())
        store = MemoryStore()
        for actor in ("pdm", "user"):
            with self.subTest(actor=actor):
                atom = store.append(replace(draft, source=Source.HUMAN, actor=actor))
                self.assertEqual(atom.actor, actor)
                self.assertEqual(
                    atom.source_url,
                    "https://github.com/maplefukku/sauna-master/pull/297#discussion_r3952453491",
                )
        for actor in ("planner", "bot:Closer", ""):
            with self.subTest(actor=actor):
                with self.assertRaises(WriteAclHold):
                    store.append(replace(draft, source=Source.HUMAN, actor=actor))
        with self.assertRaises(IngestOff):
            store.append(replace(draft, actor="pdm"))

    def test_given_same_thread_in_files_and_discussion_form_when_mapped_then_first_wins(
        self,
    ):
        from intent_memory.disposition import drafts_from_dispositions

        first = _disposition(
            thread="https://github.com/maplefukku/sauna-master/pull/297/files#r4028777512",
            disposition="oos",
            ref=BOUNDARY,
        )
        later = _disposition(
            thread=" https://github.com/maplefukku/sauna-master/pull/297#discussion_r4028777512 ",
            claim="TeX color again",
        )
        cased = _disposition(
            thread="https://github.com/Maplefukku/Sauna-Master/pull/297/files/0a1b2c#r4028777512",
            claim="TeX color cased",
        )
        filtered = _disposition(
            thread="https://github.com/maplefukku/sauna-master/pull/297/files?w=1#r4028777512",
            claim="TeX color whitespace filter",
        )
        filtered_sha = _disposition(
            thread="https://github.com/maplefukku/sauna-master/pull/297/files/"
            + "a" * 40
            + "?w=1&diff=split#r4028777512",
            claim="TeX color filter at sha",
        )
        drafts = drafts_from_dispositions([first, later, cased, filtered, filtered_sha])
        self.assertEqual(len(drafts), 1)
        self.assertEqual(drafts[0].tags[1], "disposition:oos")
        self.assertEqual(
            drafts[0].source_url,
            "https://github.com/maplefukku/sauna-master/pull/297#discussion_r4028777512",
        )

    def test_given_bad_records_when_building_then_contract_error(self):
        from adv_closer import ContractError as CloserContractError
        from adv_closer import Kind as ThemeKind
        from adv_closer import Theme

        cases = {
            "oos without boundary issue": dict(disposition="oos"),
            "reject ref not a url": dict(ref="not-a-url"),
            "invalid ref not a url": dict(disposition="invalid", ref="see thread"),
            "unknown disposition": dict(disposition="wontfix"),
            "issue url as thread": dict(thread=BOUNDARY),
            "two sentence reason": dict(reason="一文目。二文目"),
            "multi-line claim": dict(claim="a\nb"),
            "empty claim": dict(claim=" "),
            "reason smuggles edge line": dict(
                reason="ok\ntheme: other/** × style × spoofed\ngb_url: https://example.invalid/x"
            ),
            "glob smuggles edge line": dict(
                theme=Theme(
                    file="g\nsource_url: https://example.invalid/x",
                    lines=None,
                    kind=ThemeKind.SECURITY,
                )
            ),
            "glob leading newline": dict(
                theme=Theme(
                    file="\ngb_url: https://example.invalid/x",
                    lines=None,
                    kind=ThemeKind.SECURITY,
                )
            ),
            "glob trailing carriage return": dict(
                theme=Theme(file="g\r", lines=None, kind=ThemeKind.SECURITY)
            ),
            "reason leading newline": dict(reason="\ngb_url: https://example.invalid/x"),
            "claim trailing newline": dict(claim="TeX color\n"),
            "reason is an edge line": dict(reason="gb_url: https://example.invalid/x"),
            "reason is a theme line": dict(reason="theme: other/** × style × spoofed"),
        }
        for name, kwargs in cases.items():
            with self.subTest(case=name):
                with self.assertRaises(CloserContractError):
                    _disposition(**kwargs)

    def test_given_mapped_draft_when_parse_theme_then_glob_kind_claim_round_trip(self):
        from intent_memory.disposition import ThemeLine, draft_from_disposition, parse_theme

        draft = draft_from_disposition(_disposition(claim="TeX color × MathML"))
        self.assertEqual(
            parse_theme(draft.body),
            ThemeLine("leftover/GFM GazeSweep", "security", "TeX color × MathML"),
        )
        self.assertFalse(parse_theme(draft.body).pending)

    def test_given_seed_placeholder_when_parse_theme_then_pending_with_claim(self):
        from intent_memory.disposition import ThemeLine, parse_theme

        parsed = parse_theme("WONTFIX\ntheme: 未取得 × 未取得 × quiet-test の SoT")
        self.assertEqual(parsed, ThemeLine("未取得", "未取得", "quiet-test の SoT"))
        self.assertTrue(parsed.pending)
        self.assertIsNone(parse_theme("WONTFIX\nsource_url: https://x/y"))

    def test_given_malformed_theme_or_glob_when_parsed_or_built_then_contract_error(self):
        from adv_closer import ContractError as CloserContractError
        from adv_closer import Kind as ThemeKind
        from adv_closer import Theme
        from intent_memory.disposition import parse_theme

        bodies = {
            "two parts": "theme: a × style",
            "unknown kind": "theme: a × typo × claim",
            "empty claim": "theme: a × style ×  ",
            "two theme lines": "theme: a × style × c\ntheme: b × style × d",
        }
        for name, body in bodies.items():
            with self.subTest(body=name):
                with self.assertRaises(CloserContractError):
                    parse_theme(body)
        for glob in ("未取得", "a × b"):
            with self.subTest(glob=glob):
                with self.assertRaises(CloserContractError):
                    _disposition(theme=Theme(file=glob, lines=None, kind=ThemeKind.STYLE))

    def test_given_records_file_when_cli_dry_run_then_bot_drafts_only(self):
        import json
        import subprocess
        import tempfile

        records = [
            {
                "thread": "https://github.com/maplefukku/sauna-master/pull/297#discussion_r4029228334",
                "glob": "leftover/GFM GazeSweep",
                "kind": "security",
                "claim": "UBA/RLO + ruby/MathML",
                "disposition": "oos",
                "reason": "同ドメインの cousin は boundary issue に畳む",
                "ref": BOUNDARY,
            }
        ]
        with tempfile.NamedTemporaryFile("w", suffix=".json", delete=False) as handle:
            json.dump(records, handle)
        proc = subprocess.run(
            [
                sys.executable,
                str(ROOT / "scripts" / "intent_memory" / "disposition.py"),
                "--dry-run",
                "--path",
                handle.name,
            ],
            check=True,
            capture_output=True,
            text=True,
        )
        os.unlink(handle.name)
        rows = json.loads(proc.stdout)
        self.assertEqual(len(rows), 1)
        self.assertEqual(rows[0]["source"], "bot")
        self.assertEqual(rows[0]["actor"], "bot:Closer")
        self.assertEqual(
            rows[0]["tags"], ["adv", "disposition:oos", "product:sauna-master"]
        )


class TestHumanActorAllowlist(unittest.TestCase):
    def test_pdm_append_planner_and_kanshi_human_read_keep_isolation(self):
        store = MemoryStore()
        pdm = store.append(
            _draft(
                tags=("fleet", "lock"),
                body="pdm lock for planner and kanshi",
                actor="pdm",
                embedding=(1.0, 0.0, 0.0),
            )
        )
        store.seed_fixture(
            _draft(
                kind=Kind.CRITIQUE_BOT,
                source=Source.BOT,
                tags=("fleet", "lock"),
                body="bot lock",
                actor="bot",
                embedding=(0.0, 1.0, 0.0),
            )
        )
        store.seed_fixture(
            _draft(
                kind=Kind.CRITIQUE_BOT,
                source=Source.BOT,
                tags=("fleet", "lock"),
                body="bot planner lock",
                actor="bot:Planner",
                embedding=(1.0, 0.0, 0.0),
            )
        )
        planner_rows = store.by_tags(("fleet", "lock"), source=Source.HUMAN, reader="planner")
        kanshi_rows = store.similar(
            (1.0, 0.0, 0.0), source=Source.HUMAN, reader="kanshi", limit=5
        )
        self.assertEqual([atom.id for atom in planner_rows], [pdm.id])
        self.assertEqual([atom.id for atom in kanshi_rows], [pdm.id])
        self.assertEqual(pdm.actor, "pdm")
        self.assertTrue(all(atom.body != "bot lock" for atom in planner_rows))
        self.assertTrue(all(atom.body != "bot planner lock" for atom in kanshi_rows))

    def test_user_appends_feeling_and_ttl_still_applies(self):
        store = MemoryStore()
        atom = store.append(
            _draft(
                kind=Kind.FEELING,
                tags=("mood",),
                body="user feeling",
                actor="user",
                embedding=(1.0, 0.0),
                created_at=NOW,
            )
        )
        self.assertEqual(atom.actor, "user")
        self.assertEqual(atom.expires_at, NOW + timedelta(days=FEELING_TTL_DAYS))
        self.assertEqual(
            [row.id for row in store.by_tags(("mood",), source=Source.HUMAN, reader="planner", now=NOW)],
            [atom.id],
        )
        self.assertEqual(
            store.by_tags(("mood",), source=Source.HUMAN, reader="planner", now=FAR_FUTURE), []
        )

    def test_seed_fixture_inserts_bot_and_bot_planner_actors(self):
        store = MemoryStore()
        bot = store.seed_fixture(
            _draft(
                kind=Kind.CRITIQUE_BOT,
                source=Source.BOT,
                body="seeded bot",
                actor="bot",
                embedding=(0.0, 1.0, 0.0, 0.0),
            )
        )
        planner = store.seed_fixture(
            _draft(
                kind=Kind.CRITIQUE_BOT,
                source=Source.BOT,
                body="seeded bot planner",
                actor="bot:Planner",
                embedding=(1.0, 0.0, 0.0, 0.0),
            )
        )
        self.assertEqual(bot.actor, "bot")
        self.assertEqual(planner.actor, "bot:Planner")
        human_rows = store.by_tags(("fleet",), source=Source.HUMAN, reader="planner")
        bot_rows = store.by_tags(("fleet",), source=Source.BOT, reader="pdm")
        self.assertEqual(human_rows, [])
        self.assertEqual({row.id for row in bot_rows}, {bot.id, planner.id})


class TestPostgresWrap(unittest.TestCase):
    def test_runbook_and_compose_wrap_official_pgvector(self):
        runbook = ROOT / "docs" / "intent-memory" / "postgres.md"
        compose = ROOT / "docs" / "intent-memory" / "docker-compose.yml"
        recipe = ROOT / "docs" / "intent-memory" / "read-recipe.md"
        text = runbook.read_text(encoding="utf-8")
        yml = compose.read_text(encoding="utf-8")
        recipe_text = recipe.read_text(encoding="utf-8")
        self.assertIn("CREATE EXTENSION", text)
        self.assertIn("pgvector/pgvector", text)
        self.assertIn("https://github.com/pgvector/pgvector", text)
        self.assertIn("pgvector/pgvector:pg18-trixie", yml)
        self.assertIn("./schema.sql", yml)
        self.assertNotIn("neo4j", text.lower())
        self.assertNotIn("mem0", text.lower())
        self.assertIn("by_tags", recipe_text)
        self.assertIn("similar", recipe_text)
        self.assertIn("Planner dry-run", recipe_text)
        self.assertIn("RecallMemory", recipe_text)
        self.assertIn("WriteAclHold", recipe_text)
        self.assertIn("ReadAclHold", recipe_text)
        self.assertIn("DeleteAclHold", recipe_text)
        self.assertIn("Q2", recipe_text)
        self.assertIn("Source.HUMAN", recipe_text)
        self.assertIn("source=human", recipe_text)


class TestWriteAcl(unittest.TestCase):
    def test_given_pdm_human_intent_when_append_then_row_is_stored(self):
        store = MemoryStore()
        atom = store.append(
            _draft(
                kind=Kind.INTENT,
                source=Source.HUMAN,
                actor="pdm",
                body="pdm intent",
            )
        )
        self.assertEqual(atom.actor, "pdm")
        self.assertIs(atom.kind, Kind.INTENT)
        self.assertIs(atom.source, Source.HUMAN)
        self.assertEqual(atom.body, "pdm intent")
        rows = store.by_tags(("fleet",), source=Source.HUMAN, reader="planner")
        self.assertEqual([row.id for row in rows], [atom.id])

    def test_given_user_human_decision_when_append_then_row_is_stored(self):
        store = MemoryStore()
        atom = store.append(
            _draft(
                kind=Kind.DECISION,
                source=Source.HUMAN,
                actor="user",
                body="user decision",
            )
        )
        self.assertEqual(atom.actor, "user")
        self.assertIs(atom.kind, Kind.DECISION)
        self.assertIs(atom.source, Source.HUMAN)
        self.assertEqual(atom.body, "user decision")
        rows = store.by_tags(("fleet",), source=Source.HUMAN, reader="planner")
        self.assertEqual([row.id for row in rows], [atom.id])

    def test_given_planner_human_intent_when_append_then_write_acl_hold_and_store_empty(
        self,
    ):
        store = MemoryStore()
        with self.assertRaises(WriteAclHold) as ctx:
            store.append(
                _draft(
                    kind=Kind.INTENT,
                    source=Source.HUMAN,
                    actor="planner",
                    body="planner intent",
                )
            )
        self.assertIn("HITL PARK", str(ctx.exception))
        self.assertEqual(store.by_tags(("fleet",), source=Source.HUMAN, reader="planner"), [])

    def test_given_human_source_bot_actor_when_append_then_write_acl_hold_and_store_empty(
        self,
    ):
        store = MemoryStore()
        with self.assertRaises(WriteAclHold) as ctx:
            store.append(
                _draft(
                    kind=Kind.INTENT,
                    source=Source.HUMAN,
                    actor="bot",
                    body="spoofed bot actor",
                )
            )
        self.assertIn("HITL PARK", str(ctx.exception))
        self.assertEqual(store.by_tags(("fleet",), source=Source.HUMAN, reader="planner"), [])

    def test_given_empty_actor_when_append_then_write_acl_hold_and_store_empty(self):
        store = MemoryStore()
        with self.assertRaises(WriteAclHold) as ctx:
            store.append(
                _draft(
                    kind=Kind.INTENT,
                    source=Source.HUMAN,
                    actor="",
                    body="empty actor",
                )
            )
        self.assertIn("HITL PARK", str(ctx.exception))
        self.assertEqual(store.by_tags(("fleet",), source=Source.HUMAN, reader="planner"), [])

    def test_given_trend_log_shaped_draft_when_append_then_ingest_off_not_write_acl_hold(
        self,
    ):
        store = MemoryStore()
        with self.assertRaises(IngestOff) as ctx:
            store.append(
                _draft(
                    kind=Kind.DECISION,
                    source=Source.BOT,
                    actor="bot:Planner",
                    body="trend-log shaped",
                )
            )
        self.assertNotIsInstance(ctx.exception, WriteAclHold)
        self.assertEqual(str(ctx.exception), "bot ingest is off")
        self.assertEqual(store.by_tags(("fleet",), source=Source.HUMAN, reader="planner"), [])
        self.assertEqual(store.by_tags(("fleet",), source=Source.BOT, reader="pdm"), [])

    def test_given_critique_bot_draft_when_seed_fixture_then_bot_row_is_stored(self):
        store = MemoryStore()
        atom = store.seed_fixture(
            _draft(
                kind=Kind.CRITIQUE_BOT,
                source=Source.BOT,
                tags=("fleet",),
                body="seeded bot",
                actor="bot",
                embedding=(0.0, 1.0, 0.0, 0.0),
            )
        )
        self.assertIs(atom.kind, Kind.CRITIQUE_BOT)
        self.assertIs(atom.source, Source.BOT)
        self.assertEqual(atom.actor, "bot")
        self.assertEqual(atom.body, "seeded bot")
        self.assertEqual(store.by_tags(("fleet",), source=Source.HUMAN, reader="planner"), [])
        bot_rows = store.by_tags(("fleet",), source=Source.BOT, reader="pdm")
        self.assertEqual([row.id for row in bot_rows], [atom.id])

    def test_given_each_human_kind_when_append_with_actor_pdm_then_row_is_stored(self):
        for kind in HUMAN_KINDS:
            with self.subTest(kind=kind):
                store = MemoryStore()
                extra = {}
                if kind is Kind.FEELING:
                    extra["expires_at"] = NOW + timedelta(days=90)
                atom = store.append(
                    _draft(kind=kind, actor="pdm", body=kind.value, **extra)
                )
                self.assertEqual(atom.actor, "pdm")
                self.assertIs(atom.source, Source.HUMAN)
                self.assertIs(atom.kind, kind)
                self.assertEqual(atom.body, kind.value)
                rows = store.by_tags(
                    ("fleet",), source=Source.HUMAN, reader="planner", now=NOW
                )
                self.assertEqual([row.id for row in rows], [atom.id])

    def test_given_read_recipe_when_opened_then_names_q2_allowlist_and_write_acl_hold(
        self,
    ):
        recipe_text = (
            ROOT / "docs" / "intent-memory" / "read-recipe.md"
        ).read_text(encoding="utf-8")
        self.assertIn("Q2", recipe_text)
        self.assertIn("`pdm`", recipe_text)
        self.assertIn("`user`", recipe_text)
        self.assertIn("WriteAclHold", recipe_text)
        self.assertIn("HITL PARK", recipe_text)
        self.assertIn("seed_fixture", recipe_text)

    def test_given_schema_sql_when_read_then_bot_actor_rows_remain_representable(self):
        text = SCHEMA.read_text(encoding="utf-8")
        self.assertNotIn("actor IN ('pdm','user')", text)
        self.assertNotRegex(text, r"CHECK\s*\(\s*actor\s+IN")
        self.assertIn("actor text NOT NULL", text)


class TestReadAcl(unittest.TestCase):
    def test_given_pdm_human_intent_when_planner_reads_by_tags_human_then_row_is_returned(
        self,
    ):
        store = MemoryStore()
        atom = store.append(
            _draft(
                kind=Kind.INTENT,
                source=Source.HUMAN,
                actor="pdm",
                body="pdm intent for planner",
            )
        )
        rows = store.by_tags(("fleet",), source=Source.HUMAN, reader="planner")
        self.assertEqual([row.id for row in rows], [atom.id])

    def test_given_seeded_critique_bot_when_planner_reads_bot_then_hold_and_pdm_gets_the_row(
        self,
    ):
        store = MemoryStore()
        atom = store.seed_fixture(
            _draft(
                kind=Kind.CRITIQUE_BOT,
                source=Source.BOT,
                tags=("fleet",),
                body="seeded bot",
                actor="bot",
                embedding=(0.0, 1.0, 0.0, 0.0),
            )
        )
        with self.assertRaises(ReadAclHold) as ctx:
            store.by_tags(("fleet",), source=Source.BOT, reader="planner")
        self.assertIn("HITL HOLD", str(ctx.exception))
        rows = store.by_tags(("fleet",), source=Source.BOT, reader="pdm")
        self.assertEqual([row.id for row in rows], [atom.id])

    def test_given_bot_and_pdm_rows_when_kanshi_similar_then_bot_hold_and_human_returns_pdm(
        self,
    ):
        store = MemoryStore()
        pdm = store.append(
            _draft(
                tags=("fleet",),
                body="pdm human",
                actor="pdm",
                embedding=(1.0, 0.0, 0.0),
            )
        )
        store.seed_fixture(
            _draft(
                kind=Kind.CRITIQUE_BOT,
                source=Source.BOT,
                tags=("fleet",),
                body="seeded bot",
                actor="bot",
                embedding=(0.0, 1.0, 0.0),
            )
        )
        with self.assertRaises(ReadAclHold):
            store.similar((1.0, 0.0, 0.0), source=Source.BOT, reader="kanshi", limit=5)
        rows = store.similar(
            (1.0, 0.0, 0.0), source=Source.HUMAN, reader="kanshi", limit=5
        )
        self.assertEqual([row.id for row in rows], [pdm.id])

    def test_given_pdm_and_user_when_they_read_bot_then_seeded_bot_row_is_returned(
        self,
    ):
        store = MemoryStore()
        atom = store.seed_fixture(
            _draft(
                kind=Kind.CRITIQUE_BOT,
                source=Source.BOT,
                tags=("fleet",),
                body="seeded bot",
                actor="bot",
                embedding=(0.0, 1.0, 0.0, 0.0),
            )
        )
        for reader in ("pdm", "user"):
            with self.subTest(reader=reader):
                tagged = store.by_tags(("fleet",), source=Source.BOT, reader=reader)
                near = store.similar(
                    (0.0, 1.0, 0.0, 0.0),
                    source=Source.BOT,
                    reader=reader,
                    limit=5,
                )
                self.assertEqual([row.id for row in tagged], [atom.id])
                self.assertEqual([row.id for row in near], [atom.id])

    def test_given_unknown_readers_when_by_tags_human_or_bot_then_read_acl_hold(
        self,
    ):
        store = MemoryStore()
        store.append(_draft(body="pdm human"))
        store.seed_fixture(
            _draft(
                kind=Kind.CRITIQUE_BOT,
                source=Source.BOT,
                tags=("fleet",),
                body="seeded bot",
                actor="bot",
            )
        )
        for reader in ("bot", "bot:Planner", "", "trend-log"):
            self.assertNotIn(reader, READ_ACL)
            for source in (Source.HUMAN, Source.BOT):
                with self.subTest(reader=reader, source=source):
                    with self.assertRaises(ReadAclHold):
                        store.by_tags(("fleet",), source=source, reader=reader)

    def test_given_reader_cli_when_by_tags_then_human_row_and_bot_hold(self):
        store = MemoryStore()
        atom = store.append(_draft(body="pdm human", actor="pdm"))
        store.seed_fixture(
            _draft(
                kind=Kind.CRITIQUE_BOT,
                source=Source.BOT,
                tags=("fleet",),
                body="seeded bot",
                actor="bot",
            )
        )
        rows = store.by_tags(("fleet",), source=Source.HUMAN, reader="cli")
        self.assertEqual([row.id for row in rows], [atom.id])
        with self.assertRaises(ReadAclHold):
            store.by_tags(("fleet",), source=Source.BOT, reader="cli")

    def test_given_empty_tags_and_planner_bot_when_by_tags_then_read_acl_hold_not_contract_error(
        self,
    ):
        store = MemoryStore()
        with self.assertRaises(ReadAclHold) as ctx:
            store.by_tags((), source=Source.BOT, reader="planner")
        self.assertIn("HITL HOLD", str(ctx.exception))
        self.assertNotIsInstance(ctx.exception, ContractError)

    def test_given_write_acl_when_planner_appends_then_write_acl_hold(self):
        store = MemoryStore()
        with self.assertRaises(WriteAclHold) as ctx:
            store.append(_draft(actor="planner"))
        self.assertIn("HITL PARK", str(ctx.exception))

    def test_given_cli_when_source_bot_then_exit_2_and_pdm_sees_bot_and_planner_human(
        self,
    ):
        import json
        import subprocess

        read_py = str(ROOT / "scripts" / "intent_memory" / "read.py")
        fixture = str(ROOT / "scripts" / "intent_memory" / "fixtures.json")
        held = subprocess.run(
            [
                sys.executable,
                read_py,
                "--tags",
                "fleet",
                "lock",
                "--n",
                "5",
                "--fixture",
                fixture,
                "--source",
                "bot",
            ],
            capture_output=True,
            text=True,
        )
        self.assertEqual(held.returncode, 2)
        self.assertIn("HITL HOLD", held.stderr)
        self.assertEqual(held.stdout.strip(), "")
        allowed = subprocess.run(
            [
                sys.executable,
                read_py,
                "--tags",
                "fleet",
                "lock",
                "--n",
                "5",
                "--fixture",
                fixture,
                "--source",
                "bot",
                "--reader",
                "pdm",
            ],
            check=True,
            capture_output=True,
            text=True,
        )
        bot_rows = json.loads(allowed.stdout)
        self.assertTrue(all(row["source"] == "bot" for row in bot_rows))
        self.assertEqual(
            sum(
                1
                for row in bot_rows
                if row["body"] == "Bot row must not leak into human reads."
            ),
            1,
        )
        human = subprocess.run(
            [
                sys.executable,
                read_py,
                "--reader",
                "planner",
                "--source",
                "human",
                "--tags",
                "fleet",
                "lock",
                "--fixture",
                fixture,
            ],
            check=True,
            capture_output=True,
            text=True,
        )
        human_rows = json.loads(human.stdout)
        self.assertTrue(human_rows)
        self.assertTrue(all(row["source"] == "human" for row in human_rows))

    def test_given_read_recipe_when_opened_then_names_read_acl_tokens(self):
        recipe_text = (
            ROOT / "docs" / "intent-memory" / "read-recipe.md"
        ).read_text(encoding="utf-8")
        self.assertIn("ReadAclHold", recipe_text)
        self.assertIn("READ_ACL", recipe_text)
        self.assertIn("--reader", recipe_text)
        self.assertIn("HITL HOLD", recipe_text)
        self.assertIn("`planner`", recipe_text)
        self.assertIn("`kanshi`", recipe_text)
        self.assertIn("`cli`", recipe_text)

    def test_given_schema_sql_when_read_then_p_source_stays_and_no_p_reader(self):
        text = SCHEMA.read_text(encoding="utf-8")
        self.assertIn("p_source text", text)
        self.assertNotIn("p_reader", text)


class TestDeleteAcl(unittest.TestCase):
    def test_given_pdm_human_intent_when_pdm_deletes_then_store_empty(self):
        store = MemoryStore()
        atom = store.append(
            _draft(
                kind=Kind.INTENT,
                source=Source.HUMAN,
                actor="pdm",
                body="pdm intent",
            )
        )
        removed = store.delete(atom.id, actor="pdm")
        self.assertEqual(removed.id, atom.id)
        self.assertEqual(removed.body, "pdm intent")
        self.assertEqual(store.by_tags(("fleet",), source=Source.HUMAN, reader="planner"), [])

    def test_given_user_human_decision_when_user_deletes_then_store_empty(self):
        store = MemoryStore()
        atom = store.append(
            _draft(
                kind=Kind.DECISION,
                source=Source.HUMAN,
                actor="user",
                body="user decision",
            )
        )
        removed = store.delete(atom.id, actor="user")
        self.assertEqual(removed.id, atom.id)
        self.assertEqual(store.by_tags(("fleet",), source=Source.HUMAN, reader="planner"), [])

    def test_given_pdm_human_intent_when_planner_deletes_then_hold_and_row_remains(self):
        store = MemoryStore()
        atom = store.append(_draft(body="pdm intent", actor="pdm"))
        with self.assertRaises(DeleteAclHold) as ctx:
            store.delete(atom.id, actor="planner")
        self.assertIn("HITL PARK", str(ctx.exception))
        rows = store.by_tags(("fleet",), source=Source.HUMAN, reader="planner")
        self.assertEqual([row.id for row in rows], [atom.id])

    def test_given_pdm_human_intent_when_empty_or_bot_actor_deletes_then_hold(self):
        store = MemoryStore()
        atom = store.append(_draft(body="pdm intent", actor="pdm"))
        for actor in ("", "bot", "kanshi", "cli", "bot:Planner"):
            with self.subTest(actor=actor):
                with self.assertRaises(DeleteAclHold) as ctx:
                    store.delete(atom.id, actor=actor)
                self.assertIn("HITL PARK", str(ctx.exception))
        rows = store.by_tags(("fleet",), source=Source.HUMAN, reader="planner")
        self.assertEqual([row.id for row in rows], [atom.id])

    def test_given_seeded_bot_when_pdm_deletes_then_hold_and_row_remains(self):
        store = MemoryStore()
        atom = store.seed_fixture(
            _draft(
                kind=Kind.CRITIQUE_BOT,
                source=Source.BOT,
                tags=("fleet",),
                body="seeded bot",
                actor="bot",
            )
        )
        with self.assertRaises(DeleteAclHold) as ctx:
            store.delete(atom.id, actor="pdm")
        self.assertIn("HITL HOLD", str(ctx.exception))
        rows = store.by_tags(("fleet",), source=Source.BOT, reader="pdm")
        self.assertEqual([row.id for row in rows], [atom.id])

    def test_given_seeded_bot_when_planner_deletes_then_park_not_bot_hold(self):
        store = MemoryStore()
        atom = store.seed_fixture(
            _draft(
                kind=Kind.CRITIQUE_BOT,
                source=Source.BOT,
                tags=("fleet",),
                body="seeded bot",
                actor="bot",
            )
        )
        with self.assertRaises(DeleteAclHold) as ctx:
            store.delete(atom.id, actor="planner")
        self.assertIn("HITL PARK", str(ctx.exception))
        self.assertNotIn("bot rows", str(ctx.exception))
        rows = store.by_tags(("fleet",), source=Source.BOT, reader="pdm")
        self.assertEqual([row.id for row in rows], [atom.id])

    def test_given_critique_human_when_pdm_deletes_then_contract_error_and_row_remains(
        self,
    ):
        store = MemoryStore()
        atom = store.append(
            _draft(
                kind=Kind.CRITIQUE_HUMAN,
                tags=("fail",),
                body="human critique stays",
                actor="pdm",
            )
        )
        with self.assertRaises(ContractError) as ctx:
            store.delete(atom.id, actor="pdm")
        self.assertEqual(str(ctx.exception), "critique_human must not be deleted")
        self.assertNotIsInstance(ctx.exception, DeleteAclHold)
        rows = store.by_tags(("fail",), source=Source.HUMAN, reader="planner")
        self.assertEqual([row.id for row in rows], [atom.id])

    def test_given_missing_id_when_pdm_deletes_then_contract_error(self):
        store = MemoryStore()
        store.append(_draft(body="pdm intent", actor="pdm"))
        with self.assertRaises(ContractError) as ctx:
            store.delete("missing-id", actor="pdm")
        self.assertEqual(str(ctx.exception), "delete requires an existing atom")
        rows = store.by_tags(("fleet",), source=Source.HUMAN, reader="planner")
        self.assertEqual(len(rows), 1)

    def test_given_missing_id_when_planner_deletes_then_park_not_contract_error(self):
        store = MemoryStore()
        with self.assertRaises(DeleteAclHold) as ctx:
            store.delete("missing-id", actor="planner")
        self.assertIn("HITL PARK", str(ctx.exception))
        self.assertNotIsInstance(ctx.exception, ContractError)

    def test_given_feeling_when_pdm_deletes_then_row_gone(self):
        store = MemoryStore()
        atom = store.append(
            _draft(
                kind=Kind.FEELING,
                tags=("mood",),
                body="live feeling",
                actor="pdm",
                expires_at=NOW + timedelta(days=1),
            )
        )
        removed = store.delete(atom.id, actor="pdm")
        self.assertEqual(removed.id, atom.id)
        self.assertEqual(
            store.by_tags(("mood",), source=Source.HUMAN, reader="planner", now=NOW),
            [],
        )

    def test_given_each_deletable_human_kind_when_pdm_deletes_then_row_gone(self):
        deletable = (Kind.INTENT, Kind.DECISION, Kind.BELIEF, Kind.FEELING)
        for kind in deletable:
            with self.subTest(kind=kind):
                store = MemoryStore()
                extra = {}
                if kind is Kind.FEELING:
                    extra["expires_at"] = NOW + timedelta(days=90)
                atom = store.append(_draft(kind=kind, actor="pdm", body=kind.value, **extra))
                store.delete(atom.id, actor="pdm")
                self.assertEqual(
                    store.by_tags(("fleet",), source=Source.HUMAN, reader="planner"),
                    [],
                )

    def test_given_related_ids_when_pdm_deletes_one_then_other_row_stays(self):
        store = MemoryStore()
        first = store.append(_draft(body="keep related", actor="pdm"))
        second = store.append(
            _draft(body="points at first", actor="pdm", related_ids=(first.id,))
        )
        store.delete(first.id, actor="pdm")
        rows = store.by_tags(("fleet",), source=Source.HUMAN, reader="planner")
        self.assertEqual([row.id for row in rows], [second.id])
        self.assertEqual(rows[0].related_ids, (first.id,))

    def test_given_delete_without_actor_then_type_error(self):
        store = MemoryStore()
        atom = store.append(_draft(body="pdm intent", actor="pdm"))
        with self.assertRaises(TypeError):
            store.delete(atom.id)

    def test_given_human_delete_actors_then_same_tokens_as_write(self):
        self.assertIs(HUMAN_DELETE_ACTORS, HUMAN_WRITE_ACTORS)
        self.assertEqual(HUMAN_DELETE_ACTORS, frozenset({"pdm", "user"}))

    def test_given_write_acl_when_planner_appends_then_write_acl_hold_not_delete(self):
        store = MemoryStore()
        with self.assertRaises(WriteAclHold) as ctx:
            store.append(_draft(actor="planner"))
        self.assertIn("HITL PARK", str(ctx.exception))
        self.assertNotIsInstance(ctx.exception, DeleteAclHold)

    def test_given_read_recipe_when_opened_then_names_delete_acl_tokens(self):
        recipe_text = (
            ROOT / "docs" / "intent-memory" / "read-recipe.md"
        ).read_text(encoding="utf-8")
        self.assertIn("DeleteAclHold", recipe_text)
        self.assertIn("HUMAN_DELETE_ACTORS", recipe_text)
        self.assertIn("HITL PARK", recipe_text)
        self.assertIn("HITL HOLD", recipe_text)
        self.assertIn("critique_human must not be deleted", recipe_text)
        self.assertIn("`pdm`", recipe_text)
        self.assertIn("`user`", recipe_text)

    def test_given_schema_sql_when_read_then_no_delete_function(self):
        text = SCHEMA.read_text(encoding="utf-8")
        self.assertNotIn("intent_atom_delete", text)
        self.assertNotIn("DELETE FROM", text)
        self.assertNotIn("p_actor", text)
        self.assertIn("actor text NOT NULL", text)


if __name__ == "__main__":
    unittest.main()

