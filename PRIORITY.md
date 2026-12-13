# 文献核查与贡献边界

查核日期为 2026 年 12 月 13 日。以下区分原始问题、外部先例、同系列结果和本库的证明。网页收录、仓库搜索、形式化验收均不能确定优先权。

## 原问题的时间和量词

* [Gyárfás、Pálvölgyi、Patkós、Wales](https://arxiv.org/abs/1903.04380)，2019-03-11。三角形情形已有规定每色边数的普遍实现问题。[Feffer、Fu、Yan](https://arxiv.org/abs/1910.13623)，2019-10-30，改进相关界。
* [Yan 原三角形稿](https://arxiv.org/abs/2303.10748) 首次提交于 2023-03-19，于 2023-09-12 撤回并入合著稿。[Warwick 讲义](https://warwick.ac.uk/fac/sci/maths/people/staff/yan/distribution_of_colours_in_rainbow_h-free_colourings.pdf) 署期 2023-05-19，已出现一般图方向。署期不能确定首次公开上线时间。
* [Wu、Yan](https://arxiv.org/abs/2309.05606) 首次提交于 2023-09-11。[原稿第 1 至 3 页](https://arxiv.org/pdf/2309.05606v1#page=2) 的定义 1.3、引理 1.4、问题 1.5、定理 1.7 至 1.9 讨论固定简单图的起点、子图单调性、有限性与阶。每个充分大的宿主阶数上，量词为对每份总额正确的有序非负配额，存在一次规避染色。副本是一般子图，所有边的颜色彼此不同。定义没有额外的集中度、均匀性、删点预算、真染色或无零项条件。第四节以前的树嵌入思路已有低颜色度控制。本文的特殊运算和 $13/11$ 是对量级问题的细化，原文没有单独提出这个数。

## 逐项比对

| 本文主张 | 最接近的可核查先例及差异 |
|---|---|
| 任意多条指定长度长路，直边图决定三档 | [松链秩](https://github.com/QingCaiA/rainbow-triangle-ranks/tree/ba405479f99763a5127a010591df27fe6e59de1a) 已有松链奇偶成对、全局异色、多分量及环核上界。[所有单位分母](https://github.com/QingCaiA/rainbow-quota-spectrum/tree/084253e8b56743a79bafb16fb6e4661e3f1553e7) 的 fixed、seven_sixths、trichotomy 已处理每个分母及双臂森林。这里直边森林可在加路后有环。下界必须在事先放好的端点之间多次取路。两类旧森林下界都不能直接用于一个带双臂的七边形底图。 |
| 两个不等深输入的直边与并行长路，及同环新增一处双臂 | [带根替换](https://github.com/QingCaiA/rainbow-rooted-substitution/tree/ef21fa4acf104af2971e6cb53047b683b9976345) 的 Frame、classify、successor、excluded 只在明确条件下分类。它的内部点必须有相应支持，路径例子在内点另挂三角形。[带根底树](https://github.com/QingCaiA/rainbow-rooted-forests/tree/5b49129f5ec26d570023dbf14532559660ad52d3) 的 classify 使用 Handle 与 Eligible，已解释带尾树、近远端添臂和有界半径失效。这里保留无挂片的长弧与原直边，能有任意固定数量的平行替换。输入阶、位置改变可以分阶及分式恒等式均非新增。 |
| 两端预先指定、再禁点色的连接 | [长路转移](https://github.com/QingCaiA/rainbow-path-transfer/tree/34757c4be5f19607a01bd9df0a77bd94a26bc66a) 的 free_bridge 已允许对两个指定的大度点取任意长至少三的路，TwoSets.connect 则从两个给定集合选择一对端点。[根的加权选择](https://github.com/QingCaiA/rainbow-root-expansion/tree/7243d610a7ce2451cf22d10b83aa8942be623158) 处理书图、宝石和任意大小的树形连接。本文直接沿用大度分支，另外在两坐标均有上界的稀疏样本中构造彼此可达的一整组根，端点选择在禁表之前。 |
| 五步引理、双侧限制和延长 | [松链秩的 charge、mutualCost 及矩形引理](https://github.com/QingCaiA/rainbow-triangle-ranks/tree/ba405479f99763a5127a010591df27fe6e59de1a/Rainbow) 已使用双重列账、样本和端点表。本文用末坐标的高频表排除第一步与未来中间边冲突，合格记录依次选择，坏对按两个方向在整个笛卡尔积计数。对强根集第二坐标过大的点先给出降预算的接臂证明。没有把双计数、抽样、大度引理或逐层删低度点本身主张为新方法。 |
| 每层根数的匹配界 | [带根替换的 sharp](https://github.com/QingCaiA/rainbow-rooted-substitution/blob/ef21fa4acf104af2971e6cb53047b683b9976345/Rainbow/Sharp100.lean) 已给相同尺度和普通根数的双侧界。本文反向界原样使用，下界额外要求同层一大组根两两可按指定长度连接。以一份向量同时控制各层，不承诺跨层任意配对。[删点幂次](https://github.com/QingCaiA/rainbow-chain-powers/tree/d378cb33c6f7399b12588b2a2a6b40470295a789) 与[预算反演](https://github.com/QingCaiA/rainbow-deletion-inversion/tree/cd3d1197bad95beb6f2733912936491b671ff49d) 要求先选实现再删点，窗口内的删点曲线不提供给定端点的路径。 |
| 失效边界与指数排除 | [分支蜘蛛](https://github.com/QingCaiA/rainbow-triangle-spiders/tree/678653d24612ed3ae6846d688324ea251b1e14f8) 处理同心臂，[三角仙人掌](https://github.com/QingCaiA/rainbow-triangle-cacti/tree/64713c7310af5c224dc0f004bb38c34ccc3f6161) 说明同样删叶信息可能遗漏局部三角形重数。本文只在指定的放置证书下排除非单位分子。互素反推是分类的直接推论。[峰值定律](https://github.com/QingCaiA/rainbow-peak-law/tree/facb23e99710fc2aec32c8742d71292f1a81d137) 中的受限配额参数没有用于产生新幂次。 |

另外检查了[松链递归上界](https://github.com/QingCaiA/rainbow-chain-recursion/tree/8c1704040448424f5b90110119cc6fc97934f4d6)、[多环仙人掌](https://github.com/QingCaiA/rainbow-cactus-order/tree/6e25c994b5a5d3b9dc554a45c0556e3dd7b4a233)、[双花束短路与环长变化](https://github.com/QingCaiA/rainbow-cycle-corridors/tree/ca5cbb778cd7c2cc741b6fe204103fc8d966ec11) 和[共同端点路径](https://github.com/QingCaiA/rainbow-theta-quotas/tree/a79b93ea0daff5dfdb3e7b793969c2c1be15ecea)。这些工作已显示路径、细分、连接点和长度可能改变阈值。它们与本库共享不少上游材料，不能算作独立佐证。

## 相邻理论、代码与检索局限

[Böttcher、Kohayakawa、Procacci](https://arxiv.org/abs/1007.3767)，2010-07-21，研究有界色重数下的嵌入。[Jiang、Letzter、Methuku、Yepremyan](https://doi.org/10.1002/rsa.21186)，2023-10-25 在线发表，研究真边染色图的彩虹团细分。这里颜色可任意重复，路径长度先定，端点还承担接臂任务。一般彩虹连通数、反拉姆齐数、彩虹 Turán 数、局部异色和颜色分布的计数文献都需要检查其量词是否给出同样的逐色精确实现。

查阅 [Google DeepMind 的既有 Lean 目录](https://github.com/google-deepmind/formal-papers-2023/tree/07aeb63067d9f2b6e2e31b0f56f66747f4ec7bfc/arxiv/2309.05606/Papers/arxiv_2309_05606)，包括 Defs、DegeneracyTwo、Trees 的定义或声明。已存在原定义、退化度二上界、树和三角形相关形式化。本库不使用这些源码。实际复用范围见 [NOTICE](NOTICE.md)。

开题按题名、作者和预印本编号核对原文与问题沿革，形成证明后再按各个步骤反查。通用检索、文献检索、讲义、作者资料、GitHub 仓库及固定代码检索交叉使用。关键词包括 colour/color distribution sequence、prescribed colour class sizes、rainbow H-free、Gallai、g(H,k)、rooted terminal、internally disjoint、rainbow subdivisions、bounded lists、five-edge paths、loose triangle chains、13/11、7/6、6/5、彩虹子图和颜色分布序列。

[OpenAlex 前向引用列表](https://api.openalex.org/works?filter=cites:W4386655748) 返回零项，该次单条论文元数据读取超时，不能据此断定无引用。Semantic Scholar 接口返回 429。GitHub 的 README 和仓库元数据搜索未覆盖全部源码，配合已找到的仓库按固定提交核对。未覆盖所有全文数据库、近期未索引成果、学位论文和不同术语的潜在先例。

**结论。** 本次核查范围内未找到已经覆盖上述非树形分类和同时可连接根集的更强结果。不能据此确认数学首证、方法优先权或首次形式化。没有外部同行评审。
