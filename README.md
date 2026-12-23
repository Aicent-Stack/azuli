# AZULI — one station, every seal rechecked

**Status: LIVE horizontal layer (2026-12-22) · open root verification station and sealed records registry.** AZULI is the public directory of the root public key and every Organ Authorization credential, plus one offline verifier that recomputes any scoped-key receipt from public bytes. It is a convenience layer, not the authority, not a signer, and not a required hop.

## The horizontal base

The active line of this organization is the **RTTP & IQA two-pillar protocol**: **RTTP (`rttp://`)** derives an address and states an intent (IANA Provisional **CRI 27**); **IQA (`iqa://`)** carries offline-verifiable standing (IANA Provisional **CRI 28**). `rttp` resolves where & when; `iqa` states whether — and where the two agree, action begins. The combined specification is [`draft-li-rttp-iqa-addressing-04`](https://datatracker.ietf.org/doc/html/draft-li-rttp-iqa-addressing-04) (54 pp., 2026-12-20, TXT sha256 `c2df169d67bf7a0688c5fbd1a2fac852511639f33d2e52b3863536792d678992`), an Independent Submission under ISE review, not an IETF standard. Revision -03 (44 pp., 2026-11-21) remains a submitted historical snapshot; IANA status is submitted · Provisional · under review.

Each vertical scenario is one `xxx/*` scoped Ed25519 key delegated by an Organ Authorization credential signed under the root public key `80d93f1f86f0c5ce2d96cb6b8de758db749fcc3eaea5e6fab74b09a10507fd08` (root fingerprint `f8374788dde0036a`, root epoch `2026-12`). The mechanism is generic across scenarios; the station aggregates the public material so any reader can check any scene.

## Five active public v:3 credentials (strictly paired RTTP + IQA)

The public material directory is at [azuli.com/materials/index.json](https://azuli.com/materials/index.json), with the root key at [azuli.com/materials/root_pub.hex](https://azuli.com/materials/root_pub.hex) and a copy in [`materials/`](materials/) here. All five active credentials are structure v:3 under `root_epoch 2026-12` with serials `<scope>-2026-12-24-v3-01`, root-signed `seq_alloc [1, 10000]` and root-signed `intent_template rttp://*.<pillar>.iqa` and each sealed record carries a monotonically increasing `seal_seq` inside the canonical signed bytes; the verifier refuses any record outside the allocation offline and returns `IQA Organ Stamp (delegated)`. Legacy credentials `robot-2026-12-22-01` (`robot/*`) and `meter-2026-12-21-01` (`meter/*`) remain in `materials/index.json` so historical receipts stay verifiable; they issue no new seals. All five credentials are public; the private keys never leave the signing hosts.

| scope | credential serial | scoped public key | scoped fingerprint | valid |
| :-- | :-- | :-- | :-- | :-- |
| `gtiot/*` | `gtiot-2026-12-24-v3-01` | `b2b26f47688939b0a2d8becbd0342940356ca8c3cfa075d91cfc1798b6fd12a1` | `d776d287178e28c5` | 2026-12-24 → 2027-06-24 |
| `rpki/*` | `rpki-2026-12-24-v3-01` | `d52806b11e3676efd638944b1ef038a0302be9de0cccafaf7931430734c64bc5` | `d0c27d59ec7afe1d` | 2026-12-24 → 2027-06-22 |
| `tanzuji/*` | `tanzuji-2026-12-24-v3-01` | `5464f7f7c667523025e291f6637ba24ca95c8daa0960e2cca8a23ca2d3db2eaf` | `e564d9c24b9f92a3` | 2026-12-24 → 2027-06-21 |
| `cmtn/*` | `cmtn-2026-12-24-v3-01` | `18b170ae9fc22e77d826907336ce474729484a3e5bdfb6e5a23a9e75152825ce` | `11a07b37acaec0b9` | 2026-12-24 → 2027-06-22 |
| `tanzuji-org/*` | `tanzuji-org-2026-12-24-v3-01` | `a27db5a66048f96dc70420559c1ca88609e0b835fce0f43e3712e765aca05aa3` | `d96eea3101053b4d` | 2026-12-24 → 2027-06-22 |

The [open verifier](https://azuli.com/verify) recomputes five steps locally for any v:3 paired receipt (four steps for legacy v:1/v:2 receipts, never mixed) and refuses on any failure (fail closed): the root public key verifies the Organ Authorization credential's signature; the scope, scoped fingerprint and subject gate the record; the scoped public key verifies the canonical record's signature; the `iqa://<sha256(canonical_record)[:32]>.forge.iqa` address is re-derived from the exact signed bytes. The four steps are specified in [draft-li-rttp-iqa-addressing-04](https://datatracker.ietf.org/doc/html/draft-li-rttp-iqa-addressing-04) §8.2.1, §8.2.2 and §6.5. This station never signs, never grades, and never calls back to an issuer; each scene's own verifier remains canonical, and verification never depends on this repository or this host being online.

## Live scenarios rechecked by this station

| scenario | status | scope / basis | public entry |
| :-- | :-- | :-- | :-- |
| AZULI | LIVE | root directory | [azuli.com](https://azuli.com/) · [verify](https://azuli.com/verify) |
| Aicent Compute | LIVE | organ-stamped platform receipt | [compute.aicent.com](https://compute.aicent.com/) · [verify](https://compute.aicent.com/verify/) |
| Carbon footprint | LIVE | `tanzuji/*` | [tanzuji.com/Demo/](https://tanzuji.com/Demo/) · [verify](https://demo.tanzuji.com/meter/verify.php) |
| GTIOT | LIVE | `gtiot/*` | [robot.gtiot.com](https://robot.gtiot.com/) · [verify](https://robot.gtiot.com/verify) |
| iqa-mcp | LIVE | tools | [iqa.org/MCP/](https://iqa.org/MCP/) |
| RPKI | LIVE | `rpki/*` | [roa.rpki.com](https://roa.rpki.com/) · [verify](https://roa.rpki.com/verify) |
| CMTN | LIVE | `cmtn/*` | [cmtn.com/seal/](https://cmtn.com/seal/) · [verify](https://cmtn.com/seal/verify) |
| tanzuji.org | LIVE | `tanzuji-org/*` | [tanzuji.org/seal/](https://tanzuji.org/seal/) · [verify](https://tanzuji.org/seal/verify) |
| SASCAR / ZCMK | PLANNED | — | [landings](https://iqa.org/landings/) — direction only, no live deployment and no receipt exists yet |

Every live case is a demonstration sample, not an operated business. A sealed receipt proves that a stated declaration was signed inside a declared scope — it does not certify a product, a company, or compliance with any regime. No entry here asserts standardization, adoption, or joint ownership.

## Repository as an append-only mirror

**Operator disclosure**: this registry is operated by the RTTP & IQA Organization (Lee / Aicent Stack) — the same organization that publishes the sealed artifacts. It is a mirror and backup of record, not an independent third party; verification never trusts this copy — it verifies digests.

- **Canonical release ledger**: `https://iqa.org/attestations/release-attestations.json` — mirrored byte-for-byte at [`ledger/release-attestations.json`](ledger/release-attestations.json); the current record count and sha256 are published at the canonical URL.
- **Canonical blog ledger**: `https://iqa.org/attestations/blog-seals.json` — mirrored byte-for-byte at [`ledger/blog-seals.json`](ledger/blog-seals.json); the current seal count and sha256 are published at the canonical URL.
- **Integrity**: `SHA256SUMS` covers every mirrored file; run `sha256sum -c SHA256SUMS`. Mirroring alters no seal — artifacts are content-addressed and the canonical host remains `iqa.org`. The ledger is append-only; where a page is re-sealed under an unchanged filename, the new bytes are re-fetched and re-verified and recorded with a supersedes pointer.

## Layout

| Path | Contents |
|---|---|
| `ledger/` | `release-attestations.json` (site release ledger) · `blog-seals.json` (blog article ledger) |
| `records/conformance/` | runner sealed artifacts (lra-runner, aae-runner, icam-runner) + sidecar digests |
| `records/iqa-seal/` · `records/rttp-seal/` | site-freeze tarballs of sealed pages (conformance family pages, report pages, brief, whitepaper, URI references, factsheet) |
| `records/sites/` | sealed site tarballs of the pillar sites (epoekie, aicent, rpki, zcmk, gtiot, aicent-net, bewho, cmtn, sascar, itsun, moloon, dioon, picsi, maxcap, azuli) |
| `records/downloads/` | published release packages (rttp, iqa-org, iqa-mcp across ecosystems) + sidecar digests |
| `materials/` | public root key (`root_pub.hex`), `index.json` and five active Organ Authorization credentials (`gtiot/*`, `rpki/*`, `tanzuji/*`, `cmtn/*`, `tanzuji-org/*`) plus two legacy credentials (`robot/*`, `meter/*`) plus their legacy v:1/v:2 predecessors, used by the [open root verification station](https://azuli.com/verify) — public bytes only, no private key |
| `verify/` | the open root verification station program that serves `materials/` and recomputes five paired steps offline (four for legacy; no private keys) |

## Provenance

Snapshot taken 2026-11-10 from a byte-verified full-server backup (16,531 members, archive sha256 `075c00b0e23a2d3f412d45e8d890f618fefb2e3b5d598b79335f1dd9a57eb04a`); every extracted artifact was cross-checked against the ledger before commit. This repository contains public artifacts only. Ledger refresh 2026-11-22: `ledger/release-attestations.json` and `ledger/blog-seals.json` replaced byte-for-byte from the canonical hosts (append-only ledgers). Artifact sync 2026-11-22: the records tree now mirrors one artifact for every record in the 189-record ledger — 57 artifacts added, each fetched from its canonical host and verified by sha256 before commit (page-freeze tarballs verified against the record's tarball digest; runner and release artifacts against the record digest). Ledger refresh 2026-12-16: both ledgers replaced byte-for-byte from the canonical hosts (release 189→258, blog 131→175); records tree extended from the 258-record ledger, all fetched from `iqa.org/seal/` and verified by sha256. One intermediate artifact (`aicent-compute-site-20261215b.tar.gz`, `2026-12-15-subdomain-home`) is no longer available at canonical — it was superseded in the ledger by `aicent-compute-site-20261215c.tar.gz`, which is mirrored here. No Aicent Compute release bundle, receipt signing key or invoice authorization key is present in this repository. Ledger refresh 2026-12-17: release ledger 258→259 (the 2026-12-16 azuli site-reseal record `2026-12-16-lab-links-merged`); its tarball fetched from `iqa.org/seal/` and verified by sha256. The earlier `20261215b` artifact is now available at canonical and remains mirrored. Ledger refresh 2026-12-23: release ledger 259→303, blog ledger 175→181; 43 new artifacts added from their canonical URLs and verified by sha256. One canonical artifact (`iqa-URI-site-20261220b.tar.gz`, sha `d4dfc12563fedf208e374f856b2f8fead327e0230846af1fabc70694cddce023`) returned HTTP 404 at canonical and has no byte-identical copy elsewhere on the canonical host; it is recorded as an open canonical deployment gap rather than silently skipped or fabricated. The `materials/` directory mirrors the five public credentials of the open verification station.

---
RTTP & IQA Organization · Sites: https://rttp.com · https://iqa.org · Blog: https://blog.aicent.com
