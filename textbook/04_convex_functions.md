# 第 4 章 凸函数、次梯度与共轭

## 4.1 凸函数

扩展实值函数 $f:\mathbb R^n\to(-\infty,+\infty]$ 是凸函数，若其定义域凸且

$$
f(\theta x+(1-\theta)y)
\leq \theta f(x)+(1-\theta)f(y).
$$

使用 $+\infty$ 可把约束编码为 indicator function：
$\delta_C(x)=0$ 当 $x\in C$，否则为 $+\infty$。当且仅当 $C$ 凸时，
$\delta_C$ 凸。

## 4.2 一阶与二阶刻画

可微函数在凸开集上凸，当且仅当

$$
f(y)\geq f(x)+\nabla f(x)^\top(y-x),\qquad\forall x,y.
$$

因此凸函数的切平面是全局下界。若二阶可微，则凸性等价于
$\nabla^2f(x)\succeq0$。严格凸保证最优解至多一个；强凸还提供二次增长：

$$
f(y)\geq f(x)+\nabla f(x)^\top(y-x)+\frac\mu2\|y-x\|^2.
$$

## 4.3 次梯度

向量 $g$ 是 $f$ 在 $x$ 的次梯度，若

$$
f(y)\geq f(x)+g^\top(y-x),\qquad\forall y.
$$

所有次梯度构成 $\partial f(x)$。例如

$$
\partial |x|=
\begin{cases}
\{1\},&x>0,\\
[-1,1],&x=0,\\
\{-1\},&x<0.
\end{cases}
$$

对适当凸函数，$x^*$ 全局最优当且仅当 $0\in\partial f(x^*)$。

## 4.4 共轭函数

Fenchel 共轭定义为

$$
f^*(y)=\sup_x\{y^\top x-f(x)\}.
$$

它是仿射函数的逐点上确界，所以总是凸函数。共轭把原变量上的几何转换到斜率空间，是对偶
推导和近端方法的重要工具。Fenchel--Young 不等式为

$$
f(x)+f^*(y)\geq x^\top y,
$$

取等当且仅当 $y\in\partial f(x)$。

## 4.5 保持凸性的操作

非负加权和、逐点上确界、仿射复合保持凸性。复合规则必须检查单调性，不能仅凭“两个函数都
凸”便断言复合凸。

## 本章出口

能用一阶不等式证明凸性；能计算简单函数的次微分和共轭；能把约束写成 indicator function。

