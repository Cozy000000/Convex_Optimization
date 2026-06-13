# 精选题解

## 03.1 闭凸集上的投影唯一

存在性来自距离函数连续以及可将搜索限制到一个有界 sublevel set。设 \(u\neq v\) 都是
\(x\) 到闭凸集 \(C\) 的投影，最小距离为 \(d\)。凸性保证
\(m=(u+v)/2\in C\)。平行四边形恒等式给出

\[
\|x-m\|^2=\frac12\|x-u\|^2+\frac12\|x-v\|^2-\frac14\|u-v\|^2<d^2,
\]

与 \(d\) 的最小性矛盾，因此投影唯一。

## 05.1 法锥形式的凸最优性条件

若 \(0=s+n\)，其中 \(s\in\partial f(x^*)\)、\(n\in N_X(x^*)\)，则对任意 \(x\in X\)，

\[
f(x)\ge f(x^*)+s^\top(x-x^*)=f(x^*)-n^\top(x-x^*)\ge f(x^*).
\]

因此条件充分。必要性可以把约束写成 indicator function：
\(x^*\) 最优当且仅当 \(0\in\partial(f+\delta_X)(x^*)\)。在适当正则条件下使用次微分
和规则，得到 \(0\in\partial f(x^*)+N_X(x^*)\)。这一步不能忽略和规则所需条件。

## 06.1 弱对偶

对任意 primal feasible \(x\) 与满足 \(\lambda\ge0\) 的 dual feasible 乘子，

\[
L(x,\lambda,\nu)=f(x)+\lambda^\top g(x)+\nu^\top h(x)\le f(x).
\]

而对偶函数 \(q(\lambda,\nu)=\inf_z L(z,\lambda,\nu)\le L(x,\lambda,\nu)\)。因此
\(q(\lambda,\nu)\le f(x)\)。分别对两侧取 supremum 与 infimum，得到 \(d^*\le p^*\)。

## 09.1 L1 proximal operator

问题按坐标分解为
\(\min_z \frac12(z-v)^2+\tau|z|\)。当 \(z>0\) 时驻点为 \(v-\tau\)，仅在
\(v>\tau\) 有效；当 \(z<0\) 时驻点为 \(v+\tau\)，仅在 \(v<-\tau\) 有效；其余情形
最优点为零。因此

\[
\operatorname{prox}_{\tau|\cdot|}(v)=\operatorname{sign}(v)\max(|v|-\tau,0).
\]

