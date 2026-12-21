# 《原機啟微》薛己附錄：四庫卷九第一輪案文辨聲與定位

## 底本與範圍
- [四庫《薛氏醫案》卷九的電子讀本 SK1482](https://www.shidianguji.com/zh/book/SK1482/chapter/1kgemijds06cb)：取正文區 p／h3／h4，去首尾空白及空節點，從 1 起順序編為 327 段、13613 字元。所獲 HTTP 200 HTML 913424 bytes，SHA-256 `67f79d27f03ec5743239d9c97964a04d0cdc771dddd7422b64dc8a59dcbdc126`；正文段以 LF 連接且末尾 LF，SHA-256 `d92d3fb9c83b1ff179af5a2117c064666ec4834188ef484922d96a389ecca9a9`。
- [《原機啟微集》郭顯恩校本的附錄卷端](https://www.shidianguji.com/zh/book/7712551195440578601/chapter/1mlkltq4uwky2)明題薛己著、郭顯恩校；[吳校本所收序](https://www.shidianguji.com/zh/book/NA06104/chapter/1m7npu4fogx7v)說薛己將所見聞撰成附錄。兩點支持把薛氏附錄獨立篩查，但不能把內文所有「予」當作薛己。
- 另讀[維基文庫公開整理](https://zh.wikisource.org/zh-hant/%E5%8E%9F%E6%A9%9F%E5%95%9F%E5%BE%AE)核對敘者、患者與順序，僅為電子對照，不能推出獨立存世版本。其 242、259–267 是本批對照位置（本批 HTML 的內容直屬 p／h2／h3／h4 或 mw-heading mw-heading3，去空）。本次尚未過書影。

## 有效產物
[可機讀定位](CASES.jsonl)共 **11 條**：10 段個案或診詢敘事，以及 1 段非單例的彙總治驗。包含東垣、丹溪、謙甫、樓全善等引案。樓氏段的「予男」為引文層，後接的六十餘歲男子另有案界但敘事者不明；都不可直接歸薛己親診。四庫電子第 38 段併載三段醫事，對照本 262–264 將之分開，故在同一段內存三個互不重疊原文區間。0 段認定為薛己親診；不宣稱全庫淨增。
 
## 如何恢復可核的全文
在上述四庫公開章頁以 UTF-8 解碼，選 HTML 正文區 `//article[contains(@class,"chapter-reader")]//*[self::p or self::h3 or self::h4]`，按 DOM 順序取 text_content，每段去首尾空白，去空段。定位檔中 `paragraph` 從 1 起，`span_start` 從 0 起、`span_end_exclusive` 不含末位，均以 Unicode 碼點算。按區間切取即可恢復各條原文並比對 `text_slice_sha256`。案情摘要不代替底本，不以平台標點充當原刻標點。可另對照公開整理或回圖。
 
## 後續優先序
先回原刻確認左欄接續、署名和三段併列，再決定是否進檢索庫。首先核第 36 段「先師」、40–41 段樓氏引文邊界、284 段無名彙總。主線最後決定去重，不修改其他專項。十竹齋 1632、東洋指定魏校本缺口沒有關閉。
