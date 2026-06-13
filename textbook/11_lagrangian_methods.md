# 第 11 章 增广 Lagrangian 与 ADMM

## 11.1 对偶上升

对等式约束 $Ax=b$，对偶函数的超梯度是 primal residual：

$$
\nu_{k+1}=\nu_k+\alpha_k(Ax_k-b),
\quad x_k\in\arg\min_x L(x,\nu_k).
$$

若普通 Lagrangian 对 $x$ 的极小化不稳定或不唯一，可加入平方残差。

## 11.2 增广 Lagrangian

$$
L_\rho(x,\nu)=f(x)+\nu^\top(Ax-b)
+\frac{\rho}{2}\|Ax-b\|^2.
$$

增广项在可行点为零，因此不改变原问题可行点上的目标，却改善子问题曲率。乘子法交替执行
原变量最小化和乘子更新，通常无需让 $\rho\to\infty$。

## 11.3 ADMM

对

$$
\min_{x,z} f(x)+g(z)\quad\text{s.t.}\quad Ax+Bz=c,
$$

ADMM 交替最小化增广 Lagrangian 的 $x$ 块与 $z$ 块，再更新乘子。scaled form 为

$$
\begin{aligned}
x^{k+1}&=\arg\min_x f(x)+\frac\rho2\|Ax+Bz^k-c+u^k\|^2,\\
z^{k+1}&=\arg\min_z g(z)+\frac\rho2\|Ax^{k+1}+Bz-c+u^k\|^2,\\
u^{k+1}&=u^k+Ax^{k+1}+Bz^{k+1}-c.
\end{aligned}
$$

primal residual 衡量约束违反；dual residual 衡量分裂变量最优性的一致性。两者都小才应停止。

## 本章出口

能从增广 Lagrangian 推导 ADMM；能解释变量分裂为何有用；能区分 primal residual 与 dual
residual。

