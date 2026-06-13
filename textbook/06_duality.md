# 第 6 章 扰动与 Lagrange 对偶

## 6.1 对偶函数为何给出下界

对 Lagrangian $L(x,\lambda,\nu)$，定义对偶函数

$$
g(\lambda,\nu)=\inf_x L(x,\lambda,\nu).
$$

对任意 primal 可行 $x$ 和 $\lambda\geq0$，

$$
g(\lambda,\nu)\leq L(x,\lambda,\nu)\leq f_0(x).
$$

因此 $g$ 是原问题最优值的下界，这就是弱对偶。最大化这个下界得到对偶问题：

$$
d^*=\sup_{\lambda\geq0,\nu}g(\lambda,\nu)\leq p^*.
$$

注意 $g$ 是一族关于 $(\lambda,\nu)$ 的仿射函数的逐点下确界，所以它总是凹函数。

## 6.2 强对偶与对偶间隙

$p^*-d^*$ 称为 duality gap。强对偶表示间隙为零。凸性本身并不总够，Slater 条件要求
存在严格满足所有凸不等式约束并满足仿射等式约束的点，它排除许多边界退化并保证强对偶与
乘子存在。

## 6.3 扰动与敏感性

把约束右端改为扰动 $u,v$，定义价值函数

$$
p(u,v)=\inf_x\{f_0(x): f_i(x)\leq u_i,\ h(x)=v\}.
$$

最优乘子描述 $p$ 在原点附近的支撑超平面。直观上，$\lambda_i^*$ 衡量放宽第 $i$
个资源约束一单位可带来的最优值改善，因而称为影子价格。

## 6.4 鞍点

若

$$
L(x^*,\lambda,\nu)\leq L(x^*,\lambda^*,\nu^*)
\leq L(x,\lambda^*,\nu^*)
$$

对允许的 $x,\lambda,\nu$ 成立，则该点是 Lagrangian 鞍点。左侧表示乘子无法提高已可行
点的 Lagrangian，右侧表示原变量无法降低固定最优乘子下的 Lagrangian。鞍点把 primal
最优、dual 最优和零间隙统一起来。

## 6.5 推导对偶的流程

1. 写 Lagrangian，并明确乘子符号；
2. 对 $x$ 求下确界；
3. 找出下确界有限的条件；
4. 最大化所得对偶函数；
5. 用 primal/dual 可行性与间隙验证候选解。

## 本章出口

能从定义证明弱对偶；能推导简单二次规划的对偶；能用敏感性解释乘子，而不只把它当作公式
中的未知数。

