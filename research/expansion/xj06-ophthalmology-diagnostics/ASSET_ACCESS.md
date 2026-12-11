# XJ-06 GitHub-only asset recovery (2026-12-08)
Both releases are published, actual draft download byte comparison and member checks succeeded, and current GitHub API digest matches.

- Original PDF ZIP: https://github.com/rilakkuromi/xue-ji-corpus/releases/download/xj06-witnesses-v1/xj06-original-pdfs-v1.zip
  Bytes 257599844; SHA256 d09cb6a4328bc62d64eb9fe819efef105d0567a7e1ab20f241e0f5361e84be83; six original PDFs, 1499 pages. Clean wrapper excludes non-research macOS metadata; the original PDF bytes are unchanged. Release also contains PROVENANCE.json and SHA256SUMS.
- Exact historical render ZIP: https://github.com/rilakkuromi/xue-ji-corpus/releases/download/xj06-rendered-witnesses-v1/rendered_witnesses.zip
  Bytes 27039585; SHA256 fd267307c36e3887de31a1856cee0e213d3467ff6a29ffdc585372c10859cced; 39 historical image members, original ZIP byte-identical. Release contains historical_render_manifest.json and SHA256SUMS.
- Original archive verified by https://github.com/rilakkuromi/xue-ji-corpus/actions/runs/47811287701; render archive verified by https://github.com/rilakkuromi/xue-ji-corpus/actions/runs/47817100118.
- Render fallback: fixed commit 3975886f1435b527ec4f45c266595e4547a892ba, research/expansion/xj06-ophthalmology-diagnostics/archive/rendered-witnesses-v1/; 26 binary chunks and restore_rendered_witnesses.py. Restore command: python restore_rendered_witnesses.py --out rendered_witnesses.zip. Original fallback: restore_assets.py --out ./xj06-assets uses public source records and exact member hashes. Neither needs private assets.
- Rights: source-specific Commons PD-scan/PD-old, preserve institution credit and watermarks, no blanket assumption for other witnesses. See public_witness_sources.json.
- Recipient checks both downloads against the listed SHA256 and the member manifests. No private account, prior execution environment or manual asset transfer is required for these known assets.

V2.1: the published assets and previous actual runner logs were checked again; fresh binary download in this runtime was blocked by DNS. Prefer the published ZIPs, not external-source re-fetch. The exact legacy wrapper is not required. See V21_ACCEPTANCE.json for acceptance limitations.

2026-12-11 update: independent public restore run 47975108064 completed successfully. Both published ZIP sizes, SHA256 and CRC, all six PDF member SHA256 and page counts (1499), and all 39 image SHA256 verified. See V21_PUBLISHED_RESTORE_RECEIPT.json. Prior local DNS limitation did not prevent this independent runner recovery. No further download from original sources required for known assets.
