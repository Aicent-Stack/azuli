# Azuli — Sealed Records Registry

Byte-identical mirror of the sealed artifacts published by the RTTP & IQA dual-pillar project (canonical host: `iqa.org`), maintained as an append-only backup of record and for availability during infrastructure maintenance windows.

**Operator disclosure**: this registry is operated by the RTTP & IQA Organization (Lee / Aicent Stack) — the same organization that publishes the sealed artifacts. It is a mirror and backup of record, not an independent third party; verification never trusts this copy — it verifies digests.

## What this is

- **Canonical ledger**: `https://iqa.org/attestations/release-attestations.json` — the append-only release ledger (259 records as of the 2026-12-17 ledger refresh, ledger file sha256 `88e8490103d4fcce07566b5b0466d04e54dc4125e0246e16b8440db7041e3cc9`). A byte-identical snapshot is mirrored at [`ledger/release-attestations.json`](ledger/release-attestations.json).
- **Verification**: every artifact tarball in this repository has its sha256 recorded in the ledger. `SHA256SUMS` covers all 372 mirrored files:

  ```
  sha256sum -c SHA256SUMS
  ```

- **Mirroring alters no seal**: artifacts are content-addressed; a byte-identical copy carries the same digest as the sealed value. The canonical host remains `iqa.org`; this mirror never replaces it and the ledger is refreshed append-only (new records are added, existing ledger entries are never rewritten). Where the canonical host re-seals an artifact under an unchanged filename, the mirrored bytes are re-fetched and re-verified so this mirror stays byte-identical to canonical; every such replacement is recorded in the append-only ledger with a new version and supersedes pointer.

## Layout

| Path | Contents |
|---|---|
| `ledger/` | `release-attestations.json` (site release ledger) · `blog-seals.json` (blog article ledger) |
| `records/conformance/` | runner sealed artifacts (lra-runner, aae-runner, icam-runner) + sidecar digests |
| `records/iqa-seal/` · `records/rttp-seal/` | site-freeze tarballs of sealed pages (conformance family pages, report pages, brief, whitepaper, URI references, factsheet) |
| `records/sites/` | sealed site tarballs of the pillar sites (epoekie, aicent, rpki, zcmk, gtiot, aicent-net, bewho, cmtn, sascar, itsun, moloon, dioon, picsi, maxcap, azuli) |
| `records/downloads/` | published release packages (rttp, iqa-org, iqa-mcp across ecosystems) + sidecar digests |

## Provenance

Snapshot taken 2026-11-10 from a byte-verified full-server backup (16,531 members, archive sha256 `075c00b0e23a2d3f412d45e8d890f618fefb2e3b5d598b79335f1dd9a57eb04a`); every extracted artifact was cross-checked against the ledger before commit. This repository contains public artifacts only. Ledger refresh 2026-11-22: `ledger/release-attestations.json` and `ledger/blog-seals.json` replaced byte-for-byte from the canonical hosts (append-only ledgers). Artifact sync 2026-11-22: the records tree now mirrors one artifact for every record in the 189-record ledger — 57 artifacts added, each fetched from its canonical host and verified by sha256 before commit (page-freeze tarballs verified against the record's tarball digest; runner and release artifacts against the record digest). Ledger refresh 2026-12-16: both ledgers replaced byte-for-byte from the canonical hosts (release 189→258, blog 131→175); records tree extended from the 258-record ledger, all fetched from `iqa.org/seal/` and verified by sha256. One intermediate artifact (`aicent-compute-site-20261215b.tar.gz`, `2026-12-15-subdomain-home`) is no longer available at canonical — it was superseded in the ledger by `aicent-compute-site-20261215c.tar.gz`, which is mirrored here. No Aicent Compute release bundle, receipt signing key or invoice authorization key is present in this repository. Ledger refresh 2026-12-17: release ledger 258→259 (the 2026-12-16 azuli site-reseal record `2026-12-16-lab-links-merged`); its tarball fetched from `iqa.org/seal/` and verified by sha256. The earlier `20261215b` artifact is now available at canonical and remains mirrored.

---
RTTP & IQA Organization · Sites: https://rttp.com · https://iqa.org · Blog: https://blog.aicent.com
