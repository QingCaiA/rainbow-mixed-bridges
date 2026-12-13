# 复现实验和核验记录

## 从空目录编译并重放

本次使用 Lean 4.19.0，版本提交前缀 6caaee842e94，Python 3.12.14 和 Git。九个依赖固定在 [lake-manifest.json](lake-manifest.json)，mathlib 为 c44e0c8ee63ca166450922a373c7409c5d26b00b。可使用已构建且各包 Git 修订完全匹配的缓存。参数应指向包含 mathlib、batteries 等包的上级目录。

~~~sh
python verify.py --packages /path/to/packages
python check_records.py
python examples.py
python examples.py example.json
~~~

若没有缓存，安装 [lean-toolchain](lean-toolchain) 要求的版本后，从仓库根目录运行以下命令。

~~~sh
lake exe cache get
python verify.py
~~~

[verify.py](verify.py) 检查各包提交及已跟踪文件状态，在空临时目录内单线程重新编译本项目。模块搜索路径只包含新目录和外部包的构建路径。所有项目模块都以 `-j1 -DwarningAsError=true` 编译。先扫描源码和导入关系，再核对逐条公理打印清单。`--record` 仅在全部通过时把完整记录写到 [verification/check.txt](verification/check.txt)。本次用了可选的 `--await-final`，在同一进程内先从空目录编译固定的 151 个上游模块，等其余源码就绪后核对上游与配置摘要，继续构建其余 22 个模块及总入口。复验无需这个等待参数。开发编译与验收目录分开。

1. 先用一个独立小定义和引理检查传递公理收集与内核重放工具。正式 [Audit.lean](Audit.lean) 打印定义，以及 755 条公开具名定理和引理的类型与传递公理。全模块声明逐一纳入传递闭包，只允许 propext、Classical.choice、Quot.sound。辅助声明同样计入。核验拒绝证明占位和本库自设公理。
2. [Replay.lean](Replay.lean) 收集项目模块的全部声明，拒收不安全、部分或公理声明。单独导入外部依赖，确认起始环境不含项目模块和待检查名称，再让同版 Lean 内核重放每一项并确认名称存在。外部包和编译器使用现成匹配构建，没有重新制作整个工具链。
3. [验收日志](verification/check.txt) 共 174 个模块、3,409 条记录，3,406 个不同声明，其中 2,758 个定理声明。Rainbow.links.eq_1、Rainbow.verts.eq_1、Rainbow.Cuts.spend.eq_1 各有一次完全相同的重复，检查宇宙参数、类型、证明项和相互递归名称表相同后按单个名称重放。全部通过的结尾是 `PASS all checks`。
4. 日志还记录 180 项输入的 SHA-256。[check_records.py](check_records.py) 离线核对这些摘要、158 项上游文件、755 项打印记录及 [89 条声明摘录](verification/statements.txt)。`--extract` 由原日志重建摘录。文本一致性检查不能代替内核重放。

## 有限图回归

[examples.py](examples.py) 对输入的指定点臂长、直边及路径长度建图。先计算直边图及展开后底图的森林性，再按明确的充分条件输出指数。输入格式见 [example.json](example.json)，arms 每行代表一个指定点，direct 每项是一对编号，paths 每项依次为两个端点及路径长度。内点由程序另行分配。标签从零开始。该工具检验给定的表示，不搜索所有可能的分解。不能判定时返回 null。

[记录](verification/examples.json) 中 1,184 项覆盖两个输入深度、长弧变化以及四个指定点全部 64 个简单直边图加路前后的判据。另有四项边界回归，检查长度二、长度三的森林、长度四的环及臂长条件不齐的情况。七边形的两种输入分别有 23 和 31 个顶点。程序没有估计有限 k 的最小起点，也未用于构造任何 Lean 证明项。
