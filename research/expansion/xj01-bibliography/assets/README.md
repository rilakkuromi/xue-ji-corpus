# XJ-01 original scan asset registry (research-only)

The repository is the persistent registry, **not a mirror of PDF bytes**. Four NCL Taiwan PDFs have verified SHA256; four China NLC 1538 five-juan WKXF files have source metadata SHA1 and byte pins; new verification pending. Do not treat five-juan and seven-juan copies as interchangeable. Each agent uses the same registry and may use the same explicitly authorized shared mount if available. Without a shared mount the cache is local to that agent, not shared. Never claim cache is persistent on an ephemeral runner.

```sh
python3 research/expansion/xj01-bibliography/assets/fetch_assets.py --list
export XUEJI_ASSET_CACHE=/path/to/authorized/persistent/research/cache
python3 research/expansion/xj01-bibliography/assets/fetch_assets.py NCL-06248-0001
python3 research/expansion/xj01-bibliography/assets/fetch_assets.py --verify-only NCL-06248-0001
```

Requires Python 3.9+, pdfinfo (Poppler), network access to Commons. Source copy unchanged; exact size, SHA1, SHA256 if pinned, physical page count checked on every access. Temporary downloads atomically promoted; mismatched existing cache raises error; no deletion of existing asset. Cache directory must be outside repository; do not add PDFs to git, upload Actions artifacts, or share publicly. Rights in rights_policies.json. Public domain source labels are distinct from institution rules. No commercial use or public redistribution cleared by this record. Do not bypass on-site access restrictions.

volume_review_queue.jsonl: 58 expected primary volumes (24+20+6+1+7), plus 5 alternate 1538 volumes. Null fields signify no visual review. Populate only after examining actual page images, with 1-based physical pages, title/ending anchors, rendered-image SHA256 and method. Catalogue ranges, automatic rasterization, page count and hash do not establish completeness. No clinical claim.

## Batch 005 private Library

See asset_reuse_005.json for object names and digests. Authorized agents may locate and materialize objects using Library file tools; verify raw archive and member hashes before use. No shared mount is implied. Keep originals and derivatives private. Volume queue now contains actual visual boundary reviews; model-only, expert status unchanged.
