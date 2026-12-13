# 长路径替换能改变彩虹图配额阈值的分子吗？

[中文论文与证明](PAPER.md) · [定理索引](CLAIMS.md) · [查新](PRIORITY.md) · [复验说明](VERIFICATION.md) · [Lean 主声明](verification/statements.txt) · [完整日志](verification/check.txt)

**在本文刻画的图类中不能。即使新路径形成任意复杂的环结构，增长阶仍由指定点之间保留的直边决定。** 我们没有找到指数 $13/11$ 的图，也没有排除其他图实现它。

给定一张固定简单图 $H$，$g(H,k)$ 是最小起点，从此以后每个阶数 $n$、每个总和为 $\binom n2$ 的有序非负整数配额都能由一种避开彩虹 $H$ 的完全图边染色精确实现。副本允许额外边，所有目标边需全局异色。问题见 [Wu 与 Yan，定义 1.3、问题 1.5](https://arxiv.org/pdf/2309.05606v1#page=2)。

## 同一个七边形

![两个底图都是七边形。橙色为指定点之间的直边，绿色为松链臂，中心标增长指数。](cycle.svg)

每个深色点接两条两片三角形松链。左图指定相邻两点，阈值为 $\Theta(k^{6/5})$。右图多指定一个连续点，阈值为 $\Theta(k^{7/6})$。右图阈值与左图阈值之比趋于零。两图都连通，退化度恰二。图中颜色标示结构。[同环定理](Rainbow/Application106.lean#L80) · [图的性质](Rainbow/Application106.lean#L54)

## 判据

固定非空指定点集 $D$，先在其上画简单图 $J$。在任意不同的指定点之间再加任意有限条长至少五的路径，每条路的内点全部私有。允许两点间同时保留直边并加多条路。固定 $r\ge2$，在每个指定点加至少两条长 $r$ 的松链臂，还可加不超过该长度的臂。路径内点不挂臂。先固定全部结构再令 $k$ 增长。

| 只看直边图 $J$ | $g(H,k)$ |
|---|---|
| 含环 | $\Theta_H(k)$ |
| 零条或一条边 | $\Theta_H(k^{1+1/(2r+1)})$ |
| 森林，至少两条边 | $\Theta_H(k^{1+1/(2r+2)})$ |

[长路分类](Rainbow/Classification106.lean#L74)允许加路后整个底图含环。若直边至多一条，仅须一处有最长双臂。[不等深接合](Rainbow/Application106.lean#L71)用两组长度为 $r,r$ 和 $s,s$ 的臂，$r\ge s\ge2$，两根既直接相连又以长路相连，输出保留分母 $2r+1$。若加路后底图仍为森林，[路径下限可以降至三](Rainbow/Law106.lean#L96)。

[分子障碍](Rainbow/Barrier106.lean#L47)和[互素推论](Rainbow/Barrier106.lean#L23)说明，在该判据的范围内，若阶为 $\Theta(k^{1+p/q})$ 且 $p,q$ 互素为正，则 $p=1$。长度二、一般有环底图中的长度三和四、内点需共同承担多条路的情形仍需其他方法。

## 下界怎样同时保证多个连接

在某个色组里，所有能接长臂的根必须承担足够多的关联边。若能找到许多大度根，可直接选路。否则抽出的有向边在两端都只有有限制的重数。从两个预先选定的根分别走两步，用一条中间边合起来。通过同时统计两端表中频繁出现的颜色，排除中间边撞色。所得同一组根中，任何两点在选定之后还可以避开任意给定的有界点色禁表，连接任意预定的允许长度。这才使逐条添加路径可行。[五边路径](Rainbow/Five106.lean#L15) · [传递到可用根集](Rainbow/Transport106.lean#L39) · [同一配额下的匹配界](Rainbow/Sharp106.lean#L9)

## 复核与试算

~~~sh
python verify.py --packages /path/to/packages
python check_records.py
python examples.py
python examples.py example.json
~~~

Lean 4.19.0。174 个模块从空目录重编译，755 条公开具名定理及引理逐项打印，3,406 个不同声明通过传递公理检查和内核重放。依赖版本见 [Lake 清单](lake-manifest.json)。可修改 [example.json](example.json) 测试有限结构，返回 null 表示该脚本未命中证书。试算没有参与证明。

## English abstract

Fix a nonempty terminal set with a simple direct graph. Add any finite collection of internally disjoint paths of prescribed lengths at least five between distinct terminals, with all internal vertices new. Give each terminal at least two private loose triangle arms of maximum length $r\ge2$. Under the exact labelled colour distribution quantifiers of Wu and Yan, the threshold is linear for a cyclic direct graph. Otherwise its exponent is $1+1/(2r+1)$ for at most one direct edge and $1+1/(2r+2)$ for at least two. In the first power case only one terminal needs a longest pair. A sparse incidence argument yields many robust roots joined pairwise by rainbow paths avoiding bounded lists of vertices and colours. This excludes nonunit reduced increments in the stated class. The general spectrum remains open.

QingCaiA · 2026 年 12 月 13 日。OpenAI Codex 参与研究、证明、形式化、实验、核验与写作。代码 MIT，论文、图与说明 CC BY 4.0。[来源与许可](NOTICE.md)。未经外部同行评审，未确认全球首次证明或首次形式化。
