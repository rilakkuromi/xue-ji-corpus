from pathlib import Path
from hashlib import sha256, sha1
from urllib.parse import quote
import csv
import json

base = Path("research/expansion")
out = base / "xj07-aux-source-infrastructure"
main = base / "xj07-surgery-expansion"
date = "2026-12-03"
upstream = "0b6208d000c0ef2823456a970f60b14782183dfa"
head = "3fce0e9c5fb75a5ca87a48e3e0fe7ce3c25c67b8"
gitlab = "4e95fff6c57bad2401bff023b64c1d59caa41503"
kr = "051f31b57f1d75235813ede19ab715293d124598"
scan_id = "NCL-06248-0004"
commons = "https://commons.wikimedia.org/wiki/File:NCL-06248-0004_外科精要.pdf"
pdf_url = "https://upload.wikimedia.org/wikipedia/commons/7/7f/NCL-06248-0004_%E5%A4%96%E7%A7%91%E7%B2%BE%E8%A6%81.pdf"
ncl_jiajing = "https://rbook.ncl.edu.tw/NCLSearch/Search/SearchDetail?item=a45fc49a3fc44068a19ad9db678b642dfDcyMTYz0.iIEWq5Pcmeax_o2_DyByvaDlIX3R_99g_vCgIBNzJCs_&SourceID=0"
rights = []

def metadata(path):
    b = path.read_bytes()
    return {"bytes": len(b), "sha256": sha256(b).hexdigest(),
            "git_blob_sha1": sha1(f"blob {len(b)}\0".encode() + b).hexdigest()}

def jsonl(name, rows):
    (out/name).write_text("".join(json.dumps(r, ensure_ascii=False) + "\n" for r in rows), encoding="utf-8")

