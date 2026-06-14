# 第 5 章 最优性条件与 KKT

## 5.1 锥：只保留方向的集合

非空集合 $K\subseteq\mathbb R^n$ 称为锥（cone），若

$$
x\in K,\quad \alpha\geq0
\quad\Longrightarrow\quad
\alpha x\in K.
$$

锥描述的是“允许哪些方向”，而不关心沿方向走多远。锥必须包含原点，但不一定凸。例如，
两条射线的并集可以是非凸锥。

若锥还满足

$$
x,y\in K,\quad \alpha,\beta\geq0
\quad\Longrightarrow\quad
\alpha x+\beta y\in K,
$$

则称为凸锥（convex cone）。常见例子包括：

- 非负正交锥：$\mathbb R_+^n=\{x:x_i\geq0\}$；
- 子空间：因为对子空间中的向量可进行任意实数缩放和相加；
- 半正定锥：$\mathbb S_+^n=\{X:X=X^\top,\ X\succeq0\}$。

半空间 $\{x:a^\top x\leq b\}$ 一般不是锥，因为缩放后未必仍满足约束；当 $b=0$ 时，
它才是锥。

### 对偶锥与极锥

给定锥 $K$，定义对偶锥

$$
K^*=\{y:y^\top d\geq0,\ \forall d\in K\},
$$

以及极锥

$$
K^\circ=\{y:y^\top d\leq0,\ \forall d\in K\}=-K^*.
$$

它们收集了与 $K$ 中全部方向保持固定夹角符号的向量。这个符号约定很重要：本讲义的法锥
使用“$\leq0$”，因此它与切锥的极锥对应。

## 5.2 切锥与法锥

设 $C$ 是可行集，$x\in C$。切锥 $T_C(x)$ 描述从 $x$ 出发一阶意义下可以进入的方向。
一种常用定义是

$$
T_C(x)=
\left\{
d:\ \exists\,x_k\in C,\ t_k\downarrow0,
\frac{x_k-x}{t_k}\to d
\right\}.
$$

若 $x$ 位于集合内部，则任意小方向都可行，所以 $T_C(x)=\mathbb R^n$；若 $x$ 位于边界，
切锥只保留沿边界或指向可行域内部的方向。

法锥定义为切锥的极锥：

$$
N_C(x)=T_C(x)^\circ
=\{v:v^\top d\leq0,\ \forall d\in T_C(x)\}.
$$

当 $C$ 为闭凸集时，它等价于更容易使用的形式

$$
N_C(x)=\{v:v^\top(z-x)\leq0,\ \forall z\in C\}.
$$

法锥中的向量指向可行域外侧，并与全部一阶可行方向成钝角。内部点满足
$N_C(x)=\{0\}$；边界越尖，法锥通常越大。

### 一维例子：$C=[0,+\infty)$

在内部点 $x>0$，

$$
T_C(x)=\mathbb R,\qquad N_C(x)=\{0\}.
$$

在边界点 $x=0$，

$$
T_C(0)=[0,+\infty),\qquad N_C(0)=(-\infty,0].
$$

可行方向只能向右，而外法向量指向左侧。这解释了为什么约束最优点的梯度不必为零：梯度
造成的下降倾向可能被边界阻挡。

## 5.3 从“最优”到可验证条件

考虑

$$
\min_{x\in C} f(x).
$$

若 $f$ 凸且 $C$ 闭凸，则最优性可写为

$$
0\in\partial f(x^*)+N_C(x^*),
$$

也就是存在 $g^*\in\partial f(x^*)$ 与 $v^*\in N_C(x^*)$，使

$$
g^*+v^*=0.
$$

该条件表示目标函数的下降倾向 $-g^*$ 恰好是一个法向量，被可行集边界阻挡。无约束问题中
$C=\mathbb R^n$，法锥只有零向量，因此条件退化为 $0\in\partial f(x^*)$。

光滑情形下，上述条件等价于变分不等式

$$
\nabla f(x^*)^\top(z-x^*)\geq0,\qquad \forall z\in C.
$$

这表示不存在使目标一阶下降的可行方向。该条件也等价于
$x^*=\operatorname{prox}_{f+\delta_C}(x^*)$ 一类固定点关系。

## 5.4 从活跃约束到 KKT

考虑

$$
\min_x f_0(x)\quad
\text{s.t.}\quad f_i(x)\leq0,\quad h_j(x)=0.
$$

Lagrangian 为

$$
L(x,\lambda,\nu)=f_0(x)+\sum_i\lambda_i f_i(x)+\sum_j\nu_jh_j(x),
\quad \lambda\geq0.
$$

KKT 条件包括：

1. primal feasibility：$f_i(x^*)\leq0,\ h_j(x^*)=0$；
2. dual feasibility：$\lambda_i^*\geq0$；
3. complementary slackness：$\lambda_i^*f_i(x^*)=0$；
4. stationarity：$0\in\partial_xL(x^*,\lambda^*,\nu^*)$。

互补松弛说明：不活跃约束的乘子必须为零。

定义活跃集

