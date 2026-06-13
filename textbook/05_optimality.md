# 第 5 章 最优性条件与 KKT

## 5.1 从“最优”到可验证条件

考虑

$$
\min_{x\in C} f(x).
$$

若 $f$ 凸且 $C$ 闭凸，则最优性可写为

$$
0\in\partial f(x^*)+N_C(x^*),
$$

其中法锥

$$
N_C(x)=\{v:v^\top(z-x)\leq0,\ \forall z\in C\}.
$$

该条件表示目标函数的下降倾向被可行集边界的法向力抵消。它也等价于
$x^*=\operatorname{prox}_{f+\delta_C}(x^*)$ 一类固定点关系。

## 5.2 约束问题与 Lagrangian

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

## 5.3 KKT 何时成立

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

能从问题写出 Lagrangian 和 KKT；能区分 KKT 的必要性与充分性；能解释约束资格防止了什么
退化现象。

