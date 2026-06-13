# 12 一般非线性约束与 SQP

正文：[`textbook/12_nonlinear_constraints.md`](../../textbook/12_nonlinear_constraints.md)

## 学习目标

掌握 LICQ、MFCQ、二阶必要/充分条件、Lagrangian Hessian 和 sequential quadratic
programming。

## 核心理论

一般非线性约束问题的 KKT 条件是局部必要条件，需要约束资格。二阶条件只在临界锥方向上
检查 Lagrangian Hessian。SQP 在每一步构建目标的二次模型和约束的线性模型，其子问题本身
是二次规划；全局化通常依赖 merit function 或 filter。

## 必做证明与实验

- 比较 LICQ、MFCQ 和 Slater 条件的角色。
- 推导 equality-constrained 二阶必要条件。
- 从 Newton 法求解 KKT 方程推导 SQP 子问题。
- 构造 KKT 点不是局部最优点的例子。

## 验收

- [ ] 能说明活跃集与临界锥。
- [ ] 能区分一阶必要、一阶充分与二阶充分条件。
- [ ] 能解释 SQP 为什么需要全局化策略。