$$
\mathcal A(x^*)=\{i:f_i(x^*)=0\}.
$$

在光滑且满足适当约束资格时，活跃约束的梯度可以生成法锥：

$$
N_C(x^*)=
\left\{
\sum_{i\in\mathcal A(x^*)}\lambda_i\nabla f_i(x^*)
+\sum_j\nu_j\nabla h_j(x^*):
\lambda_i\geq0
\right\}.
$$

因此 KKT 并不是额外发明的一组公式，而是法锥最优性条件
$-\nabla f_0(x^*)\in N_C(x^*)$ 的坐标表示。非负乘子来自不等式约束外法向量只能取非负
组合；等式约束允许沿两个方向违反，因此其乘子没有符号限制。

## 5.5 KKT 具体例子：二维凸二次规划

考虑

$$
\begin{aligned}
\min_{x,y}\quad & (x-2)^2+(y-1)^2\\
\text{s.t.}\quad & x+y\leq2,\\
&x\geq0,\quad y\geq0.
\end{aligned}
$$

目标是在第一象限内寻找离点 $(2,1)$ 最近、且位于直线 $x+y=2$ 下方的点。无约束最优点
$(2,1)$ 不可行，所以最优点应落在边界 $x+y=2$ 上。

把约束统一写成 $f_i(x,y)\leq0$：

$$
f_1(x,y)=x+y-2,\qquad
f_2(x,y)=-x,\qquad
f_3(x,y)=-y.
$$

Lagrangian 为

$$
L=(x-2)^2+(y-1)^2
+\lambda_1(x+y-2)-\lambda_2x-\lambda_3y,
\qquad \lambda_i\geq0.
$$

四类 KKT 条件为

$$
\begin{aligned}
\text{stationarity:}\quad&
2(x-2)+\lambda_1-\lambda_2=0,\\
&2(y-1)+\lambda_1-\lambda_3=0,\\
\text{primal feasibility:}\quad&
x+y\leq2,\quad x\geq0,\quad y\geq0,\\
\text{dual feasibility:}\quad&
\lambda_1,\lambda_2,\lambda_3\geq0,\\
\text{complementarity:}\quad&
\lambda_1(x+y-2)=0,\quad \lambda_2x=0,\quad \lambda_3y=0.
\end{aligned}
$$

由于预期 $x>0,y>0$，非负约束不活跃。互补松弛给出
$\lambda_2=\lambda_3=0$。又因为资源约束活跃，$x+y=2$。驻点条件变为

$$
2(x-2)+\lambda_1=0,\qquad
2(y-1)+\lambda_1=0.
$$

所以 $x=2-\lambda_1/2$、$y=1-\lambda_1/2$。代入 $x+y=2$ 得

$$
\lambda_1=1,\qquad
(x^*,y^*)=\left(\frac32,\frac12\right).
$$

最后逐项检查：

- primal feasible：$\frac32+\frac12=2$，且两个坐标非负；
- dual feasible：$(\lambda_1,\lambda_2,\lambda_3)=(1,0,0)\geq0$；
- complementarity：所有 $\lambda_i f_i(x^*,y^*)=0$；
- stationarity：$\nabla f_0(x^*,y^*)=(-1,-1)$，而活跃约束外法向量为
  $\nabla f_1=(1,1)$，两者与乘子相加为零。

几何上，负梯度 $(1,1)$ 指向不可行区域，恰好落在活跃约束生成的法锥中。由于目标与约束都
凸，且存在严格可行点，例如 $(1/2,1/2)$，KKT 条件充分必要，因此该点是全局最优解。

### 一个不活跃约束的最小例子

考虑

$$
\min_x (x-1)^2\qquad \text{s.t.}\qquad x\geq0.
$$

写成 $-x\leq0$ 后，

$$
L(x,\lambda)=(x-1)^2-\lambda x,\qquad \lambda\geq0.
$$

最优点 $x^*=1$ 位于可行域内部，约束严格不活跃。互补松弛
$\lambda^*x^*=0$ 强制 $\lambda^*=0$，驻点条件随后退化为普通无约束条件
$2(x^*-1)=0$。这说明只有真正阻挡下降方向的约束才会获得非零乘子。

## 5.6 KKT 何时成立

KKT 不是对任意局部最优点自动成立。对一般非线性问题，需要 LICQ、MFCQ 等约束资格；对凸
问题，Slater 条件是常用的充分条件。若问题凸且 KKT 点存在，则 KKT 对全局最优充分；在
Slater 条件下，它通常也必要。

### 充分性的关键推导

若 $x^*$ 满足 KKT，则对任意可行 $x$，由凸性和驻点条件，

$$
f_0(x)\geq f_0(x^*)-\sum_i\lambda_i^*
\bigl(f_i(x)-f_i(x^*)\bigr)\geq f_0(x^*).
$$

最后一步使用可行性、对偶可行性与互补松弛。

## 本章出口

能解释锥、切锥和法锥之间的关系；能从法锥条件推导 Lagrangian 和 KKT；能独立求解并逐项
验证一个简单问题的 KKT 条件；能区分 KKT 的必要性与充分性。
