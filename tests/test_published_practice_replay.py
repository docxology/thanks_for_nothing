# Copyright (c) 2026 Daniel Ari Friedman
"""Check the released archives and replay practice with the frozen development lock.

The byte-exact numerical check is qualified for CPython 3.14.10 on Linux x86-64
with glibc 2.41. The archive checksum checks run on every supported runtime.
"""

import gzip
import platform
from hashlib import file_digest as stream_digest
from pathlib import Path

import pytest
from pydantic import TypeAdapter

from thanks_for_nothing.artifacts import write_record
from thanks_for_nothing.emptiness_practice import build_practice_audit
from thanks_for_nothing.provenance import file_digest
from thanks_for_nothing.retained_records import RetainedRecord
from thanks_for_nothing.standalone_gnn import generative_run

ROOT = Path(__file__).resolve().parents[1]


@pytest.fixture(scope="module")
def published_records() -> dict[str, RetainedRecord]:
    manifest = ROOT / "configs/retained-records.json"
    records = TypeAdapter(tuple[RetainedRecord, ...]).validate_json(manifest.read_bytes())
    return {record.name: record for record in records}


@pytest.mark.parametrize("name", ["gaze.json", "boundary_gaze.json", "emptiness_practice.json"])
def test_published_archive_matches_both_digests(published_records, name):
    record = published_records[name]
    archive = ROOT / "output/data" / (name + ".gz")

    assert file_digest(archive) == record.gzip_sha256
    with gzip.open(archive, "rb") as payload:
        assert stream_digest(payload, "sha256").hexdigest() == record.sha256


@pytest.mark.integration
def test_native_practice_matches_published_bytes(published_records, tmp_path):
    runtime = (
        platform.python_implementation(),
        platform.python_version(),
        platform.system(),
        platform.machine(),
        platform.libc_ver(),
    )
    if runtime != ("CPython", "3.14.10", "Linux", "x86_64", ("glibc", "2.41")):
        pytest.skip("Byte replay is qualified for CPython 3.14.10 on Linux x86-64 with glibc 2.41")

    name = "emptiness_practice.json"
    with generative_run(tmp_path / "gnn"):
        audit = build_practice_audit()
    path = tmp_path / name
    write_record(path, audit)

    assert file_digest(path) == published_records[name].sha256
