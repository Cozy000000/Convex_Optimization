# Convex Optimization: Theory, Proofs, and Practice

面向本科高年级学生的凸优化与约束优化自学仓库。课程以 Dimitri P.
Bertsekas 的《Convex Optimization Theory》和《Nonlinear Programming》
第三版为主要参考，采用中文讲解并保留英文术语。

本仓库不是原书内容的复刻。它将两本书的核心理论重新组织为一条适合自学的路线：

> 几何与分析基础 -> 凸分析 -> 最优性与对偶 -> 数值算法 -> 约束优化 -> 综合建模

## 先从哪里开始

仓库中不同目录承担不同职责：

- [`textbook/`](textbook/README.md) 是可顺序阅读的中文正文，从这里开始。
- `modules/` 是每章任务单与验收清单，不是 textbook。
- `exercises/` 和 `solutions/` 是习题、提示与精选题解。
- `notebooks/` 用数值实验建立直觉。
- `src/` 是算法实现，用来连接理论与程序。

第一次使用时，只做以下事情：

1. 阅读 `textbook/README.md` 和 `modules/01_foundations/README.md`。
2. 学习 `textbook/01_foundations.md`，独立完成对应必做证明。
3. 运行 `notebooks/01_finite_difference.ipynb`。
4. 完成 `exercises/problem_sets.md` 的 01 部分。
5. 按验收标准更新 `PROGRESS.md`，然后进入下一章。

## 如何学习

采用“仓库决定学习顺序，教材提供严谨细节，习题检验理解，代码验证直觉”的方式。不要尝试
同时从头到尾阅读两本 Bertsekas，也不要把“看懂证明”等同于“会证明”。

### 每周节奏

建议每周投入 8--12 小时：

| 时间 | 任务 |
|---|---|
| 3 小时 | 阅读模块讲义和教材对应内容 |
| 3 小时 | 独立完成证明与计算题 |
| 2 小时 | 编程实验 |
| 1 小时 | 闭卷复盘 |
| 1 小时 | 整理错误与疑问 |

一次学习建议不超过两小时。证明训练需要高频、持续进行。

### 每个模块的学习流程

#### 1. 建立问题意识

先阅读模块的“学习目标”和“核心理论”，不要立即阅读详细证明。尝试回答：

- 这个模块试图解决什么问题？
- 为什么已有工具不足？
- 新定义提供了什么能力？
- 结论依赖哪些假设？

例如，学习凸集的核心不是背诵定义，而是理解凸性为何能够让局部信息推出全局结论。

#### 2. 阅读教材

以仓库模块为主线，在 Bertsekas 中按主题查找对应内容。阅读时只记录：

- 定义；
- 定理的假设与结论；
- 证明主线；
- 一个反例；
- 尚未理解的问题。

不要逐字抄写教材。

#### 3. 独立重建证明

关闭教材，尝试完成模块中的“必做证明”。证明前先回答：

```text
已知什么？
需要证明什么？
可能使用哪些定义或定理？
证明的关键不等式是什么？
每个假设在哪里被使用？
去掉某个假设后是否仍成立？
```

卡住 30--45 分钟后，先查看 `solutions/hints.md`。仍无法完成时再阅读精选题解，并在第二天
关闭题解重新证明一次。

#### 4. 完成数值实验

运行对应的 `notebooks/` 实验，但运行前先写下预测。实验后回答：

- 结果是否符合理论？
- 使用什么残差判断收敛？
- 哪些参数会导致算法失败？
- 实验能够证明什么，不能证明什么？

#### 5. 闭卷验收

只有满足以下条件，才能在 `PROGRESS.md` 中勾选模块：

- 能准确写出核心定义；
- 能独立证明至少两个核心结论；
- 能构造一个反例；
- 能解释 Notebook 中的实验现象；
- 能从零实现或解释对应算法；
- 一周后仍能复述主要内容。

### 前四周安排

#### 第 1 周：证明与符号基础

- 阅读 `modules/01_foundations/README.md` 和 `docs/notation.md`。
- 区分 minimum、infimum、minimum value 和 minimizer。
- 练习充分条件、必要条件与构造反例。
- 运行 `notebooks/01_finite_difference.ipynb`。
- 建立自己的证明错误日志。

#### 第 2--3 周：分析基础

- 阅读 `modules/02_analysis/README.md`。
- 掌握范数、闭集、紧集、方向导数、梯度、Hessian 和 Taylor 展开。
- 独立证明连续 coercive 函数在非空闭集上取得最小值。
- 独立证明正定 Hessian 驻点是严格局部极小点。

#### 第 4 周：凸集入门

- 阅读 `modules/03_convex_sets/README.md`。
- 判断常见集合是否凸，并给出证明或反例。
- 证明闭凸集上的 Euclidean 投影唯一。
- 理解投影变分不等式。
- 运行 `notebooks/03_projection_geometry.ipynb`。

### 如何使用两本教材

《Convex Optimization Theory》主要用于学习：

- 凸集与凸函数；
- 分离理论；
- 次梯度；
- 对偶与凸最优性条件。

《Nonlinear Programming》第三版主要用于学习：

- 梯度法与 Newton 方法；
- 约束优化算法；
- 罚函数与乘子法；
- SQP 与一般非线性约束理论。

遇到同一主题时，先学习凸理论，再学习算法。例如：

```text
法锥与 KKT 理论
    -> 投影梯度和约束下降法
    -> 乘子法与 SQP
```

不要用“读完多少页”衡量进度。真正的掌握标准是：面对一个新问题，能够证明它是否凸，写出
最优性条件，选择合适算法，并使用残差判断算法是否真的得到了解。

## 快速开始

```bash
conda create -n convex-optimization python=3.10
conda activate convex-optimization
pip install -e ".[dev,notebooks]"
pytest
jupyter lab
```

CVXPY 是可选参考求解器，不替代从零实现算法：

```bash
pip install -e ".[reference]"
```

## 仓库结构

- `ROADMAP.md`：28 周学习路线。
- `PROGRESS.md`：可勾选的学习进度与验收记录。
- `textbook/`：14 章中文自学正文。
- `modules/`：14 个模块任务单与验收清单。
- `exercises/`：按模块组织的练习。
- `solutions/`：精选题解与证明提示。
- `notebooks/`：可执行数值实验。
- `src/convex_optimization/`：统一接口的算法实现。
- `tests/`：解析解、下降性、可行性和 KKT 残差测试。

## 当前实现

第一版提供梯度下降、阻尼 Newton、投影梯度、次梯度和近端梯度法，并包含可复用
的线搜索、投影、近端算子、数值梯度和 KKT 残差工具。后续学习时应按模块任务继续实现
拟 Newton、罚函数、障碍法、乘子法、ADMM 和 SQP。

## 参考书映射

课程按主题组织，不机械复刻章节顺序。每份讲义开头标明推荐阅读主题；不同印次的章节编号
可能不同，应以主题名为准。
