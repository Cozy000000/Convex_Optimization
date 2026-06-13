# 08 投影与可行方向方法

正文：[`textbook/08_constrained_descent.md`](../../textbook/08_constrained_descent.md)

## 学习目标

理解投影梯度、可行方向、Frank-Wolfe 和 reduced-gradient 方法如何利用可行集结构。

## 核心理论

投影梯度先执行无约束梯度步，再投影回集合。固定点条件
$x=P_X(x-\alpha\nabla f(x))$ 等价于凸约束问题的一阶最优性条件。Frank-Wolfe 用线性
最小化 oracle 代替投影，适合投影昂贵但线性优化容易的集合。

## 必做证明与实验

- 证明投影梯度固定点与最优性条件等价。
- 推导投影梯度的下降性质。
- 比较 box、simplex 和 affine set 上的投影成本。
- 使用 `projected_gradient` 解非负 least squares。

## 验收

- [ ] 能选择投影法或 linear-oracle 方法。
- [ ] 能用 gradient mapping 作为终止条件。
- [ ] 能解释“始终可行”和“最终趋于可行”的区别。
