# 来源、署名与许可

QingCaiA，2026 年 12 月 13 日。OpenAI Codex 参与研究设计、证明、Lean 形式化、结构检验、核查及撰写。无外部同行评审。

* Lean 源码、脚本与配置采用 [MIT](LICENSE)，保留直接来源的 MIT 全文。
* 论文、说明、图、索引与查新采用 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)。再使用时请注明 QingCaiA、[作品链接](https://github.com/QingCaiA/rainbow-mixed-bridges)、许可证及所作更改。

## 源码履历

[逐一摘要](verification/upstream.tsv) 列出与 QingCaiA 的 [rainbow-rooted-substitution 固定提交](https://github.com/QingCaiA/rainbow-rooted-substitution/tree/ef21fa4acf104af2971e6cb53047b683b9976345) 逐字节一致的 151 个 Lean 模块和 7 项复验、配置与许可文件，来自 Exponent100 和 Sharp100 的导入闭包。[上游归属](https://github.com/QingCaiA/rainbow-rooted-substitution/blob/ef21fa4acf104af2971e6cb53047b683b9976345/NOTICE.md) 记录前序版本，包括 rainbow-quota-spectrum 和 rainbow-triangle-ranks。

Corridor106 从同作者 [rainbow-path-transfer 34757c4](https://github.com/QingCaiA/rainbow-path-transfer/tree/34757c4be5f19607a01bd9df0a77bd94a26bc66a) 的 FreeBridge 与 Connect 中的 bridge_room 组合而成，遵守其 [MIT 许可](https://github.com/QingCaiA/rainbow-path-transfer/blob/34757c4be5f19607a01bd9df0a77bd94a26bc66a/LICENSE)。该大度长路结果属于前作。

本次其余 106 后缀模块中，Residual106 改写 Supply100 的秩选择，Even106 改写 Abundance96，Promote106 使用 Relay92 的扇形选择，Sharp106 沿用 Sharp100 的取整和反向界。Law106、Odd106、Classification106 和 Geometry106 复用起点、森林嵌入和挂臂图的证明框架。verify.py 和 Audit.lean 根据直接上游改写。新增的传递定理、五步样本、路径粘合及非树形判据见 [定理索引](CLAIMS.md)。文件后缀与具名声明数量不表示独立原创结论的数量。

不分发 Lean 工具链、外部依赖、编译缓存或外部文献全文。以下为实际锁定版本的许可证与原始说明。

| Dependency | License at the version used |
|---|---|
| Lean 4.19.0 | [Apache 2.0](https://github.com/leanprover/lean4/blob/v4.19.0/LICENSE) and [bundled notices](https://github.com/leanprover/lean4/blob/v4.19.0/LICENSES) |
| mathlib | [Apache 2.0](https://github.com/leanprover-community/mathlib4/blob/c44e0c8ee63ca166450922a373c7409c5d26b00b/LICENSE) |
| plausible | [Apache 2.0](https://github.com/leanprover-community/plausible/blob/77e08eddc486491d7b9e470926b3dbe50319451a/LICENSE) |
| LeanSearchClient | [Apache 2.0](https://github.com/leanprover-community/LeanSearchClient/blob/25078369972d295301f5a1e53c3e5850cf6d9d4c/LICENSE) |
| importGraph | [Apache 2.0](https://github.com/leanprover-community/import-graph/blob/e6a9f0f5ee3ccf7443a0070f92b62f8db12ae82b/LICENSE) |
| ProofWidgets | [Apache 2.0](https://github.com/leanprover-community/ProofWidgets4/blob/c4919189477c3221e6a204008998b0d724f49904/LICENSE) |
| aesop | [Apache 2.0](https://github.com/leanprover-community/aesop/blob/5d50b08dedd7d69b3d9b3176e0d58a23af228884/LICENSE) |
| Qq | [Apache 2.0](https://github.com/leanprover-community/quote4/blob/fa4f7f15d97591a9cf3aa7724ba371c7fc6dda02/LICENSE) |
| batteries | [Apache 2.0](https://github.com/leanprover-community/batteries/blob/f5d04a9c4973d401c8c92500711518f7c656f034/LICENSE) |
| Cli | [MIT](https://github.com/leanprover/lean4-cli/blob/02dbd02bc00ec4916e99b04b2245b30200e200d0/LICENSE) |
