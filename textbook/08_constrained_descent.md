# 第 8 章 投影与可行方向方法

## 8.1 投影梯度

对闭凸集约束问题

$$
\min_{x\in C}f(x),
$$

投影梯度迭代为

$$
x_{k+1}=\Pi_C(x_k-\alpha\nabla f(x_k)).
$$

先沿负梯度移动，再投影回可行集。由于每次投影后都属于 $C$，算法保持 primal
feasibility。

## 8.2 梯度映射

定义

$$
G_\alpha(x)=\frac1\alpha
\left(x-\Pi_C(x-\alpha\nabla f(x))\right).
$$

$G_\alpha(x)=0$ 当且仅当
$-\nabla f(x)\in N_C(x)$，即满足一阶最优性条件。因此约束问题中应监控
$\|G_\alpha(x)\|$，而不是错误地要求 $\|\nabla f(x)\|$ 接近零。

## 8.3 可行方向

在边界点，允许的小步方向构成切锥 $T_C(x)$。可行下降方向满足

$$
d\in T_C(x),\qquad \nabla f(x)^\top d<0.
$$

若不存在这样的方向，则得到一阶驻点。投影梯度、Frank--Wolfe 和 active-set 方法都可被
理解为寻找满足几何约束的下降方向，但每步所解子问题不同。

## 8.4 Frank--Wolfe 思想

当线性优化比投影便宜时，可解

$$
s_k\in\arg\min_{s\in C}\nabla f(x_k)^\top s,\qquad
x_{k+1}=(1-\gamma_k)x_k+\gamma_ks_k.
$$

凸组合保证可行。Frank--Wolfe gap
$\nabla f(x_k)^\top(x_k-s_k)$ 同时是驻点度量和凸问题的次优性上界。

## 本章出口

能证明投影梯度固定点等价于一阶最优；能根据集合结构判断投影或线性优化哪个更便宜；能选择
正确残差。

