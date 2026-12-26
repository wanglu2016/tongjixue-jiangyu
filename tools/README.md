# 从取数到出图

设 `RAW` 是放中间结果的文件夹（不进仓库）。

1. **底本** `data/cities/*.txt`、`data/guo.txt` → `python3 tools/parse.py` → `data/cities.json`、`data/cities.csv`。一行一条：名称、英文、年份、人物、类、检索词、承、驳、说明。
2. **取数** 在 GitHub 上手动运行“取数”，结果在 `raw-*` 分支，取下来放进 `RAW/p1`、`RAW/p2`、`RAW/p3`、`RAW/emb`。
   - `qushu/p1.py`：一百五十来种期刊的论文；所有学科摘要里的 p 值、比值与置信区间、样本量、整数、百分数。
   - `tools/qingxi.py RAW corp`：去掉书评、启事、勘误，得到 312,054 篇，写进 `corp/`。**`p2`、`p3`、`emb` 要用到 `corp/`，运行前先提交上去。**
   - `qushu/p2.py`：每条思想在每个领域、每一年有多少摘要提到；论文被哪些领域引用。`tools/heji.py RAW` 合计。
   - `qushu/emb.py`：SPECTER2 文本向量。
   - `qushu/p3.py`：作者所在国家和地区。
3. **地图** `paiwei.py RAW`（降到 80 维）→ `huaguo.py RAW`（划国）→ `paiwei.py RAW`（带着分国结果排位置）→ `ditu.py RAW`。
4. **其余各页** `duanya.py RAW`（断崖、数目；要用合计好的 `RAW/agg1.npz`）、`bingqi.py RAW`、`dutu.py RAW`、`jiuzhang.py <Rdatasets/csv>`。
5. **出页** `shell.py` 套页头 → `fonts.py` 裁字体 → `preview.py` 截图 → `zip.py` 打离线包。

算分布、国界、倒推缺了多少条、旧账里的检验，都在浏览器里现算，程序在 `assets/*.js`。