def save_json(name, content):
    (out/name).write_text(json.dumps(content, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

def add_rights(ident, basis, label, scope):
    rights.append((ident, basis, label, scope))

sources = []
for n, juan in [(74,"上"),(75,"中"),(76,"下")]:
    path = out / f"electronic_snapshots/kanripo/KR3e0070_{n:03}.txt"
    ident = f"KR3e0070_{n:03}"
    add_rights(ident, "https://github.com/kanripo", "CC BY-SA 4.0",
               "Kanripo 集合级声明。保留文件头及来源，字节未改。单书无另列许可，来源例外未见单独声明。")
    sources.append(dict(source_id=ident, title="外科精要", original_title="薛氏醫案", responsibility="陳自明編，薛己註",
                        volume=juan, source_project="Kanripo", declared_base="WYG 文淵閣四庫全書",
                        fixed_commit=kr, original_path=path.name, archive_path=str(path),
                        access_url=f"https://github.com/kanripo/KR3e0070/blob/{kr}/{path.name}",
                        download_url=f"https://raw.githubusercontent.com/kanripo/KR3e0070/{kr}/{path.name}",
                        format="txt", retrieved_date=date, status="exact_source_blob",
                        completeness="完整 Git blob，原底本葉序與轉錄缺字另核",
                        rights_id=ident, **metadata(path)))
for key, title, witness, contents, blob in [
    ("WKJY","外科精要","明嘉靖間刊本，臺灣國圖掃描本","二序、卷上中下、附錄","805bc86d2153a9ce4c25879ca65ade3476ac3c86"),
    ("WKXF","外科心法","早稻田大学図書館掃描本，ya09_00584_0034","卷一至七","1dc16cffc2d12230f1047c27c77959af817572f6"),
    ("WKJYF","外科經驗方","明刊本，檔頭未列館藏號","單檔，按病門編排","5edbaa8817841c99be226e4325f4e1de403d9148"),
    ("WKJYI","外科精義","嘉靖間遼藩梅南書屋刊東垣十書本","卷上、卷下，傳承對照","4c5396dac7ed5e084c6019236b8bfc2aa4176243"),
]:
    path = out / f"electronic_snapshots/jicheng/{key}.html"
    ident = "jicheng-" + key
    original = "pages/book/" + title + "/index.html"
    add_rights(ident, "https://jicheng.tw/tcm/copyright.html", "CC0 for editorial work on public-domain text",
               "保留站方及其原始文件署名。頁內異例優先。外部館影、連結與嵌入素材權利獨立。")
    m = metadata(path)
    assert m["git_blob_sha1"] == blob
    sources.append(dict(source_id=ident, title=title, original_title=title, source_project="中醫笈成",
                        declared_base=witness, fixed_commit=gitlab, original_path=original,
                        archive_path=str(path), access_url=f"https://gitlab.com/jicheng/jc.data/-/blob/{gitlab}/{quote(original)}",
                        download_url=f"https://gitlab.com/jicheng/jc.data/-/raw/{gitlab}/{quote(original)}?inline=false",
                        format="html", retrieved_date=date, status="exact_source_blob",
                        completeness="完整 Git blob，" + contents, rights_id=ident, **m))
scan_meta = metadata(Path(scan_id+".pdf"))
add_rights(scan_id, commons+"#Licensing", "PD-scan (PD-old), CC-PD-Mark as labelled by Commons",
           "本記錄對應 Commons 所載機械掃描版，保留臺灣國家圖書館及 Commons 來源，另行取得的影像依其條款。")
scan = dict(source_id=scan_id, title="外科精要", original_title="外科精要",
            author="陳自明編", annotator="薛己註", collation="陸鶴校", publisher="刊記列二條通屋町，刊人待考",
            edition="日本承應三年甲午二月刊（1654）", institution="臺灣國家圖書館",
            shelfmark="304.32 06248-0004", catalog_id="06248-0004", format="pdf",
            access_url=commons, download_url=pdf_url, retrieved_date=date, physical_page_count=124,
            archive_filename=scan_id+".pdf", status="downloaded_and_rendered", rights_id=scan_id,
            volume_physical_ranges={"front_matter":[1,5],"上":[6,43],"中":[44,78],"下":[79,124]},
            completeness="124物理頁均已渲染，卷上中下首尾已目視。未逐葉核查，尚無全本缺損結論。",
            readability="已定位頁正文大體清晰，有館章水印、訓點及部分邊緣裁切。", **scan_meta)
pending = [
    ("NCL-05933","外科精要","臺灣國家圖書館","05933","明嘉靖間刊本，三卷附錄一卷",ncl_jiajing),
    ("WASEDA-WKJY","外科精要","早稻田大学","ヤ09 00584 0038","東渓堂本","https://www.wul.waseda.ac.jp/kotenseki/html/ya09/ya09_00584_0038/index.html"),
    ("WASEDA-WKXF","外科心法","早稻田大学","ヤ09 00584 0034","東渓堂本，七卷待實物核對","https://www.wul.waseda.ac.jp/kotenseki/html/ya09/ya09_00584_0034/index.html"),
    ("WASEDA-WKJYF","外科經驗方","早稻田大学",None,"東渓堂本","https://www.wul.waseda.ac.jp/kotenseki/search.php?cndbn=%E5%90%B3+%E7%A7%98"),
    ("NLC-05232","立齋外科心法","中國國家圖書館","05232","嘉靖十七年蔡經刻本，冊數及卷數待核","https://commons.wikimedia.org/wiki/File:NLC892-411999011191-87985_立齋外科心法_第1冊.pdf"),
    ("UT-WKXF","外科心法","東京大学東洋文化研究所","子;醫家::9-65 至 9-68","《薛氏醫按》合刻本","https://ci.nii.ac.jp/ncid/BB16937850"),
    ("UT-WKJY","外科精要","東京大学東洋文化研究所","子;醫家::9-73 至 9-75","《薛氏醫按》合刻本","https://ci.nii.ac.jp/ncid/BB16937850"),
    ("UT-WKJYF","外科經驗方","東京大学東洋文化研究所","子;醫家::9-76 / 6402680745","《薛氏醫按》合刻本","https://ci.nii.ac.jp/ncid/BB16937850"),
    ("NAJ-302-0001","薛氏醫按","日本國立公文書館","302-0001","明刊線索，book order 0027、0028、0032 待核","https://www.digital.archives.go.jp/file/en/1076589"),
]
scans = [scan]
for ident, title, owner, shelfmark, edition, url in pending:
    add_rights(ident,url,"unresolved","只登记目录或前期线索，待核影像入口及数字影像使用条件。")
    scans.append(dict(source_id=ident, title=title, institution=owner, shelfmark=shelfmark, edition=edition,
                      access_url=url, status="source_bytes_pending", rights_id=ident))
jsonl("source_manifest.jsonl", sources+scans)
jsonl("scan_manifest.jsonl", scans)

# Physical page and half-page bounds were determined from the start and end anchors in the PDF.
bounds = [
    (9,"R",9,"L"),(9,"L",10,"R"),(10,"R",10,"L"),(10,"L",10,"L"),(10,"L",10,"L"),
    (10,"L",11,"R"),(11,"R",11,"R"),(11,"R",11,"R"),(11,"R",11,"L"),(11,"L",11,"L"),
    (19,"L",20,"R"),(21,"R",21,"R"),(21,"R",21,"L"),(22,"R",22,"R"),(23,"R",23,"L"),
    (23,"L",24,"R"),(25,"R",25,"L"),(25,"L",25,"L"),(25,"L",26,"L"),
    (19,"R",19,"R"),(29,"R",29,"L"),(37,"R",37,"L"),
]
cases = [json.loads(l) for l in (main/"case_candidates.jsonl").read_text().splitlines()]
assert len(cases)==len(bounds)==22
mapping = []
for idx, (c, (a,h,b,k)) in enumerate(zip(cases,bounds),1):
    assert c["candidate_id"].endswith(f"{idx:03}")
    images = []
    for n in range(a,b+1):
        path = out / f"scan_pages/p{n:03}.jpg"
        halves = [side for side in ["R","L"] if not (n==a and h=="L" and side=="R") and not (n==b and k=="R" and side=="L")]
        images.append(dict(physical_page=n, halves=halves,
                           witness_leaves=[f"{n-6}b" if s=="R" else f"{n-5}a" for s in halves],
                           page_url=pdf_url+f"#page={n}", archive_path=str(path), **metadata(path)))
    mapping.append(dict(candidate_id=c["candidate_id"], candidate_registry_commit=head, witness_id=scan_id,
                        source_file_sha256=scan_meta["sha256"], witness_volume="上",
                        WYG_leaves=[c["leaf_start"],c["leaf_end"]],
                        WYG_start_anchor=c["start_anchor"], WYG_end_anchor=c["end_anchor"],
                        evidence_status="start_and_end_located_in_scan",
                        collation_status="pending_full_reading_and_adjudication", images=images))
jsonl("case_page_mapping.jsonl", mapping)
with (out/"rights_register.csv").open("w",encoding="utf-8",newline="") as stream:
    w=csv.writer(stream)
    w.writerow(["rights_id","evidence_url","rights_label","scope_and_attribution"])
    w.writerows(rights)

save_json("validation_results.json", {
    "upstream_commit":upstream, "research_commit":head,
    "local_environment":{"python":"3.15.0","node":"24.22.3","ghostscript":"10.08.0"},
    "local_runs":[
        {"command":"python3 validate.py KR3e0070_074.txt","exit_code":0,"output":"22 candidate spans verified; source SHA-256: 961a97a71d40a7ab5507c87ddf295569e186467a82439143384821d5c7cea62f"},
        {"command":"python3 validate_readings_b02a.py KR3e0070_074.txt","exit_code":0,"output":"22 normalized readings, exact source line hashes and statuses passed"},
        {"command":"node repeat_search.cjs CORE.md KR3e0070_074.txt case_candidates.jsonl","exit_code":0,"core_blob":"e8459e27e93711c44357fafcf7d106f97ecaca26","result":{"sources":5361,"core_cases":1532,"queries":22,"returned_matches":180}},
        {"command":"python3 research/check_publication.py","scope":"固定 main 程序及固定 head 的 19 个主研究文件，临时 Git 索引","exit_code":1,"result":"readings_b02a.jsonl:19，candidate XJ07-WKJY-074-019，reading_note 命中两个汉字的词项规则"},
    ],
    "exact_full_local_workflow":{"status":"not_run","reason":"git clone DNS failure; OpenCC package unavailable; accessible corpus blob is exact but local checkout lacks full baseline tree"},
    "remote_runs":[
        {"type":"upstream_push","commit":upstream,"url":"https://github.com/caic99/xue-ji-corpus/actions/runs/46865525303","result":"success"},
        {"type":"upstream_pull_request","commit":head,"url":"https://github.com/caic99/xue-ji-corpus/actions/runs/46922217410","result":"failure","failed_step":"Publication metadata boundary","file":"readings_b02a.jsonl","line":19,"next_step":"simplified reading tests skipped"},
        {"type":"fork_push","commit":head,"url":"https://github.com/rilakkuromi/xue-ji-corpus/actions/runs/46921901353","result":"same failure"},
    ],
})
save_json("checkpoint.json", {"batch":"XJ07-AUX-B01","date":date,"upstream_commit":upstream,"main_research_commit":head,
          "aux_branch":"research/xj07-aux-source-infrastructure","jicheng_commit":gitlab,"kanripo_commit":kr,
          "verified_electronic_blobs":7,"pdf_downloads":1,"pdf_rendered_pages":124,"physically_located_candidates":22,
          "distinct_mapped_pages":len({i["physical_page"] for r in mapping for i in r["images"]}),
          "pending":["嘉靖 05933 定位及授权","外科心法与外科经验方其他见证的实际影像","全流程本地复现"]})
