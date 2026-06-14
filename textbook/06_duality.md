# 第 6 章 从 KKT 到 Lagrange 对偶

第 5 章使用 KKT 条件寻找并验证最优点。本章换一个问题：

> 为什么一组 KKT 乘子不仅能说明“无法继续下降”，还能给出原问题最优值的全局下界？

答案是 Lagrange 对偶。KKT 主要从原变量 $x$ 的角度描述最优性；对偶理论则把乘子
$(\lambda,\nu)$ 本身看作一个优化变量，用它构造最优性的数值证书。

## 6.1 从 KKT 乘子到下界证书

考虑原问题（primal problem）

$$
\begin{aligned}
\min_x\quad & f_0(x)\\
\text{s.t.}\quad & f_i(x)\leq0,\quad i=1,\ldots,m,\\
&h_j(x)=0,\quad j=1,\ldots,p.
\end{aligned}
$$

它的 Lagrangian 为

$$
L(x,\lambda,\nu)
=f_0(x)+\sum_{i=1}^m\lambda_i f_i(x)
+\sum_{j=1}^p\nu_jh_j(x),
\qquad \lambda\geq0.
$$

对任意 primal 可行点 $x$，因为 $f_i(x)\leq0$、$\lambda_i\geq0$ 且 $h_j(x)=0$，

$$
L(x,\lambda,\nu)\leq f_0(x).
$$

这说明：固定任意 $\lambda\geq0,\nu$ 后，Lagrangian 在全部可行点上都不超过原目标。
若进一步允许 $x$ 在整个空间中变化并取最低值，定义对偶函数

$$
g(\lambda,\nu)=\inf_xL(x,\lambda,\nu),
$$

便得到

$$
g(\lambda,\nu)
\leq L(x,\lambda,\nu)
\leq f_0(x),
\qquad \forall\text{ primal 可行 }x.
$$

因此，每个满足 $\lambda\geq0$ 的乘子都产生一个原问题最优值 $p^*$ 的下界：

$$
g(\lambda,\nu)\leq p^*.
$$

这就是弱对偶。它不要求原问题凸，也不要求 KKT 成立。

### 为什么乘子必须满足 $\lambda\geq0$

若某个 $\lambda_i<0$，由 $f_i(x)\leq0$ 无法推出
$\lambda_i f_i(x)\leq0$，于是 $L(x,\lambda,\nu)\leq f_0(x)$ 这条关键不等式可能失效。
所以不等式乘子的非负性既来自法锥几何，也来自构造下界的需要。

## 6.2 对偶问题：寻找最紧的下界

不同乘子给出不同下界。对偶问题就是寻找其中最大的一个：

$$
\begin{aligned}
\max_{\lambda,\nu}\quad &g(\lambda,\nu)\\
\text{s.t.}\quad &\lambda\geq0.
\end{aligned}
$$

记其最优值为 $d^*$。弱对偶给出

$$
d^*\leq p^*.
$$

差值

$$
p^*-d^*\geq0
$$

称为对偶间隙（duality gap）。若 $p^*=d^*$，称强对偶成立。

对偶函数 $g$ 是关于 $(\lambda,\nu)$ 的仿射函数族的逐点下确界，因此总是凹函数，即使原
问题非凸也是如此。最大化凹函数且约束 $\lambda\geq0$ 为凸优化问题，因此“对偶问题是凸
优化问题”与“对偶函数是凹函数”并不矛盾。

## 6.3 KKT 为什么能够关闭对偶间隙

假设原问题是凸问题，并且 $(x^*,\lambda^*,\nu^*)$ 满足 KKT。四类 KKT 条件分别在
primal 与 dual 之间承担不同作用。

### 第一步：primal feasibility 与 dual feasibility 产生下界

由 $x^*$ primal 可行、$\lambda^*$ dual 可行，

$$
g(\lambda^*,\nu^*)\leq L(x^*,\lambda^*,\nu^*)\leq f_0(x^*).
$$

### 第二步：complementary slackness 让 Lagrangian 回到原目标

由

$$
\lambda_i^*f_i(x^*)=0,\qquad h_j(x^*)=0,
$$

得到

$$
L(x^*,\lambda^*,\nu^*)=f_0(x^*).
$$

