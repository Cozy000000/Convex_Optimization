# 模块练习

建议先独立完成，再查看 `solutions/hints.md`。标有 ★ 的题在 `solutions/selected.md` 中有详解。

## 01 Foundations

1. 写出“函数严格凸”的量词形式，并写出它的否定。
2. 给出驻点不是局部极小点的两个不同类型反例。

## 02 Analysis

1. ★ 证明连续 coercive 函数在非空闭集上取得最小值。
2. 推导 \(f(x)=\frac12\|Ax-b\|^2\) 的梯度和 Hessian。

## 03 Convex Sets

1. ★ 证明闭凸集 Euclidean 投影唯一。
2. 证明 projection onto affine set 的公式，并检查秩不足情形。

## 04 Convex Functions

1. ★ 证明可微函数的一阶凸性刻画。
2. 求 \(f(x)=|x|\) 和 indicator function 的共轭。

## 05 Optimality

1. ★ 证明 \(0\in\partial f(x^*)+N_X(x^*)\) 对凸问题充分必要。
2. 为 box 约束问题显式写出 KKT 条件。

## 06 Duality

1. ★ 从定义证明弱对偶。
2. 推导带单个等式约束二次规划的对偶，并解释乘子。

## 07 Unconstrained Optimization

1. ★ 从 Lipschitz gradient 推导下降引理。
2. 对二维二次函数计算固定步长梯度法的精确迭代式。

## 08 Constrained Descent

1. ★ 证明投影梯度固定点与一阶最优性条件等价。
2. 实现 simplex projection，并与通用约束求解器比较。

## 09 Nonsmooth Optimization

1. ★ 推导 L1 范数的 proximal operator。
2. 构造次梯度方向使当前目标上升的例子。

## 10 Penalty and Barrier

1. 对一个线性等式约束二次问题推导 quadratic penalty 解。
2. 解释罚参数趋于无穷时条件数如何变化。

## 11 Lagrangian Methods

1. 推导 consensus ADMM。
2. 证明增广 Lagrangian 在可行点上的增广项为零。

## 12 Nonlinear Constraints

1. 给出不满足 LICQ 但满足 MFCQ 的例子，或证明某候选不成立。
2. 从 KKT 方程的 Newton 步推导 equality-constrained SQP。

## 13 Applications

1. 证明 logistic loss 凸，并判断何时严格凸。
2. 为 Lasso 推导 KKT 条件，并用它判断某坐标何时为零。

## 14 Capstone

1. 提交项目 proposal：模型、凸性、算法、基线、残差和失败案例。
2. 完成闭卷概念图，将几何、最优性、对偶和算法连接起来。

