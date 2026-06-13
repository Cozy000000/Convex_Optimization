# 第 9 章 非光滑与近端优化

## 9.1 次梯度法

凸函数不可微时，可选 $g_k\in\partial f(x_k)$ 并迭代

$$
x_{k+1}=x_k-\alpha_kg_k.
$$

次梯度不一定是下降方向，单步目标可能上升。其收敛依赖步长序列和最佳历史值；典型最坏情况
速度为 $O(1/\sqrt{k})$，明显慢于光滑凸优化。

## 9.2 Proximal operator

对闭凸函数 $h$，定义

$$
\operatorname{prox}_{\alpha h}(v)
=\arg\min_x\left\{h(x)+\frac1{2\alpha}\|x-v\|^2\right\}.
$$

二次项带来强凸性，通常保证解唯一。对 $h(x)=\lambda\|x\|_1$，prox 是逐坐标软阈值：

$$
\operatorname{prox}_{\alpha\lambda\|\cdot\|_1}(v)_i
=\operatorname{sign}(v_i)\max(|v_i|-\alpha\lambda,0).
$$

这解释了 L1 正则为何产生精确零坐标。

## 9.3 近端梯度

对复合问题 $F(x)=f(x)+h(x)$，其中 $f$ 光滑凸、$h$ 凸但可能非光滑，

$$
x_{k+1}=\operatorname{prox}_{\alpha h}
(x_k-\alpha\nabla f(x_k)).
$$

它最小化 $f$ 的局部二次上界加上原样保留的 $h$。当 $h=\delta_C$ 时，prox 就是
投影，因此投影梯度是近端梯度的特例。

## 9.4 最优性残差

近端梯度映射

$$
G_\alpha(x)=\frac1\alpha
\left(x-\operatorname{prox}_{\alpha h}(x-\alpha\nabla f(x))\right)
$$

为零等价于 $0\in\nabla f(x)+\partial h(x)$。这是比目标变化更有理论含义的停止条件。

## 本章出口

能推导软阈值；能识别适合近端拆分的 `smooth + simple nonsmooth` 结构；能解释次梯度法为何
不保证逐步下降。