### 第三步：stationarity 让 $x^*$ 实现 Lagrangian 的下确界

当 $f_0,f_i$ 凸且 $h_j$ 仿射时，固定 $\lambda^*\geq0,\nu^*$ 后，
$L(\cdot,\lambda^*,\nu^*)$ 关于 $x$ 是凸函数。KKT 驻点条件

$$
0\in\partial_xL(x^*,\lambda^*,\nu^*)
$$

因此意味着 $x^*$ 是该 Lagrangian 的全局极小点：

$$
g(\lambda^*,\nu^*)
=\inf_xL(x,\lambda^*,\nu^*)
=L(x^*,\lambda^*,\nu^*).
$$

把三步连接起来：

$$
\boxed{
g(\lambda^*,\nu^*)
=L(x^*,\lambda^*,\nu^*)
=f_0(x^*)
=p^*
}
$$

所以 $\lambda^*,\nu^*$ 是 dual 最优解，$x^*$ 是 primal 最优解，并且对偶间隙为零。
这就是凸问题中 KKT 与强对偶之间最直接的联系。

> KKT 可以理解为：找到一个 primal 候选解和一个 dual 下界证书，并证明两者的目标值完全
> 相同。下界追上可行解时，两者只能同时最优。

## 6.4 完整例子：从 KKT 解到对偶证书

沿用第 5 章的核心约束，暂时省略在最优点处不活跃的非负约束：

$$
\begin{aligned}
\min_{x,y}\quad &(x-2)^2+(y-1)^2\\
\text{s.t.}\quad &x+y\leq2.
\end{aligned}
$$

令 $f_1(x,y)=x+y-2$，Lagrangian 为

$$
L(x,y,\lambda)
=(x-2)^2+(y-1)^2+\lambda(x+y-2),
\qquad \lambda\geq0.
$$

### 先用 KKT 求解

驻点条件为

$$
2(x-2)+\lambda=0,\qquad
2(y-1)+\lambda=0.
$$

因为无约束最优点 $(2,1)$ 违反约束，最优点处约束活跃。结合
$x+y=2$，得到

$$
\lambda^*=1,\qquad
(x^*,y^*)=\left(\frac32,\frac12\right).
$$

原问题最优值为

$$
p^*
=\left(\frac32-2\right)^2
+\left(\frac12-1\right)^2
=\frac12.
$$

### 再显式推导对偶函数

固定 $\lambda\geq0$，对 $x,y$ 最小化 Lagrangian。其极小点满足

$$
x(\lambda)=2-\frac{\lambda}{2},
\qquad
y(\lambda)=1-\frac{\lambda}{2}.
$$

代回 Lagrangian：

$$
\begin{aligned}
g(\lambda)
&=\inf_{x,y}L(x,y,\lambda)\\
&=\lambda-\frac12\lambda^2.
\end{aligned}
$$

所以对偶问题是

$$
\max_{\lambda\geq0}
\left(\lambda-\frac12\lambda^2\right).
$$

其最优解为 $\lambda^*=1$，对偶最优值为

$$
d^*=g(1)=\frac12=p^*.
$$

现在可以看到 KKT 四部分如何共同关闭间隙：

$$
\underbrace{g(1)}_{\text{dual 下界}}
=\underbrace{L\left(\frac32,\frac12,1\right)}_{\text{stationarity}}
=\underbrace{f_0\left(\frac32,\frac12\right)}_{\text{complementarity}}
=\underbrace{\frac12}_{\text{primal 最优值}}.
$$

若随便选择另一个 dual 可行乘子，例如 $\lambda=0$，只能得到较松的下界
$g(0)=0\leq p^*=1/2$。对偶优化的工作就是把这个下界不断向上推，直到可能与 primal
可行点的目标值相遇。

## 6.5 强对偶、Slater 条件与 KKT

弱对偶总成立，但强对偶不总成立。对凸问题，一个常用且易检查的充分条件是 Slater 条件：
存在某个点 $\bar x$ 满足

$$
f_i(\bar x)<0,\qquad h_j(\bar x)=0.
$$

也就是所有不等式约束都被严格满足，等式约束被满足。对上一节例子，$(0,0)$ 满足
$0+0<2$，因此 Slater 条件成立。

