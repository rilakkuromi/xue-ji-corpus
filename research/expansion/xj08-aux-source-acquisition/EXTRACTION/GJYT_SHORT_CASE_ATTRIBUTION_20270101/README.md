# 《古今醫統大全》卷92短案漏检与薛氏父子声部分离（2027-01-01 17:30）

本轮不是重复做卷92已有四条，而是从前次阈值不足的短案例入手，定向追回两处实际没有列入B02的短段（九十二卷第91、93段），并补一个B02旧条目更早原图。继承[12月23名医类案回查](https://github.com/rilakkuromi/xue-ji-corpus/blob/1e68329df7100ebaef2583d3e9631302b52c25be/research/expansion/xj08-aux-source-acquisition/EXTRACTION/MYLA/AN_BACKTRACE_20261223/SOURCE_SPANS.jsonl)和[医统B02](https://github.com/rilakkuromi/xue-ji-corpus/blob/efe7d26216eb5ebc583f34ee8c6605f8f6832c04/research/expansion/xj08-aux-source-acquisition/EXTRACTION/GUJIN-YITONG/B02_20261222/NEW_TARGETED_PASSAGES.jsonl)。

## 实质结果
- **父子声部：** 1538《外科心法》p3L–4R原图明确「先君云」后独立的剝死牛匿名者。晚《續名醫類案》p21仍有先君，然而《古今醫統大全》p65已经删去归属且把灸改为刺破泡。此为薛氏父亲转述的见闻证据，不自动给薛己或薛铠亲诊。早印「更以」及晚印同字，电子心法「或以」须回校。
- **归属恢复但不武断：** 旧AUX-MYLA-WYG008-L1279“鬼击青痕”已有两匿名晚本；现在见1538薛氏原刻卷四金银花治验、汪機《外科理例》卷七鬼击独立标题及徐氏《医统》原印。同源文字已坐实，未见亲诊题署。《外科理例》卷首原序实见汪機写辑成后取得薛先生心法发挥再采说，不以成书年或书名断定由汪或薛亲诊。保持匿名临床施治者未决，勿把晚本前一罗谦甫案署名向后承接。
- **红点病程：** 旧B02-092当时只指向汪《理例》，现补《外科心法》p13L–14R同案；早、晚原图证实《医统》省掉自行误用涼藥、病情加重及复诊，再用药获愈的阶段。不能当作按原先建议一次服药便愈。
- **三项相邻案界：** 马氏室早图第一次处置后是「而蘇」（电子麻），随后第二阶段，晚选本合并为一次；父亲报告另段。鄭氏家中多人食死牛肉不是匿名剝死牛者，也不能等同陳自明晚书两男子一死一生的记录。早、晚均为鄭，检索OCR误为鄧。胡生耳后病原有先改善、自改药反重至死亡；晚选所读同组直接从松江诸大尹转楊錦衣，省胡生，不能丢失或拼并。

[6条正文、归属、定位及判读](CASE_SOURCE_OVERLAYS.jsonl)｜[原始资料清单](SOURCE_MANIFEST.json)。4件原有书影完全同SHA复用，1件新原PDF97页61,344,119字节（公开领域），[私库Release](https://github.com/rilakkuromi/xue-ji-corpus-assets/releases/tag/xj08-aux-toxic-narratives-1730-20270101-v1) [远端独立下载、cmp、SHA验收](https://github.com/rilakkuromi/xue-ji-corpus-assets/actions/runs/53120374000)成功。

短案两处是先前医统补收范围中的实质索引缺口，不等于两位新增独立患者。六条源码、三件旧任务关联及患者边界用于主线接收；部分主线固定病例ID尚未辨定、不擅发新ID。原文初读有疑字，留待终校；历史治疗不作现代建议。主线HEAD仍为B87，未见正式接收。不修改main、XJ04或主线。下一轮继续查具体短案或医者归属缺口，勿重做本组六条及已完成的《古今醫統大全》198组。
