# 从数学陈述到 Lean 证明

[论文](PAPER.md) · [逐条类型与公理](verification/statements.txt) · [全库记录](verification/check.txt)

除另标外以下新命名空间是 Rainbow.Crossing。所有上下界用 [Graph.Copy、Graph.Universal](Rainbow/Graph.lean) 和 [Start、start](Rainbow/Law92.lean) 表述。[Exact](Rainbow/Frame100.lean) 把全体正整数色数的最小起点性质与最终幂次界放在一起。[HasPower](Rainbow/Exponent100.lean) 可接收任意实指数。Linear 使用 [Linear92](Rainbow/Linear92.lean) 的最终双侧界，其全体正整数色数的有限性用同文件 HubCore.bound。采用非负整数有序配额，精确匹配见 [Matches](Rainbow/Simultaneous.lean)以及 [Audit](Audit.lean) 实际打印。

| 位置 | 证明与适用条件 |
|---|---|
| 定理 1 | [trichotomy](Rainbow/Classification106.lean#L74) 覆盖直边子图三档。[longLaw](Rainbow/Odd106.lean#L55) 仅需一处最长臂对及至多一条直边。[evenLong](Rainbow/Classification106.lean#L32) 用直边森林、一般冲突，允许深度一。 |
| 定理 1 的森林版本 | [classify](Rainbow/Law106.lean#L121)、[freeLaw](Rainbow/Law106.lean#L96) 要求整个底图为森林，长度至少三。 |
| 推论 2 | [obstruction](Rainbow/Barrier106.lean#L47)、同文件 unequal 和 shortForest 从三种证书提取实幂约束。[Units.numerator](Rainbow/Barrier106.lean#L23) 要求正整数且互素。[Units.test](Rainbow/Barrier106.lean#L41) 直接否定 13/11。 |
| 第 2 节 | [operation](Rainbow/Application106.lean#L71) 同时列出两输入和一输出。[sameCycle](Rainbow/Application106.lean#L80) 是同一环添一处挂臂的分离。七边形代入 n=5、r=2。[shape](Rainbow/Application106.lean#L54)、[几何](Rainbow/Geometry106.lean)、[路径证书](Rainbow/Ring106.lean) 检查底图非森林、实际目标连通及退化度。 |
| 定理 3 | [sharp](Rainbow/Sharp106.lean#L9) 为每个足够大的 k 选同一 x 和宿主，困难配额先选，各层根集可以依赖实现。选定根集后任取其中两个不同的根，再选禁表和长度。[整次幂比较](Rainbow/Sharp100.lean#L35)。 |
| 定理 4 | [Rainbow.Ranks.EvenScale.fiveVector](Rainbow/Even106.lean#L117) 允许每一种实现有自己的色重上限及根集。[realizeLong](Rainbow/Classification106.lean#L12) 在该根集内先嵌直边森林。 |
| 第 3 节 | [Segment、Plan、Channel](Rainbow/Paths106.lean)、[splice](Rainbow/Paths106.lean#L88)、[route](Rainbow/Network106.lean#L11)、[network](Rainbow/Law106.lean#L41)。端点必须不同，内点私有，路径覆盖实际边即可。每次用同一染色，先放直边、再放路径、最后用 [attach](Rainbow/Attach100.lean) 保护旧点与颜色。 |
| 第 4 节 | [survivingRoot](Rainbow/Residual106.lean) 和 [selected](Rainbow/Even106.lean) 只取剩余质量。式 (1) 见 [pressure](Rainbow/Alternative106.lean#L38) 及 Even106.pool。大度二择一见 [alternative](Rainbow/Alternative106.lean#L80)。 |
| 第 5 节 | [promote](Rainbow/Promote106.lean#L23) 把预算从 L+6 降至 L。[balanced](Rainbow/Extract106.lean#L38) 检查两个坐标重数。[transport](Rainbow/Transport106.lean#L39) 与 costs 检查取样和式 (2)。大度情形直接引用 [free_bridge](Rainbow/Corridor106.lean)。 |
| 第 6 节 | [Sample、Leg、Ready](Rainbow/Sample106.lean)，[plentiful](Rainbow/Ready106.lean#L78)，[choose](Rainbow/Join106.lean#L53)，[five](Rainbow/Five106.lean#L15)，[long](Rainbow/Extend106.lean#L47)。最后的集合要求对同层任意不同根成立，未强制跨层可连接。 |
| 第 7 节 | [奇数冲突](Rainbow/Laws96.lean)、[奇数上界](Rainbow/Upper92.lean)、[偶数冲突](Rainbow/Frame100.lean)、[偶数上界](Rainbow/Convex100.lean)、[上界的根计数](Rainbow/Capacity100.lean) 及 [实现](Rainbow/Widths100.lean) 均继承。 |

## 按模块查声明

下表链接到本次整合的 22 个模块及其 89 条公开具名声明，包括前作复用和改写。每条声明的类型与对应公理依赖另见完整摘录。

| 文件 | 具名定理与引理 |
|---|---|

| [Alternative106](Rainbow/Alternative106.lean) | [charges](Rainbow/Alternative106.lean#L20), [pressure](Rainbow/Alternative106.lean#L38), [account](Rainbow/Alternative106.lean#L59), [alternative](Rainbow/Alternative106.lean#L80), [simultaneous](Rainbow/Alternative106.lean#L98) |
| [Application106](Rainbow/Application106.lean) | [twinsAt](Rainbow/Application106.lean#L17), [markedRing](Rainbow/Application106.lean#L23), [boundedRing](Rainbow/Application106.lean#L28), [topRing](Rainbow/Application106.lean#L33), [unequalRing](Rainbow/Application106.lean#L39), [extraSite](Rainbow/Application106.lean#L44), [shape](Rainbow/Application106.lean#L54), [input](Rainbow/Application106.lean#L60), [operation](Rainbow/Application106.lean#L71), [sameCycle](Rainbow/Application106.lean#L80) |
| [Barrier106](Rainbow/Barrier106.lean) | [linearLimit](Rainbow/Barrier106.lean#L9), [Units.numerator](Rainbow/Barrier106.lean#L23), [Units.test](Rainbow/Barrier106.lean#L41), [obstruction](Rainbow/Barrier106.lean#L47), [unequal](Rainbow/Barrier106.lean#L60), [shortForest](Rainbow/Barrier106.lean#L66) |
| [Classification106](Rainbow/Classification106.lean) | [realizeLong](Rainbow/Classification106.lean#L12), [evenLong](Rainbow/Classification106.lean#L32), [cyclic](Rainbow/Classification106.lean#L59), [trichotomy](Rainbow/Classification106.lean#L74) |
| [Corridor106](Rainbow/Corridor106.lean) | [bridge_room](Rainbow/Corridor106.lean#L18), [free_bridge](Rainbow/Corridor106.lean#L179) |
| [Even106](Rainbow/Even106.lean) | [teamAt](Rainbow/Even106.lean#L19), [selected](Rainbow/Even106.lean#L52), [pool](Rainbow/Even106.lean#L82), [fiveVector](Rainbow/Even106.lean#L117) |
| [Extend106](Rainbow/Extend106.lean) | [extend](Rainbow/Extend106.lean#L12), [Sample.long](Rainbow/Extend106.lean#L47) |
| [Extract106](Rainbow/Extract106.lean) | [volume](Rainbow/Extract106.lean#L15), [remove](Rainbow/Extract106.lean#L19), [balanced](Rainbow/Extract106.lean#L38) |
| [Five106](Rainbow/Five106.lean) | [Sample.five](Rainbow/Five106.lean#L15) |
| [Geometry106](Rainbow/Geometry106.lean) | [connected](Rainbow/Geometry106.lean#L8), [forget](Rainbow/Geometry106.lean#L17), [onBase](Rainbow/Geometry106.lean#L22), [two](Rainbow/Geometry106.lean#L31) |
| [Join106](Rainbow/Join106.lean) | [missing](Rainbow/Join106.lean#L18), [middle](Rainbow/Join106.lean#L35), [choose](Rainbow/Join106.lean#L53) |
| [Law106](Rainbow/Law106.lean) | [emptyRoot](Rainbow/Law106.lean#L19), [decorate](Rainbow/Law106.lean#L24), [network](Rainbow/Law106.lean#L41), [scale_le](Rainbow/Law106.lean#L62), [escape](Rainbow/Law106.lean#L65), [realize](Rainbow/Law106.lean#L80), [freeLaw](Rainbow/Law106.lean#L96), [classify](Rainbow/Law106.lean#L121) |
| [Network106](Rainbow/Network106.lean) | [route](Rainbow/Network106.lean#L11) |
| [Odd106](Rainbow/Odd106.lean) | [oddPool](Rainbow/Odd106.lean#L18), [oddVector](Rainbow/Odd106.lean#L39), [longLaw](Rainbow/Odd106.lean#L55) |
| [Paths106](Rainbow/Paths106.lean) | [Plan.sub](Rainbow/Paths106.lean#L31), [Segment.bound](Rainbow/Paths106.lean#L36), [openings](Rainbow/Paths106.lean#L50), [pathColour](Rainbow/Paths106.lean#L77), [splice](Rainbow/Paths106.lean#L88) |
| [Promote106](Rainbow/Promote106.lean) | [shorter](Rainbow/Promote106.lean#L12), [promote](Rainbow/Promote106.lean#L23) |
| [Ready106](Rainbow/Ready106.lean) | [mem_hubs](Rainbow/Ready106.lean#L15), [blocked](Rainbow/Ready106.lean#L23), [plentiful](Rainbow/Ready106.lean#L78) |
| [Residual106](Rainbow/Residual106.lean) | [ranked](Rainbow/Residual106.lean#L17), [survivingRoot](Rainbow/Residual106.lean#L47) |
| [Ring106](Rainbow/Ring106.lean) | [arcSym](Rainbow/Ring106.lean#L13), [arcLoop](Rainbow/Ring106.lean#L16), [terminal](Rainbow/Ring106.lean#L20), [span](Rainbow/Ring106.lean#L23), [ringPlan](Rainbow/Ring106.lean#L28), [directTree](Rainbow/Ring106.lean#L48), [directFew](Rainbow/Ring106.lean#L72), [directMany](Rainbow/Ring106.lean#L76), [notForest](Rainbow/Ring106.lean#L84) |
| [Sample106](Rainbow/Sample106.lean) | [leg_mem](Rainbow/Sample106.lean#L43), [sample_rare](Rainbow/Sample106.lean#L48), [counts](Rainbow/Sample106.lean#L58), [freq](Rainbow/Sample106.lean#L68), [list](Rainbow/Sample106.lean#L79), [paint](Rainbow/Sample106.lean#L86), [echo](Rainbow/Sample106.lean#L94), [cross](Rainbow/Sample106.lean#L106), [joint](Rainbow/Sample106.lean#L118) |
| [Sharp106](Rainbow/Sharp106.lean) | [sharp](Rainbow/Sharp106.lean#L9) |
| [Transport106](Rainbow/Transport106.lean) | [costs](Rainbow/Transport106.lean#L16), [transport](Rainbow/Transport106.lean#L39) |
