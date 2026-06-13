# 凸优化自学讲义

这是一份与仓库配套、可顺序阅读的中文讲义。它负责建立知识主线，但不复刻或替代
Bertsekas 原书。遇到讲义省略的技术细节，应按章末主题去原书查阅。

## 三类材料分别做什么

| 材料 | 作用 | 使用时机 |
|---|---|---|
| `textbook/` | 正文：解释概念、定理、证明与算法 | 每个模块最先阅读 |
| `modules/` | 任务单：学习目标、必做证明、验收标准 | 阅读正文前后各看一次 |
| Bertsekas 原书 | 权威参考：完整理论、严格细节和更多结果 | 初读后按主题查阅 |

Notebook 是实验，不是正文；`src/` 是算法实现，不是笔记；`exercises/` 用来检验是否真正掌握。

## 公式显示

讲义使用 GitHub-compatible Markdown 数学语法：行内公式写作 `$...$`，独立公式写作
`$$...$$`。应在 GitHub、支持数学公式的 Markdown Preview 或 Jupyter 中阅读；终端中的
`cat`、`less` 和普通文本编辑视图只会显示公式源码，不会渲染公式。

## 每章的正确用法

1. 先读对应 `modules/*/README.md`，用 5 分钟确认本章问题。
2. 阅读讲义正文，第一次只抓定义、定理假设和结论。
3. 合上讲义，独立重建标有“关键推导”的证明。
4. 做 `exercises/problem_sets.md` 对应题目，卡住后才看提示。
5. 运行对应 Notebook，运行前写下预测。
6. 阅读或实现 `src/convex_optimization/` 中的算法。
7. 按模块验收标准闭卷复盘，并更新 `PROGRESS.md`。

不要连续阅读多章而不做证明。建议一章用一至两周完成。

## 目录

| 章 | 正文 | 对应模块 |
|---|---|---|
| 1 | [优化问题与证明语言](01_foundations.md) | 01 |
| 2 | [分析与微分基础](02_analysis.md) | 02 |
| 3 | [凸集、投影与分离](03_convex_sets.md) | 03 |
| 4 | [凸函数、次梯度与共轭](04_convex_functions.md) | 04 |
| 5 | [最优性条件与 KKT](05_optimality.md) | 05 |
| 6 | [扰动与 Lagrange 对偶](06_duality.md) | 06 |
| 7 | [光滑无约束优化](07_unconstrained.md) | 07 |
| 8 | [投影与可行方向方法](08_constrained_descent.md) | 08 |
| 9 | [非光滑与近端优化](09_nonsmooth.md) | 09 |
| 10 | [罚函数与障碍函数](10_penalty_barrier.md) | 10 |
| 11 | [增广 Lagrangian 与 ADMM](11_lagrangian_methods.md) | 11 |
| 12 | [一般非线性约束与 SQP](12_nonlinear_constraints.md) | 12 |
| 13 | [凸建模案例](13_applications.md) | 13 |
| 14 | [综合项目指南](14_capstone.md) | 14 |

## 阅读约定

- `dom f` 表示函数的有效定义域。
- 所有向量默认是列向量，内积为 $x^\top y$。
- 除非特别说明，范数是 Euclidean 范数。
- “凸优化问题”要求目标函数凸、不等式约束函数凸、等式约束仿射。
- 定理中的每个假设都应被检查，尤其是凸性、闭性、可微性和约束资格。
