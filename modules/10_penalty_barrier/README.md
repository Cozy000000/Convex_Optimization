# 10 罚函数、障碍函数与内点思想

正文：[`textbook/10_penalty_barrier.md`](../../textbook/10_penalty_barrier.md)

## 学习目标

掌握 quadratic penalty、exact penalty、log barrier 和中心路径；理解可行性与病态性的权衡。

## 核心理论

罚函数从外部惩罚约束违反，通常需要罚参数趋于无穷，导致条件数恶化。障碍函数在可行域
内部阻止靠近边界，参数趋于零时沿中心路径逼近原问题解。Exact L1 penalty 在足够大但有限
的参数下可以保持原问题解。

## 必做证明与实验

- 推导 equality quadratic penalty 的一阶条件。
- 解释 penalty 参数增大为何造成 Hessian 病态。
- 推导 log barrier 的梯度和 Hessian。
- 对二维约束问题绘制罚函数轨迹与中心路径。

## 验收

- [ ] 能比较 penalty 与 barrier 对初始点的要求。
- [ ] 能说明为何不能简单令参数等于极限值。
- [ ] 能用 KKT 条件解释中心路径极限。
