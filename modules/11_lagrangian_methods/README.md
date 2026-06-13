# 11 对偶上升、乘子法与 ADMM

正文：[`textbook/11_lagrangian_methods.md`](../../textbook/11_lagrangian_methods.md)

## 学习目标

掌握 dual ascent、method of multipliers、augmented Lagrangian 和 ADMM 的推导与适用结构。

## 核心理论

对偶上升在乘子空间优化对偶函数。增广 Lagrangian 加入二次可行性惩罚，使对偶函数更平滑，
又避免纯罚函数参数无限增大。ADMM 对可分目标交替最小化增广 Lagrangian，适合分布式和
结构化复合问题，但残差与参数选择必须谨慎。

## 必做证明与实验

- 从 equality-constrained Lagrangian 推导 dual ascent。
- 解释乘子法与 quadratic penalty 的差异。
- 推导 consensus form 的 ADMM 更新。
- 实现 ADMM Lasso，并同时绘制 primal 与 dual residual。

## 验收

- [ ] 能由问题结构识别可分裂变量。
- [ ] 能解释 primal/dual residual 的意义。
- [ ] 能说明增广项为何不改变可行点上的目标值。