在常见闭性条件下，凸性加 Slater 条件带来：

1. 强对偶成立：$p^*=d^*$；
2. dual 最优乘子能够取得；
3. KKT 条件对 primal-dual 最优性充分且必要。

逻辑关系应这样记：

$$
\text{凸问题 + Slater}
\quad\Longrightarrow\quad
\text{强对偶与乘子存在}
\quad\Longrightarrow\quad
\text{可用 KKT 完整刻画最优解}.
$$

不要把“满足 KKT”“强对偶成立”和“Slater 成立”当作同一句话。Slater 是容易检查的充分
条件；强对偶是 primal 与 dual 最优值相等；KKT 是关于候选解与乘子的具体方程和不等式。

## 6.6 乘子为什么是影子价格

把第一个约束右端扰动为

$$
f_1(x)\leq u_1,
$$

并把等式约束扰动为 $h(x)=v$。定义价值函数

$$
p(u,v)
=\inf_x
\left\{
f_0(x):
f_i(x)\leq u_i,\ h(x)=v
\right\}.
$$

若 $(\lambda^*,\nu^*)$ 是原问题最优乘子，则弱对偶可推出

$$
p(u,v)
\geq p(0,0)-{\lambda^*}^\top u-{\nu^*}^\top v.
$$

因此乘子描述价值函数在原点处的支撑超平面。对不等式约束，增大 $u_i$ 表示放宽约束，
最优值通常下降；$\lambda_i^*$ 描述单位放宽所能带来的局部改善幅度。

在 6.4 节例子中，把约束改为 $x+y\leq2+u$。当 $u$ 接近零时，

$$
p(u)=\frac12(1-u)^2,
\qquad
p'(0)=-1=-\lambda^*.
$$

因此把资源上限放宽一个很小的量 $\Delta u$，最优值约减少
$\lambda^*\Delta u$。这正是影子价格的含义。若约束不活跃，则 KKT 给出
$\lambda_i^*=0$，小幅放宽它通常不会改善最优值。

## 6.7 鞍点：把 KKT 与对偶统一成一个图景

在强对偶成立并满足适当条件时，primal-dual 最优点形成 Lagrangian 鞍点：

$$
L(x^*,\lambda,\nu)
\leq L(x^*,\lambda^*,\nu^*)
\leq L(x,\lambda^*,\nu^*).
$$

右侧不等式表示：固定最优乘子后，stationarity 使 $x^*$ 最小化 Lagrangian。

左侧不等式表示：固定 primal 最优点后，primal feasibility 与 complementarity 使其他
dual 可行乘子无法超过最优乘子取得的值。

所以可以把整个理论链条概括为：

$$
\text{KKT}
\quad\Longleftrightarrow\quad
\text{Lagrangian 鞍点}
\quad\Longleftrightarrow\quad
\text{primal/dual 同时最优且零间隙},
$$

但该等价关系需要凸性、约束资格及最优解存在等适当条件，不能无条件使用。

## 6.8 推导对偶与验证答案的流程

面对一个具体问题：

1. 把所有不等式统一写成 $f_i(x)\leq0$；
2. 写 Lagrangian，并检查不等式乘子满足 $\lambda_i\geq0$；
3. 计算 $g(\lambda,\nu)=\inf_xL(x,\lambda,\nu)$；
4. 找出使该下确界有限的乘子条件；
5. 最大化 $g$，得到 dual 候选解；
6. 联立 KKT 求 primal 候选解；
7. 检查四类 KKT 条件；
8. 比较 $f_0(x)$ 与 $g(\lambda,\nu)$，用 duality gap 验证精度。

数值算法中，若找到 primal 可行点 $x$ 与 dual 可行点 $(\lambda,\nu)$，则

$$
f_0(x)-g(\lambda,\nu)\geq0
$$

是一个可计算的全局次优性证书。间隙足够小，便说明当前可行解已经接近全局最优。

## 本章出口

能从 KKT 四部分解释零对偶间隙；能从 Lagrangian 推导对偶函数和对偶问题；能用
primal-dual gap 验证候选解；能通过约束扰动解释最优乘子的影子价格含义。
