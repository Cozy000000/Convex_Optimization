# 第 7 章 光滑无约束优化

## 7.1 梯度法

对 $\min_x f(x)$，梯度法为

$$
x_{k+1}=x_k-\alpha_k\nabla f(x_k).
$$

若 $\nabla f$ 是 $L$-Lipschitz，下降引理给出

$$
f(x-\alpha\nabla f(x))
\leq f(x)-\alpha(1-\alpha L/2)\|\nabla f(x)\|^2.
$$

所以 $0<\alpha<2/L$ 保证下降。对凸函数，常数步长可得到
$O(1/k)$ 的函数值收敛；若再有强凸性，则可线性收敛。

## 7.2 步长选择

固定步长依赖 $L$ 的估计。Armijo 回溯从候选步长开始缩小，直到

$$
f(x+\alpha d)\leq f(x)+c\alpha\nabla f(x)^\top d.
$$

它只接受产生足够下降的步长。方向必须满足
$\nabla f(x)^\top d<0$，否则回溯无法解决方向错误。

## 7.3 Newton 法

用二阶 Taylor 模型近似目标：

$$
m_k(d)=f(x_k)+\nabla f(x_k)^\top d+
\frac12d^\top\nabla^2f(x_k)d.
$$

模型最小点满足

$$
\nabla^2f(x_k)d_k=-\nabla f(x_k).
$$

Newton 法利用曲率自动缩放不同方向，局部可二次收敛；但 Hessian 非正定时，Newton 方向
可能不是下降方向，因此全局化通常配合阻尼、线搜索或 trust region。

## 7.4 条件数

对正定二次函数 $f(x)=\frac12x^\top Qx-b^\top x$，梯度法各特征方向独立收缩。条件数
$\kappa(Q)=\lambda_{\max}/\lambda_{\min}$ 越大，狭长水平集越明显，梯度法越慢。
预条件的目标是改变几何，使不同方向尺度接近。

## 7.5 停止条件

无约束光滑问题通常监控 $\|\nabla f(x_k)\|$、相对目标变化和步长。仅凭“迭代次数用完”
或“目标看起来平了”不能说明达到最优。

## 本章出口

能从下降引理推导梯度法步长范围；能解释 Newton 步来自二次模型；能用条件数预测算法表现。

