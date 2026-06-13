# 第 2 章 分析与微分基础

## 2.1 存在性：为什么最优解不一定存在

Weierstrass 定理说：连续函数在非空紧集上取得最大值和最小值。在有限维空间中，紧等价于
闭且有界。可行集不紧时，coercivity 可以阻止最优序列逃向无穷：

$$
\|x\|\to\infty \quad\Rightarrow\quad f(x)\to\infty.
$$

若 $f$ 连续且 coercive，$X$ 非空闭，则选任意可行点 $x_0$。水平集
$\{x\in X:f(x)\leq f(x_0)\}$ 闭且有界，因此紧；最优解可在该水平集上取得。

## 2.2 梯度和方向导数

可微函数在 $x$ 附近满足

$$
f(x+d)=f(x)+\nabla f(x)^\top d+o(\|d\|).
$$

梯度不是“导数组成的向量”这么简单；它表示一阶变化率的线性函数。在 Euclidean 范数下，
最速下降方向为 $-\nabla f(x)$。方向导数存在并不保证函数可微。

例：对 $f(x)=\frac12\|Ax-b\|^2$，

$$
\nabla f(x)=A^\top(Ax-b),\qquad \nabla^2f(x)=A^\top A.
$$

## 2.3 Hessian 与二阶信息

二阶可微时，

$$
f(x+d)=f(x)+\nabla f(x)^\top d+
\frac12d^\top\nabla^2f(x)d+o(\|d\|^2).
$$

若 $\nabla f(x^*)=0$ 且 $\nabla^2f(x^*)\succ0$，则 $x^*$ 是严格局部极小点。半正定
Hessian 只是必要条件之一，不足以保证极小，例如 $f(x)=x^3$ 在原点的 Hessian 为零。

## 2.4 Lipschitz 梯度与下降引理

若

$$
\|\nabla f(x)-\nabla f(y)\|\leq L\|x-y\|,
$$

则沿线段积分可得下降引理

$$
f(y)\leq f(x)+\nabla f(x)^\top(y-x)+\frac L2\|y-x\|^2.
$$

它把未知函数用可控制的二次上界替代，是梯度法收敛分析的基础。

## 2.5 易错点

- 闭集不一定有界；有界集不一定闭。
- $\nabla f(x)=0$ 只是一阶必要条件。
- 正定与每个元素为正无关；应检查二次型或特征值。
- 数值有限差分步长过小时会受浮点消减误差影响。

## 本章出口

能判断最优解存在性，能从矩阵表达式推导梯度和 Hessian，能解释 Taylor 展开中余项的作用。

