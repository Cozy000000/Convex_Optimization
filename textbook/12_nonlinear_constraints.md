# 第 12 章 一般非线性约束与 SQP

## 12.1 局部理论

一般非线性约束问题可能非凸，因此 KKT 点通常只表示局部一阶驻点。活跃集

$$
\mathcal A(x)=\{i:f_i(x)=0\}
$$

决定边界附近的一阶几何。LICQ 要求活跃约束梯度与等式约束梯度线性无关；MFCQ 更弱，它
要求存在能严格进入所有活跃不等式内部且保持等式一阶可行的方向。

## 12.2 二阶条件

约束问题的二阶条件不是检查整个空间上的
$\nabla_{xx}^2L\succ0$，而是检查满足一阶约束的临界方向。约束可以消除负曲率方向，因此
Lagrangian Hessian 在临界锥上正定即可支持严格局部极小。

## 12.3 SQP

Sequential Quadratic Programming 在每一步二次近似 Lagrangian，并线性化约束，求解
quadratic programming 子问题：

$$
\begin{aligned}
\min_d\quad &\nabla f(x_k)^\top d+\frac12d^\top B_kd\\
\text{s.t.}\quad&
f_i(x_k)+\nabla f_i(x_k)^\top d\leq0,\\
&h(x_k)+J_h(x_k)d=0.
\end{aligned}
$$

该子问题可视为对 KKT 方程做 Newton 步。实际算法还需 merit function 或 filter 来协调
目标下降和可行性改善。

## 12.4 验证候选解

至少报告 primal feasibility、stationarity、dual feasibility 和 complementarity residual。
仅报告目标值无法判断一个不可行点是否有意义。

## 本章出口

能解释约束资格的作用；能从 KKT Newton 系统理解 SQP；能正确写出并检查四类 KKT 残差。

