# 05 最优性条件与约束资格

正文：[`textbook/05_optimality.md`](../../textbook/05_optimality.md)

## 学习目标

从可行方向、法锥和次梯度出发统一无约束、集合约束和不等式约束的最优性条件。

## 核心理论

凸问题 $\min_{x\in X}f(x)$ 的最优性可以写为
$0\in\partial f(x^*)+N_X(x^*)$。光滑情形等价于
$\nabla f(x^*)^\top(x-x^*)\geq0,\ \forall x\in X$。KKT 条件是法锥表示可由活跃约束
梯度生成时的具体形式；约束资格保证这种表示成立。

## 必做证明与实验

- 证明凸问题的一阶条件充分且必要。
- 从法锥条件推导线性不等式约束下的 KKT。
- 构造缺少约束资格时乘子不存在的例子。
- 用 `gradient_mapping` 检查 box 约束问题。

## 验收

- [ ] 能写出 primal feasibility、dual feasibility、stationarity、complementarity。
- [ ] 能区分约束资格、KKT 必要性与 KKT 充分性。
- [ ] 能用残差而不是“迭代次数”判断近似最优。
