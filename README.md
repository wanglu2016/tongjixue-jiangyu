# 统计学疆域图

三十一万篇统计学论文，一篇一个点。单看一个点，什么也不是；撒下去，就看得见海岸、山脉和二十三国。国界是算出来的：把论文重抽一百遍，国界就画一百条，拿得准的地方是一条细线，拿不准的地方散成一片。

**在线看：<https://wanglu2016.github.io/tongjixue-jiangyu/>**　　[从图上读出来的几件事](https://wanglu2016.github.io/tongjixue-jiangyu/dutu.html)

![疆域：三十一万篇论文点出来的大陆，国界重抽了一百遍](assets/preview.jpg)

## 八页

| 页 | 看什么 |
| --- | --- |
| [疆域](https://wanglu2016.github.io/tongjixue-jiangyu/) | 312,054 篇论文，1838 到 2026 年，二十三国，567 座城。拖滑块，看只抽一百篇的时候这张图有多靠不住 |
| [兵器](https://wanglu2016.github.io/tongjixue-jiangyu/bingqi.html) | 一百零七样统计工具，在所有学科的摘要里五十多年怎样起落，哪一行爱用哪一样 |
| [断崖](https://wanglu2016.github.io/tongjixue-jiangyu/duanya.html) | 从摘要里抠出 217 万条比值和置信区间，堆起来，在 z = 1.96 那里有一道近五倍高的断崖 |
| [数目](https://wanglu2016.github.io/tongjixue-jiangyu/shumu.html) | 摘要里出现过的三亿两千万个整数：人爱用哪些，躲开哪些 |
| [分布](https://wanglu2016.github.io/tongjixue-jiangyu/fenbu.html) | 二十四种分布的亲戚图，四十条路，每条都当场抽样走给你看 |
| [旧账](https://wanglu2016.github.io/tongjixue-jiangyu/jiuzhang.html) | 十四份老数据重新算：宽街的水泵、达尔文的玉米、被马踢死的兵、伯克利录取、挑战者号…… |
| [把握](https://wanglu2016.github.io/tongjixue-jiangyu/bawo.html) | 四个小测验，被测的是你：九成把握有几成，能不能乱得像硬币 |
| [读图](https://wanglu2016.github.io/tongjixue-jiangyu/dutu.html) | 从上面几页的数据里读出来的事 |

![断崖：蓝的见得到，红的是照坡势接进来、没有露面的](assets/preview-duanya.jpg)

![兵器：一样工具一道山脊](assets/preview-bingqi.jpg)

![旧账：1854 年，宽街的水泵](assets/preview-jiuzhang.jpg)

![数目：五百、八百、三百六，比左邻右舍多出几十倍](assets/preview-shumu.jpg)

![分布：四个正态数各自平方，加起来就是卡方](assets/preview-fenbu.jpg)

## 怎么用

- 第一次打开，点“从一百篇开始”，看这块大陆怎样从一群小岛长出来。
- 左下角两个滑块：**抽多少篇**，**抹得多匀**。“换一批样本”会重抽。手机上先点右下角的“估计”；为了省电，手机上国界只重抽五十遍。
- 放大，点会变成一篇一篇的论文，点一下看题目，再点就到论文页。
- 右栏有十二条路，例如“p 值的一生”“把人骗了的数”“是它造成的吗”。
- 上面四个颜色：国、年代、谁在用（统计学以外谁引用它）、冷热（近十年写得多不多）。
- 拖年份或按播放。1910 年以前，陆地只有南边一个小半岛，那里是人口、物价和贸易。
- 网址会记住你看到的地方，可以直接发给别人。

## 读出了什么

- 1935 年以前的论文，72% 是数人、数钱、数货物。
- 近四十年，“因果”的份额涨了十五倍，“估计”“检验”“实验”缩到三分之一多。
- 这些论文被引的 1,586 万次里，81% 来自统计学以外的期刊；一半以上的外来引用落在 1% 的论文上。
- 三位小数的 p 值里，0.049 出现 35,451 次，0.051 出现 6,866 次。
- 有中国机构署名的论文，从 1980 年代后期的 0.3% 到如今的 20%；偏爱“实验”和“计量经济”，很少碰“抽样”和“贝叶斯”。
- robust（稳健）这个词，2022 年以后四年里涨到将近三倍，科科如此，多半是大语言模型的口头禅。

算法在 [`tools/dutu.py`](tools/dutu.py)。

## 下载

- [离线版（zip）](https://github.com/wanglu2016/tongjixue-jiangyu/raw/main/download/tongjixue-jiangyu-site.zip)：解压后双击 `index.html`，不用联网。
- 数据表：[567 座城](https://github.com/wanglu2016/tongjixue-jiangyu/raw/main/data/cities.csv)，[各国历年论文数](https://github.com/wanglu2016/tongjixue-jiangyu/raw/main/data/lunwen-guo.csv)，[期刊](https://github.com/wanglu2016/tongjixue-jiangyu/raw/main/data/qikan.csv)，[工具历年用量](https://github.com/wanglu2016/tongjixue-jiangyu/raw/main/data/bingqi.csv)，[z 值](https://github.com/wanglu2016/tongjixue-jiangyu/raw/main/data/zhi-z.csv)，[p 值](https://github.com/wanglu2016/tongjixue-jiangyu/raw/main/data/zhi-p.csv)，[整数](https://github.com/wanglu2016/tongjixue-jiangyu/raw/main/data/shumu.csv)。

## 用的时候请当心

- **567 座城由 AI（Claude）挑选、写说明、连线。** 没有逐条请专家核对，会有错，也一定有偏心。
- **国界的一百条线只管抽样的碰巧。** 它不管模型给论文认错了门类，也不管把 768 维压平时扯歪了多少，所以真正的把握比线条看上去的要小。上下左右没有含义。
- **期刊的范围是人定的**，一百五十来种，几乎全是英文。登在会议上的机器学习论文大多不在内。
- **断崖不等于造假。** 没写、没登、摘要只挑要紧的报，都会造成它。倒推“缺了多少”只是大概，换一种接法差将近一倍。
- **提到不等于用了。** 兵器一页数的是摘要里有没有出现那几个词，词表在 [`data/bingqi.csv`](data/bingqi.csv)。
- 旧账里的数据照通行的整理本，个别经过后人校订。

## 数据来源与许可

| 内容 | 来源 | 许可 |
| --- | --- | --- |
| 论文目录、摘要、引用 | [OpenAlex](https://openalex.org/) 全库快照 | CC0 |
| 论文的文本向量 | [SPECTER2](https://huggingface.co/allenai/specter2_base)（艾伦人工智能研究所） | Apache 2.0 |
| 历史数据 | R 软件包 HistData、datasets、pscl、DAAG、vcdExtra、datasauRus，经 [Rdatasets](https://github.com/vincentarelbundock/Rdatasets) 整理；各份的原始出处写在页面上 | 各包原许可 |
| 字体 | [抖音美好体](https://github.com/bytedance/fonts)、[思源黑体](https://github.com/notofonts/noto-cjk)、[Routed Gothic](https://github.com/dse/routed-gothic)，按用字裁剪；裁剪后前者改名 Dou，后者改名 Ke | SIL OFL 1.1 |

从摘要里抠置信区间、画 z 值断崖的做法，来自巴尼特与雷恩（2019）、范兹韦特与卡托（2021）。数据在 2026 年 12 月 25、26 日取。

本仓库的代码用 MIT 许可；文字和自己整理的数据用 CC BY 4.0；上表各项照原来的许可。

## 目录

```
index.html  bingqi.html  duanya.html  shumu.html  fenbu.html  jiuzhang.html  bawo.html  dutu.html
assets/          页面用的脚本、数据、字体；assets/t/ 是三十一万篇论文的题目
data/            底本（每座城一行）和各张数据表
tools/           从取数到排版到打包的全部脚本，见 tools/README.md
download/        离线版
```

本地运行：双击 `index.html` 即可，或 `python3 -m http.server` 后打开 <http://localhost:8000>。

## 同一套的别的图

[数学](https://github.com/wanglu2016/shuxue-jiangyu)　[人口学](https://github.com/wanglu2016/renkouxue-jiangyu)　[药理学](https://github.com/wanglu2016/yaolixue-jiangyu)　[生物学](https://github.com/wanglu2016/shengwuxue-jiangyu)　[神经科学](https://github.com/wanglu2016/shenjingkexue-jiangyu)　[医学](https://github.com/wanglu2016/yixue-jiangyu)　[材料学](https://github.com/wanglu2016/cailiaoxue-jiangyu)　[心理学](https://github.com/wanglu2016/xinlixue-jiangyu)　[社会学](https://github.com/wanglu2016/shehuixue-jiangyu)　[经济学](https://github.com/wanglu2016/jingjixue-jiangyu)　[人类学](https://github.com/wanglu2016/renleixue-jiangyu)　[政治学](https://github.com/wanglu2016/zhengzhixue-jiangyu)　[法学](https://github.com/wanglu2016/faxue-jiangyu)　[哲学](https://github.com/wanglu2016/zhexue-jiangyu)　[历史学](https://github.com/wanglu2016/lishixue-jiangyu)　[文学](https://github.com/wanglu2016/wenxue-jiangyu)　[宗教学](https://github.com/wanglu2016/zongjiaoxue-jiangyu)　[佛教](https://github.com/wanglu2016/fojiao-jiangyu)　[人类知识](https://github.com/wanglu2016/zhishi-jiangyu)
