# IHKST 路线独立证明：从全包内禀空间到条件性渐近俘获

## 单篇证明稿（自足；条件性定理链）

**文件性质**：独立证明稿（路线级）。自足：本文所需定义、引理与证明都在文内；外部链接只提供背景与归属。

**日期**：2026 年 12 月 11 日

**状态**：条件性定理链。每一步都带显式假设；**不证明**复杂性分离，**不主张**存在一个度量同时满足全部结论（见 §8 的缺口）。

---

## 整理说明（入库时补，不属于原证明）

**来源与性质**：本稿依据 2026-12-10 至 12-11 的研究材料（[V0.9 续篇](IHKST-V0.9-续篇-曲率与渐近俘获.md)、[A0 稿](IHKST-A0-知识全包性与内禀空间无限维性.md)、[负曲率稿](IHKST-知识光锥容量与负曲率必要性.md)、[加厚稿](IHKST-计算图加厚与连续知识时空.md)）把"研究主线"整理成一条可逐行核对的证明链：

$$
\text{全包内禀空间}\to\text{计算图}\to\text{连续度量}\to\text{曲率约束}\to\text{因果实现}\to\text{条件性俘获}.
$$

它不是续篇的替代，而是一个自足的路线证明：把续篇中分散的命题重新陈述、补证或降级，并明确它们的假设互不相同。

**与库内既有结果的关系**（引用时按一处计数）：

- 命题 R1 的空间构造与 [V0.1 命题 5.1](IHKST-V0.1-内禀希尔伯特知识时空理论.md) 同构（〔实例〕；空间构造按一处计数），本文只给"全包判别 ⇒ 无限维"的证明。
- 命题 R3、R4 与 [负曲率稿](IHKST-知识光锥容量与负曲率必要性.md)、[加厚稿](IHKST-计算图加厚与连续知识时空.md) 同形〔对应 C17〕；本文是路线级复述，按一处计数。
- 命题 R6（分层事件构造）来自续篇命题 4；本文补出常数核算与完整证明（附录 A）。它把加厚稿注 8.5 的"固定 $\varepsilon$ 只能保有限窗口"升级为**全局精确**，代价是层长非一致（§5.4）。
- 命题 R7、R8 来自续篇 §6–§8；本文把俘获写成带假设的定理，把非唯一性写成反例命题。

**状态约定**：【已证】完整证明；【已证·条件性】依赖列出的假设；【构造例】只证明存在一个实例；【文献】经典结果；【待证】；【注】整理说明。

**整理改动**（相对续篇，逐条可核对）：

1. 把"路线"写成**七个条件性命题的合取**（命题 R1–R8），而不是一条链上必然推出的定理；续篇中"分支熵 → 俘获"的每一步都被单独标注假设。
2. 单位统一：图距以步计，几何长度 $=c_K\times$ 步数；事件判据写成 $d^{\mathrm{len}}=c_K(t_2-t_1)$。
3. 补出事件层构造的常数证明（附录 A）：合法路径 $\le c_K\Delta t$、非法路径 $\ge c_K(\Delta t+7/4)$，因此全局因果精确。
4. 把续篇的粗估计 $h_\theta\le2(d-1)\kappa c_K$ 改写为构造性熵桥 $h_\theta\le(1+\varepsilon)c_Kh_g$；并说明它与负曲率稿的常数差异（§4.6）。
5. 俘获定理写明三个行为假设（自由传播、方向密度一致有界、每次尝试 $t_{\min}\ge1$）与一个几何假设（**全局** $\sec\le-\kappa^2$）；局部负曲率不足（§6.4b 反例），主动改变方向时结论也失效（§6.4 注）。
6. 删除"有效知识/正确方向"一类价值语汇，统一用完整可达域、方向测度、首次离开时间（与续篇的修订一致）。

**复核记录（2026-12-11，外部复核）**：首版有两处实质错误与若干细节问题，均已更正并补反例：

1. **R7 不成立（最重要）**：首版把"全局 $\sec\le-\kappa^2$"弱化为"目标球附近"，方向测度估计只在全局负曲率下成立。§6.4b 给出反例（$\mathbb R\times S^1$、$f=a(2-\cos x)$：目标球附近 $K<-1/2$，但 $1/3$ 的方向在 $2L_n/c_K$ 内命中，且 $W(n^2)\ge1/3$）。现改为全局假设 H7′，并删除"尝试独立"（联合界不需要）。
2. **R2/R6 的光滑化**：首版用"$1+\eta$ 磨光吸收"，只能保证新距离 $\ge$ 旧距离$/(1+\eta)$，不足以恢复系数 $1$ 的下界。现改为**乘积领圈整片重合**的拼接：两侧在重合区度量逐点相同，最终度量 $C^\infty$ 且长度精确。
3. **H4 的口径**：首版写"曲率有上界"可保证体积下界，错误；双曲尖端（曲率恒为 $-a^2$）深处球体积坍缩是反例。现改为"一致有界几何（单射半径与曲率尺度）"。
4. **R3 的常数**：分离球的体积下界应为 $c_*(c_K/2)^d$（首版漏了因子）。
5. **R8 的限定**：两个度量的标记距离与标记事件因果相同，但完整连续时空的距离/因果不同；首版写"因果可达关系相同"过强。
6. **附录 B 的首项常数**：$\sin\alpha\sim2\sinh(\kappa r)e^{-\kappa L}$，$I_d(\alpha)\sim\alpha^{d-1}/((d-1)\int_0^\pi\sin^{d-2})$（首版分别漏了 $\sinh(\kappa r)$ 与 $d-1$）。
7. **R6 的两处措辞**：$\ell_t$ 随 $t$ 递增趋于 $c_K$（首版写反）；连续因果判据是 $\le$，等号只用于离散事件图的步数判据。

---

## §0 摘要与路线

**路线**（续篇的"研究主线"原文保留）：

$$
\boxed{
\begin{aligned}
&\text{全包且价值中立的原始知识宇宙}\\
&\to\ \text{全包内禀关系空间}\\
&\to\ \text{AI 逻辑与合法计算（统一时钟，固定 }c_K\text{）}\\
&\to\ \text{外在连续度量与曲率}\\
&\to\ \text{完整高维因果域}\\
&\to\ \text{价值中立的条件性渐近俘获}\\
&\to\ \text{与指定计算问题的对应（未证）}
\end{aligned}}
$$

**本文证明的结论**（逐条对应命题 R1–R8）：

1. **R1**：在全包判别族下，每个中心的内禀关系空间无限维、可分、完备，$\cong\ell^2(\mathbb N)$（§2）。
2. **R2**：对可逆、单位步、有界度的计算系统，任意 $d\ge2$、$\varepsilon>0$ 都存在完备光滑黎曼流形与映射，使 $c_KT\le d_g\le(1+\varepsilon)c_KT$；从而时间成本在多项式尺度上不变（§3）。
3. **R3/R4**：对满足 R2 的构造，计算图体积熵 $h_\theta$ 与几何体积熵 $h_g$ 满足 $h_\theta\le(1+\varepsilon)c_Kh_g$；若 $\operatorname{Ric}\ge-(d-1)\kappa^2g$，则 $\kappa\ge h_\theta/((1+\varepsilon)c_K(d-1))$。特别地 $h_\theta>0$ 时不可能处处 $\operatorname{Ric}\ge0$（§4）。
4. **R5**：指定二维加厚模型中，带 $m$ 个测地边界口的局部区域满足 $\int_\Omega K\,dA=2\pi(2-m)$（§4.5）。
5. **R6**：对不可逆计算的事件图，存在分层加厚构造，使
   $$E_1\preceq E_2\iff d_g\bigl(F(E_1),F(E_2)\bigr)\le c_K(t_2-t_1),$$
   对**全部**事件对成立；该构造的度量层长非一致、体积可坍缩（§5）。
6. **R7**：在**全局**截面曲率 $\le-\kappa^2$、自由传播、方向密度一致有界、每次尝试至少一单位时间的条件下，成功概率 $W(T)\le CTe^{-(d-1)\kappa L}$；若目标方向距离 $L_n/\ln n\to\infty$，则任意固定多项式预算下 $W\to0$（条件性渐近俘获，§6）。**局部**负曲率不够：§6.4b 有反例。
7. **R8**：同一组标记点之间的最短距离、同一组标记事件之间的因果可达关系可以对应不同曲率与不同体积增长（非唯一性反例，§7）。

**不主张**：

- 不主张存在**同一个**度量同时满足 R2–R7；本文的这些结论分属不同构造（§8 的缺口 G1）；
- 不主张 R7 对任意 AI 成立：方向密度有界、不主动转向是行为假设；
- 不主张 R6 的层收缩度量继承 R3/R4 的熵—曲率界（体积坍缩，§5.4）；
- 不主张任何复杂性分离（$P\ne NP$、$NP\ne RP$ 等）；
- 不主张 R1 的无限维方向在计算上不可压缩（维数 $\ne$ 复杂度，〔对应 C11〕）。

---

## §1 设定与假设

### 1.1 知识宇宙与全包性

**【公理 A0（摘要）】** 下列五条以摘要形式使用；逐条定义、状态与来源见 [A0 稿 §2](IHKST-A0-知识全包性与内禀空间无限维性.md)。

- **A0.1** 原始知识宇宙不预设推理逻辑、意义标准、价值排序、唯一判别标准、唯一度量。
- **A0.2** 判别方法本身属于知识，可按知识量子编码。
- **A0.3** 全包性：所有可编码关系都属于判别族；身份关系 $R_q(k,q')=\mathbf 1\{q'=q,\ q\ne k\}$ 在族内。
- **A0.4** 推理逻辑、组合方式由具体 AI 在有限资源下赋予。
- **A0.5** 知识光锥全包与价值中立：历史光锥 $\mathcal H_T$ 只由合法性与初始状态、时间预算决定；几何实现覆盖全部合法事件；目标区域只用于定义任务，不改变其他知识及路径的本体地位。

**【假设 H1】** 知识宇宙 $\mathcal K=\{k_1,k_2,\ldots\}$ 可数无限；A0.1–A0.5 成立。

### 1.2 关系族与内禀空间

**【假设 H1′（可数与良定）】** 判别族 $\mathscr D$ 可数；权重 $w_\alpha>0$ 且 $\sum_\alpha w_\alpha<\infty$；关系值归一化 $|R_\alpha(k,q)|\le1$。

定义中心规范化 $\widehat R_\alpha(k,q):=R_\alpha(k,q)-R_\alpha(k,k)$，关系向量与内禀空间

$$
\Phi_k(q)=\sum_{\alpha\in\mathscr D}\sqrt{w_\alpha}\,\widehat R_\alpha(k,q)\,e_\alpha\in\ell^2(\mathscr D),
\qquad
\mathcal H_k=\overline{\operatorname{span}}\{\Phi_k(q):q\in\mathcal K\}.
$$

（$\{e_\alpha\}$ 为标准正交基；$k\mapsto q$ 的身份关系记为 $\alpha(q)$。）

### 1.3 计算系统与事件图

**【假设 H2（计算系统）】** 固定 AI 的状态集 $\mathcal X_\theta$ 可数；一次标准操作 $X\to Y$ 耗时 $1$；每个状态度 $\le b<\infty$；在**成本几何**部分要求可逆（每条转移的反向也合法）。

- **状态图** $\mathcal G_\theta=(\mathcal X_\theta,\mathcal E_\theta)$：边长为 $c_K$；图距 $T_\theta(X,Y)$（步数）。
- **事件图** $\mathcal E_\theta^{\mathrm{ev}}$：事件 $E=(X,t)$（$X$ 在时刻 $t$ 可达），边 $(X,t)\to(Y,t+1)$；取无向化后记 $d_{\mathcal E}$（以步计）。事件图**不要求可逆**：反向边只用于距离计算，因果方向由时间标签恢复。

**【假设 H3（分支）】** 计算图体积熵

$$
h_\theta:=\limsup_{T\to\infty}\frac{\ln|\{X:\ T_\theta(X_0,X)\le T\}|}{T}
$$

满足 $h_\theta>0$（例如每步 $b\ge2$ 个互不合并的选择时 $h_\theta=\ln b$）。

### 1.4 几何与时空

**【假设 H5（几何来自逻辑）】** 存在完备光滑黎曼流形 $(\mathcal M_\theta,g_\theta)$ 与映射 $F_\theta:\mathcal X_\theta\to\mathcal M_\theta$，满足距离夹逼（命题 R2）；或采用 R2 的显式构造。

**静态直积时空**：$\mathfrak M=\mathbb R_\tau\times\mathcal M$，$G=-c_K^2d\tau^2+g$。类光曲线满足 $\|dx/d\tau\|_g=c_K$；因果判据为 $d_g\le c_K\Delta\tau$。

**【假设 H4（维数与正则性）】** 空间维数 $d\ge2$ 固定；空间具有一致有界几何（单射半径 $\ge\delta_0$、曲率在 $\delta_0$ 尺度有界），从而存在 $c_*>0$，使任意 $\delta\le\delta_0$ 的测地球体积 $\ge c_*\delta^d$。**仅"曲率有上界"不够**：双曲尖端 $dr^2+e^{-2ar}d\varphi^2$ 曲率恒为 $-a^2$，但深处半径 $\delta$ 的球体积 $\sim e^{-ar_0}\sinh(a\delta)\to0$。R2 的构造因构件种类有限、尺度统一而自动满足。

### 1.5 俘获部分的假设

**【假设 H6（传播律）】** 传播在目标区域按自由测地线进行（单位速度 $c_K$）；每次尝试的方向分布在单位球面上的密度关于归一化面积测度一致有界（常数 $D$）；每次尝试至少耗 $1$ 个时间单位；**不主动依据目标位置转向**。（联合界不需要尝试之间独立。）

**【假设 H7′（全局负曲率）】** $(\mathcal M,g)$ 完备单连通，且截面曲率**处处** $\le-\kappa^2$（$\kappa>0$）；目标球 $B(c_n,r)$ 的半径 $r$ 固定，$L_n>r$，且每次发射点到 $c_n$ 的距离 $\ge L_n$（发射点可不同，距离下界相同）。**局部负曲率不够**：§6.4b 给出反例。

**路线假设总表**

| 编号 | 内容 | 用于 |
| --- | --- | --- |
| H1, H1′ | 可数宇宙、全包公理、可数判别族与权重 | R1 |
| H2 | 可逆、单位步、有界度（成本）；事件图（因果） | R2、R6 |
| H3 | $h_\theta>0$ | R3、R4 |
| H4 | 固定维数、局部体积正则性 | R3 |
| H5 | 距离夹逼的几何（R2 构造） | R2–R4 |
| H6 | 自由传播、方向密度有界、每次尝试 $\ge1$ | R7 |
| H7′ | 全局 $\sec\le-\kappa^2$；目标球距离下界 $L_n>r$ | R7 |

---

## §2 命题 R1：全包判别生成无限维内禀空间

**命题 R1**【已证·条件性：H1、H1′】对每个 $k\in\mathcal K$：

$$
\dim\mathcal H_k=\infty,\qquad \mathcal H_k\cong\ell^2(\mathbb N),
$$

且 $\Phi_k(k)=0$，$\Phi_k$ 单射。

*证明* 取 $N$ 个互不相同且不等于 $k$ 的状态 $q_1,\ldots,q_N$，令 $\alpha_i=\alpha(q_i)$。由中心规范化与身份关系，对 $1\le i,j\le N$，

$$
\langle\Phi_k(q_i),e_{\alpha_j}\rangle=\sqrt{w_{\alpha_j}}\,\widehat R_{\alpha_j}(k,q_i)=\sqrt{w_{\alpha_j}}\,\delta_{ij},
$$

故 $N\times N$ 子矩阵 $\operatorname{diag}(\sqrt{w_{\alpha_1}},\ldots,\sqrt{w_{\alpha_N}})$ 可逆，$\{\Phi_k(q_i)\}_{i\le N}$ 线性无关。$N$ 任意，故 $\dim\mathcal H_k=\infty$。$\Phi_k(k)=0$ 由规范化；单射由上式取 $N=2$ 的比较得到。可分与完备见 §1.2 的闭包定义（可数生成、$\ell^2$ 完备）。等距同构于 $\ell^2(\mathbb N)$ 是"可分无限维希尔伯特空间唯一"的经典结论【文献】。$\square$

**【注 2.1（归属与边界）】** 空间构造与 [V0.1 命题 5.1](IHKST-V0.1-内禀希尔伯特知识时空理论.md) 同构〔实例〕，不是新结论；本文新增的是"全包判别族 + 身份关系 ⇒ 无限维"的证明路径。**维数无限不推出计算难度**：这些方向是否在计算上不可压缩是另一问题（〔对应 C11〕）。

---

## §3 命题 R2：距离夹逼

### 3.1 构造

固定 $d\ge2$、$\varepsilon>0$，记 $\delta=\varepsilon c_K/2$。

1. **状态片** $V_X$：度数为 $m(X)$ 的紧致曲面（球面去 $m$ 个开圆盘），边界圆为测地线，直径 $\le\delta$；$m=1$ 取半球，$m=2$ 取平环，$m\ge3$ 取双曲裤片及其拼接，按尺度缩放。
2. **连接件** $C_e=[0,c_K]\times S^1$：轴长 $c_K$、周长匹配的平圆柱。
3. **乘积领圈**：每条圆柱 $C_e$ 的轴段为 $[0,c_K]\times S^1_{r_e}$，两端各带一段与之光滑衔接的乘积领圈 $[0,w]\times S^1_{r_e}$（$0<w<\delta/4$）；状态片的每个边界圆也带等距的乘积领圈 $[0,w]\times S^1_{r_e}$，领圈计入状态片直径。
4. **拼接**：把圆柱两端的领圈与相邻状态片的领圈按等距对应**整片重合**（圆柱总长 $c_K+2w$，两端各重合宽度 $w$）。两侧在重合领圈上的度量逐点相同，故得到**光滑**度量，无需磨光。循环边的两端重合到同一状态片的两个边界圆。
5. **升维**：$d>2$ 时取乘积 $\mathcal M_\theta^{2}\times S^{d-2}_\rho$（$\rho$ 充分小）；距离不小于底空间，且底空间路径拉升后长度不变。
6. **映射**：$F_\theta(X)$ 取 $V_X$ 的中心点。

### 3.2 定理

**命题 R2（距离夹逼）**【已证·构造性：H2 的可逆、单位步、有界度】对任意 $d\ge2$、$\varepsilon>0$，上述构造给出完备光滑 $(\mathcal M_\theta,g_\theta)$ 与 $F_\theta$，使对一切 $X,Y$，

$$
c_KT_\theta(X,Y)\ \le\ d_g\bigl(F_\theta(X),F_\theta(Y)\bigr)\ \le\ (1+\varepsilon)c_KT_\theta(X,Y).
$$

*证明*

**（下界）** 定义重构映射 $\pi:\mathcal M_\theta\to\mathcal G_\theta$：在每个 $V_X$ 及其领圈上取常值 $X$，在每条圆柱的自由段（重合领圈之间）取沿母线弧长的投影。逐块检查：状态片（含领圈）上为常值，$1$-Lipschitz；圆柱自由段投影 $(s,\theta)\mapsto s$ 满足距离 $\ge|s_1-s_2|$，$1$-Lipschitz；重合领圈上两侧取值一致，故 $\pi$ 全局 $1$-Lipschitz。于是任何连接 $F(X)$ 与 $F(Y)$ 的路径 $\gamma$ 满足

$$
L(\gamma)\ \ge\ L(\pi\circ\gamma)\ \ge\ d_{\mathcal G}\bigl(X,Y\bigr)=c_KT_\theta(X,Y).
$$

**（上界）** 取最短路径 $X=X_0\to\cdots\to X_n=Y$（$n=T_\theta$）。沿路径：状态片（含两侧领圈）内 $\le\delta$、圆柱自由段 $c_K$、…，合计

$$
d_g\le nc_K+(n+1)\delta=nc_K+(n+1)\frac{\varepsilon c_K}{2}\le nc_K(1+\varepsilon),
$$

最后一步用 $(n+1)/2\le n$（$n\ge1$）；$n=0$ 时距离 $0$。

**（完备性）** 有界度给出：图距离 $\le R$ 的状态数 $\le1+b+\cdots+b^{R}$，有限；由下界，几何半径 $R$ 的球只与有限多个构件相交，每个构件紧致，故球相对紧，从而完备。

**（光滑性）** 两个构件在重合领圈上的度量逐点相同，过渡映射是等距，故拼接得到的度量 $C^\infty$，无需磨光；夹逼的两个系数因此在最终度量上**精确**成立（不是 $1+\eta$ 近似）。$\square$

**推论 R2.1（多项式等价）**【已证·条件性：R2】对任意多项式界 $n^p$，

$$
T_{\mathrm{AI}}(n)=O(n^p)\iff T_{\mathrm{geom}}(n)=O(n^p).
$$

*证明* 夹逼给出 $T_{\mathrm{AI}}\le T_{\mathrm{geom}}\le(1+\varepsilon)T_{\mathrm{AI}}$，常数与 $n$ 无关。$\square$

**【注 3.1（非唯一性预告）】** 状态片形状、领圈方式与升维都改变 $g_\theta$；命题只证存在。§7 给出更尖锐的反例：连标记距离与因果都相同，曲率与体积增长仍可不同。

---

## §4 命题 R3–R5：容量、熵与曲率

### 4.1 定义

计算图体积熵 $h_\theta$ 见 §1.3（H3）；几何体积熵

$$
h_g:=\limsup_{R\to\infty}\frac{\ln\operatorname{Vol}_g\bigl(B_g(F(X_0),R)\bigr)}{R}.
$$

### 4.2 命题 R3（熵桥）

**命题 R3**【已证·条件性：H2、H3、H4、H5】在 R2 的构造（或任何满足夹逼与 H4 的几何）中，

$$
h_\theta\ \le\ (1+\varepsilon)\,c_K\,h_g .
$$

*证明* 图半径 $T$ 内的状态数记为 $N_T$。由夹逼上界，像都在球 $B_R$ 内，$R=(1+\varepsilon)c_KT$；由夹逼下界，不同状态的像相距 $\ge c_K$，即 $c_K$-分离。以每个像为中心、半径 $c_K/2$ 的球两两不交，都含于 $B_{R+c_K/2}$，体积各 $\ge c_*(c_K/2)^d$（H4）。于是

$$
N_T\ \le\ \frac{\operatorname{Vol}_g(B_g(F(X_0),R+c_K/2))}{c_*(c_K/2)^d}.
$$

取对数、除以 $T$，令 $T\to\infty$，得 $h_\theta\le(1+\varepsilon)c_Kh_g$。$\square$

### 4.3 引理（Bishop–Gromov）

**引理 4.1**【文献】设 $(\mathcal M,g)$ 完备、$\operatorname{Ric}\ge-(d-1)\kappa^2g$，则

$$
\operatorname{Vol}_g(B(x,R))\le\operatorname{Vol}_{\mathbb H^d_{-\kappa^2}}(B(R)),
\qquad
h_g\le(d-1)\kappa .
$$

### 4.4 命题 R4（曲率下界）

**命题 R4**【已证·条件性：R3 + 引理 4.1】记

$$
\kappa_{\mathrm{low}}:=\inf\{\kappa\ge0:\ \operatorname{Ric}\ge-(d-1)\kappa^2g\}\quad(+\infty\ \text{若不存在有限界}),
$$

则

$$
\kappa_{\mathrm{low}}\ \ge\ \frac{h_\theta}{(1+\varepsilon)c_K(d-1)},
\qquad\text{等价地}\qquad
\inf_{|v|_g=1}\operatorname{Ric}(v,v)\ \le\ -\frac{h_\theta^2}{(1+\varepsilon)^2c_K^2(d-1)}.
$$

*证明* 若 $\operatorname{Ric}\ge-(d-1)\kappa^2g$，由引理 4.1 得 $h_g\le(d-1)\kappa$；结合 R3 得 $h_\theta\le(1+\varepsilon)c_K(d-1)\kappa$。对可行 $\kappa$ 取下确界。第二式由 $\inf\operatorname{Ric}\le-(d-1)\kappa_{\mathrm{low}}^2$ 代入。$\square$

**推论 R4.1（非负 Ricci 不可能处处成立）** 若 $h_\theta>0$，则在 R2 构造中空间截面不能处处满足 $\operatorname{Ric}\ge0$：否则 $\kappa_{\mathrm{low}}=0$ 与 R4 矛盾。$\square$

### 4.5 命题 R5（二维局部 Gauss–Bonnet）

**命题 R5**【已证·指定二维构造】在 §3 的二维版本中，设状态片 $\Omega$ 为球面去 $m$ 个开圆盘、边界为测地线，则

$$
\int_\Omega K\,dA=2\pi(2-m).
$$

*证明* $\chi(\Omega)=2-m$（每粘回一个圆盘加 $1$），Gauss–Bonnet 定理 $\int_\Omega K\,dA+\int_{\partial\Omega}k_g\,ds=2\pi\chi(\Omega)$，边界测地故第二项为 $0$。$\square$

**表 4.1（$m$ 与积分曲率）**

| $m$ | $\int_\Omega K\,dA$ |
| --- | --- |
| 1 | $+2\pi$ |
| 2 | $0$ |
| 3 | $-2\pi$ |
| 11 | $-18\pi$ |

**可实现性**：$m=1$ 半球、$m=2$ 平圆柱、$m\ge3$ 双曲裤片，均可按尺度缩放到直径 $\le\delta$（Gauss–Bonnet 与测地边界在缩放与拼接下保持）。缩放后 $|K|\sim\delta^{-2}$，故曲率在分支处越来越集中（§4.6）。

### 4.6 注：三种曲率与常数差异

1. **不要混用**：Ollivier–Ricci（离散概率）、黎曼（本文）、Gauss 积分（二维拓扑）是三个量；续篇给出的离散例子（三度树 $\kappa=-2/3$、$K_4$ 完全图 $\kappa=+2/3$）不进入本文的 R4。
2. **常数**：[负曲率稿](IHKST-知识光锥容量与负曲率必要性.md) 在"几何须分辨状态"（H-ε）的假设下得到无 $(1+\varepsilon)$ 的常数；本文用构造自动满足分辨，代价是夹逼损失 $(1+\varepsilon)$。两者同形〔对应 C17〕，按一处计数。
3. **不继承**：R2 的曲率集中在状态片边界，局部无统一下界；因此 R4 的结论是"最优下界不能好于某值"，不能读成"处处负曲率"。

---

## §5 命题 R6：事件因果的全局精确实现

### 5.1 事件图与离散判据

**命题 5.1（离散因果判据）**【已证·初等：H2 事件图】设 $t_2\ge t_1$，则

$$
E_1=(X,t_1)\preceq E_2=(Y,t_2)
\iff
d_{\mathcal E}(E_1,E_2)=t_2-t_1 .
$$

*证明* （$\Rightarrow$）合法前向历史每步 $+1$，共 $\Delta t=t_2-t_1$ 步，故 $d_{\mathcal E}\le\Delta t$；每条事件边改变时间 $\pm1$，任何路径步数 $\ge\Delta t$，故 $=\Delta t$。（$\Leftarrow$）长度恰 $\Delta t$ 的路径每步必须 $+1$，即合法前向历史。$\square$

**注 5.1b（两种判据的区别）** 离散判据是**步数等式** $d_{\mathcal E}=\Delta t$；连续时空的因果判据是**距离不等式** $d_g\le c_K\Delta t$（允许等号）。两者不可互换。

### 5.2 分层加厚构造

取

$$
\varepsilon_t=2^{-t-4},\qquad \varepsilon_0=\frac1{16},\qquad \sum_{t\ge0}\varepsilon_t=\frac18;
$$
每条从第 $t$ 层到第 $t+1$ 层的圆柱轴长
$$
\ell_t=c_K(1-\varepsilon_t),\qquad
$$
每个事件区域 $V_{(X,t)}$ 的直径 $\le c_K\varepsilon_t/4$。

**【构造】** 把事件图无向化后按 §3 的**乘积领圈**方式加厚，逐层指定：事件区域 $V_{(X,t)}$ 的每个边界圆带乘积领圈 $[0,w_t]\times S^1_{r}$，领圈计入直径预算 $c_K\varepsilon_t/4$；每条 $t\to t+1$ 的边用轴段 $[0,\ell_t]\times S^1_{r_e}$ 加两端领圈，端部与相邻事件区域的领圈整片重合；相邻端口的周长逐个匹配（同一事件区域的不同边界圆可取不同半径，但每个圆与其圆柱端部一致）。两侧在重合领圈上的度量逐点相同，故拼接直接得到**光滑**度量（无需磨光）。

注意 $\varepsilon_t$ 递减，故 $\ell_t=c_K(1-\varepsilon_t)$ **递增**趋于 $c_K$，而事件区域直径随 $t$ 递减——这是与 R2 的关键区别（R2 的小片尺寸统一）。

**引理 5.2（合法路径上界）** 若 $E_1\preceq E_2$，$\Delta t=t_2-t_1$，则

$$
d_g\bigl(F(E_1),F(E_2)\bigr)\ \le\ c_K\Delta t .
$$

*证明* 沿合法路径：$\Delta t$ 根圆柱加 $\Delta t+1$ 个事件区域，总长

$$
L\le\sum_{i=t_1}^{t_2-1}c_K(1-\varepsilon_i)+\sum_{t=t_1}^{t_2}\frac{c_K\varepsilon_t}{4}
=c_K\Delta t-\frac{3c_K}{4}\sum_{i=t_1}^{t_2-1}\varepsilon_i+\frac{c_K}{4}\varepsilon_{t_2}.
$$

因 $\sum_{i=t_1}^{t_2-1}\varepsilon_i\ge\varepsilon_{t_2-1}=2\varepsilon_{t_2}$，右端 $\le c_K\Delta t$（$\Delta t=0$ 时取同一事件，距离 $0$）。$\square$

**引理 5.3（非法路径下界）** 若 $E_1\not\preceq E_2$ 且 $t_2\ge t_1$，则

$$
d_g\bigl(F(E_1),F(E_2)\bigr)\ \ge\ c_K\Bigl(\Delta t+\frac74\Bigr).
$$

*证明* 任取连续路径，按 §3 的投影 $\pi$ 得事件图无向走法，记正向、反向跨层次数为 $n_f,n_b$，则 $n_f-n_b=\Delta t$，总边数 $n_f+n_b=\Delta t+2n_b$。非因果故 $n_b\ge1$。路径长度不小于圆柱部分之和（事件区域长度非负）：

$$
L\ \ge\ c_K\sum_{\text{ crossings}}\bigl(1-\varepsilon_{t(\text{crossing})}\bigr)
=c_K\Bigl[(n_f+n_b)-\sum_{\text{crossings}}\varepsilon_t\Bigr].
$$

记层 $t$ 的正、反向跨越数为 $F_t,B_t$，$\mathrm{net}_t=F_t-B_t$。在时间坐标序列中，同一层的同向跨越之间必有一次反向跨越，故 $|\mathrm{net}_t|\le1$；于是

$$
\sum_{\text{crossings}}\varepsilon_t
=\sum_t\bigl(|\mathrm{net}_t|+2\min(F_t,B_t)\bigr)\varepsilon_t
\le\frac18+2\cdot\frac1{16}\sum_t\min(F_t,B_t)
\le\frac18+\frac{n_b}{8},
$$

其中用了 $|\mathrm{net}_t|\le1$、$\sum_t\varepsilon_t=1/8$、$\varepsilon_t\le1/16$、$\min(F_t,B_t)\le B_t$、$\sum_tB_t=n_b$。代入：

$$
L\ \ge\ c_K\Bigl[\Delta t+2n_b-\frac18-\frac{n_b}{8}\Bigr]
=c_K\Bigl[\Delta t+\frac{15}{8}n_b-\frac18\Bigr]
\ge c_K\Bigl(\Delta t+\frac74\Bigr).\qquad\square
$$

【注】常数核算的细节（$\mathrm{net}_t\in\{-1,0,1\}$ 的理由、求和顺序）见附录 A。

### 5.3 定理 R6

**命题 R6（全局因果精确实现）**【已证·构造性：H2 事件图】设 $\mathfrak M=\mathbb R_\tau\times\mathcal M$，$G=-c_K^2d\tau^2+g$，$\iota(E)=(F(E),t)$。则对任意事件 $E_1,E_2$ 与 $t_2\ge t_1$，

$$
\boxed{\ E_1\preceq E_2\iff \iota(E_2)\in J_{\mathrm{fut}}\bigl(\iota(E_1)\bigr)\ }.
$$

*证明* 静态直积中，$(F_1,t_1)$ 可到达 $(F_2,t_2)$ 当且仅当 $d_g(F_1,F_2)\le c_K(t_2-t_1)$。由引理 5.2，因果对满足该不等式；由引理 5.3，非因果对满足 $d_g\ge c_K(\Delta t+7/4)>c_K\Delta t$，不满足。$\square$

### 5.4 注

1. **不可逆计算可用**：事件图不要求反向合法；反向边只用于距离计算，因果方向由时间标签 + 距离判据恢复。
2. **代价**：层长 $\ell_t$ 随 $t$ 递增趋于 $c_K$，事件区域直径随 $t$ 递减，故空间体积沿时间层坍缩、曲率无统一界。**本构造不继承 R3/R4 的熵—曲率界**（续篇已指出）。
3. **与加厚稿的关系**：加厚稿注 8.5 说明"固定 $\varepsilon$ 的黎曼距离只能保有限窗口"；R6 用非一致的层长把非法路径的成本推高到 $>c_K\Delta t$，从而得到**全局**精确，代价见上一条。
4. **高维**：$d>2$ 时取乘积 $\mathcal M^2\times S^{d-2}$，距离不小于底空间、合法路径可沿固定截面走，故 R6 仍成立。

---

## §6 命题 R7：方向测度与条件性俘获

### 6.1 引理（Jacobi–Riccati，文献）

**引理 6.1**【文献】在静态直积时空中，自由零测地线的空间投影是速度 $c_K$ 的测地线。以 $s=c_K\tau$ 参数化，横向 Jacobi 矩阵 $A$ 满足

$$
A''(s)+\mathcal R_u(s)A(s)=0,\qquad A(0)=0,\quad A'(0)=I,
\qquad \mathcal R_u(\xi)=R(\xi,u)u .
$$

无共轭点区间内 $B=A'A^{-1}$，无旋测地线束的膨胀率 $\Theta=\operatorname{tr}B$ 满足

$$
\Theta'=-\frac{\Theta^2}{d-1}-\|\sigma\|^2-\operatorname{Ric}(u,u).
$$

*（本文只用它说明"曲率 → 传播变形"的机制，不进入 R7 的证明。）*

### 6.2 引理（常曲率方向测度）

**引理 6.2**【已证·初等】在常曲率 $-\kappa^2$ 的 $d$ 维空间 $\mathbb H^d_{-\kappa^2}$ 中，从起点到距离 $L$、半径 $r$ 的球，命中该球的初始方向半角 $\alpha$ 满足

$$
\sin\alpha=\frac{\sinh(\kappa r)}{\sinh(\kappa L)},
\qquad
m_{\mathrm{dir}}=\frac{|C_\alpha|}{|S^{d-1}|}
\ \asymp\ C_{\kappa,r,d}\,e^{-(d-1)\kappa L}\quad(L\to\infty),
$$

其中 $C_\alpha$ 是球面 $S^{d-1}$ 上的角半径为 $\alpha$ 的球冠。

*证明* 取包含起点、球心与命中点的 2-平面；在该平面内作切线直角三角形，得 $\sin\alpha=\sinh(\kappa r)/\sinh(\kappa L)$。球冠面积对小 $\alpha$ 满足 $|C_\alpha|/|S^{d-1}|\asymp\alpha^{d-1}$；而 $\sin\alpha\asymp e^{-\kappa L}$，故 $m_{\mathrm{dir}}\asymp e^{-(d-1)\kappa L}$。$\square$

### 6.3 引理（一般负曲率）

**引理 6.3**【已证·比较定理】设 $(\mathcal M,g)$ 完备单连通、截面曲率 $\le-\kappa^2$。若从起点出发的测地线与到球心 $c$（$d(o,c)=L$）的射线夹角为 $\alpha$，且该测地线到 $c$ 的距离 $\le r$，则

$$
\sin\frac{\alpha}{2}\ \le\ \frac{\sinh(\kappa r)}{\sinh(\kappa L)} .
$$

*证明纲要* 把命中点沿射线移到距起点 $L$ 的位置，它与 $c$ 的距离至多 $2r$；对三角形 $(o,\text{命中点},c)$ 用负曲率比较定理（Alexandrov），再在模型空间用双曲余弦定理估计角 $\alpha$ 的上界。$\square$

（本文对常曲率情形给出完整证明；一般情形只作条件性引用。）

### 6.4 命题 R7（条件性俘获）

**命题 R7（命中型渐近俘获）**【已证·条件性：H6、H7′、引理 6.2/6.3】设目标球半径 $r$ 固定，$L_n>r$，且每次发射点到目标球心的距离 $\ge L_n$。在 H6 与 H7′ 下，至时间 $T$ 的尝试次数 $\le T$，每次命中概率 $\le D\,m_{\mathrm{dir}}$，故

$$
\boxed{\ W(T)\ \le\ D\,C_{\kappa,r,d}\,T\,e^{-(d-1)\kappa L_n}\ }.
$$

若 $L_n/\ln n\to\infty$，则对任意固定多项式界 $T=n^p$，$W(n^p)\to0$。

即：对每个固定 $c>0$，$\Pr(\text{命中}\le n^c)\to0$——这是"渐近概率俘获"的一个**命中版本**。

*证明* 每次尝试抽一个方向；命中事件包含在"方向落在角半径 $\alpha$ 的球冠 $C_\alpha$"中，其中 $\sin\alpha\le2\sinh(\kappa r)/\sinh(\kappa L_n)$（常曲率时用引理 6.2 的等式；全局 $\sec\le-\kappa^2$ 用引理 6.3 的 $\sin(\alpha/2)\le\sinh(\kappa r)/\sinh(\kappa L_n)$ 与 $\sin\alpha\le2\sin(\alpha/2)$）。于是每次命中概率 $\le D\,|C_\alpha|/|S^{d-1}|\le DC_{\kappa,r,d}e^{-(d-1)\kappa L_n}$。$T$ 个时间单位内至多 $T$ 次尝试（每次至少 $1$ 单位）；**联合界不需要独立性**，故 $W(T)\le T\cdot DCe^{-(d-1)\kappa L_n}$。$\square$

**【注 6.4（假设不能弱化）】** R7 依赖三个行为前提：自由传播（不主动转向）、方向密度一致有界、每次尝试至少一单位时间。几何前提是**全局** $\sec\le-\kappa^2$（或整空间为常曲率），不能弱化为"目标球附近负曲率"——下面的反例给出反证。若 AI 能依据目标位置主动选择方向，$D$ 可任意大，结论同样失效。

**反例 6.4b（局部负曲率不足）** 取 $\mathcal M=\mathbb R\times S^1$，$g=dx^2+f(x)^2d\varphi^2$，$f(x)=a(2-\cos x)$，取 $0<a<r/\pi$、$r=1/4$。起点 $o=(0,0)$，目标中心 $c_n=(2\pi n,0)$，目标球 $B(c_n,r)$，$L_n=d(o,c_n)=2\pi n$（沿 $x$ 轴最短）。

1. **局部条件成立**：$K=-f''/f=-\cos x/(2-\cos x)$。目标球内 $|x-2\pi n|\le1/4$，故 $K\le-\cos(1/4)/(2-\cos(1/4))<-1/2$，与 $n$ 无关。
2. **到达截面即命中**：$x=2\pi n$ 处整圆周长 $2\pi f(2\pi n)=2\pi a<2r$，故该圆周全部落在 $B(c_n,r)$ 内。
3. **固定比例方向线性时间到达**：令 $\alpha$ 为初始方向与 $+x$ 轴的夹角。测地线守恒量 $J=f^2\dot\varphi=a\sin\alpha$（$f(0)=a$）；因 $f\ge a$，

$$
\dot x^2=1-\frac{J^2}{f^2}\ge1-\sin^2\alpha=\cos^2\alpha\ge\frac14
\qquad(|\alpha|\le\pi/3),
$$

且初始 $\dot x>0$，故 $\dot x\ge1/2$ 恒成立。这些方向在时间 $\le2L_n/c_K$ 内到达 $x=2\pi n$，即命中目标球。

取一次尝试、在 $S^1$ 上均匀抽方向（$D=1$），则 H6 成立且

$$
W(2L_n/c_K)\ \ge\ \frac13,
$$

与 R7 的 $O(Te^{-\kappa L_n})$ 矛盾；又 $L_n/\ln n\to\infty$，故对 $T=n^2$（$n$ 充分大）仍有 $W\ge1/3$。**因此：目标球附近的负曲率推不出方向测度收缩；必须全局假设。**

### 6.5 命题（边界通量界）

**命题 6.5**【已证·条件性】设 $\Omega$ 为完备黎曼流形中的光滑紧致区域，初始位置与方向服从 $\Omega$ 上的归一化 Liouville 测度，按速度 $c_K$ 的测地线流传播。则首次离开时间满足

$$
\Pr(\tau_{\mathrm{exit}}\le T)\ \le\ \min\Bigl\{1,\ \frac{\omega_{d-1}}{|S^{d-1}|}\,c_KT\,\frac{\operatorname{Area}(\partial\Omega)}{\operatorname{Vol}(\Omega)}\Bigr\},
$$

其中 $\omega_{d-1}$ 为 $\mathbb R^{d-1}$ 单位球体积。

*证明* 出流集合在 $\partial\Omega$ 上的单位法向切丛中测度至多 $c_KT\cdot\operatorname{Area}(\partial\Omega)\cdot\omega_{d-1}$（单侧通量平均），归一化因子为 $|S^{d-1}|\operatorname{Vol}(\Omega)$；Liouville 测度在流下不变。$\square$

**推论 6.6** 若 $\operatorname{Area}(\partial\Omega_n)/\operatorname{Vol}(\Omega_n)$ 超多项式衰减，则指定 Liouville 初始分布下 $\Pr(\tau_{\mathrm{exit}}\le n^c)\to0$。**但** AI 的真实初始分布与输运律未必是 Liouville 测度，狭窄边界也不阻止主动导航（注 6.4）。

### 6.6 构造例

1. **双曲尖端**：$g=dr^2+e^{-2ar}d\varphi^2$，$K=-a^2$，截面周长 $2\pi e^{-ar}$。自由测地线的守恒量 $J=e^{-2ar}\dot\varphi$ 给出 $\dot r^2=c_K^2-J^2e^{2ar}$，$r_{\max}=-a^{-1}\ln|\sin\alpha|$。到达 $r=n$ 当且仅当 $|\sin\alpha|\le e^{-an}$；均匀半圆方向下比例为 $(2/\pi)\arcsin(e^{-an})\sim(2/\pi)e^{-an}$。方向测度指数收缩，但轴向射线仍线性到达：这是**到达瓶颈**，不是无条件永久俘获。
2. **偏置链**：$0,\ldots,n$ 上的随机游走，反射于 $0$，$p=1/4$ 向右、$q=3/4$ 向左。从 $1$ 出发、在回到 $0$ 前到达 $n$ 的概率为 $2/(3^n-1)$，故 $\Pr(\tau_n\le T)\le 2T/(3^n-1)$。它证明某类传播律可俘获，但改变规则可线性到达，不是普遍下界。

### 6.7 与"俘获"定义的关系

续篇把渐近俘获定义为：对每个固定 $c>0$，$\Pr(\tau_{\mathrm{exit}}\le n^c)\to0$（概率版），或合法最短逃逸时间超多项式（几何版）。R7 给出的是"命中目标球"的概率版实例；通量界（6.5）给出"离开区域"的概率版实例。两者都不评价知识是否有用、正确或有益——这是 A0.5 价值中立的要求。

---

## §7 命题 R8：非唯一性

**命题 R8**【已证·反例】存在两个完备黎曼度量 $g_0,g_1$ 与同一标记映射 $F$，使：

- 标记点之间的最短距离相同（$F(k_n)=(n,0)$，距离 $|m-n|$）；
- 标记事件之间的因果可达关系相同；
- 曲率与体积增长不同（$K\equiv0$ 与 $K\equiv-a^2$）；
- **但完整连续时空的距离与因果结构不同**：两个度量的曲率不同（例如 $x=\pi$ 处一个平坦、一个具有正曲率），连续时空中的因果集合不同。

*构造* 取 $\mathcal M=\mathbb R\times S^1$，$g_f=dx^2+f(x)^2d\varphi^2$，标记 $F(k_n)=(n,0)$。任何连接 $(i,0)$ 与 $(j,0)$ 的路径满足 $L\ge|i-j|$（$x$ 坐标的总变差下界），沿轴取等号。取 $f\equiv1$ 得 $K\equiv0$；取 $f=\cosh(ax)$ 得 $K=-f''/f=-a^2$。体积增长：前者 $\sim R$，后者 $\sim e^{aR}$。$\square$

**引理 7.1（局部曲率积分恒等式）** 对 $g=du^2+f(u)^2d\varphi^2$，$K=-f''/f$，故

$$
\int K\,dA=\int_0^\ell\int_0^{2\pi}\Bigl(-\frac{f''}{f}\Bigr)f\,d\varphi\,du=-2\pi\bigl[f'(\ell)-f'(0)\bigr].
$$

若两端平直连接（$f'(0)=f'(\ell)=0$），则 $\int K\,dA=0$；非恒定的 $f$ 必使 $K$ 在正负之间变化。$\square$

**注 7.2** 这不是"曲率无关紧要"，而是：**距离与因果不足以确定度量**；要谈曲率必须同时指定度量类（例如常负曲率）或规范条件。这是 R3/R4 与 R7 不能共用"任意度量"的原因。

---

## §8 路线定理

**定理 R（路线定理，条件性合取）** 在 H1–H7′ 下：

| 编号 | 结论 | 假设 | 判决 |
| --- | --- | --- | --- |
| (i) | 内禀空间无限维、$\cong\ell^2$ | H1, H1′ | R1 |
| (ii) | 距离夹逼与多项式等价 | H2, H5 | R2, R2.1 |
| (iii) | 熵桥与曲率下界；非负 Ricci 不可能 | H2, H3, H4, H5 | R3, R4, R4.1 |
| (iv) | 二维局部积分曲率 $2\pi(2-m)$ | R2 的二维版本 | R5 |
| (v) | 全局事件因果精确 | H2（事件图） | R6 |
| (vi) | 条件性命中俘获 | H6, H7′ | R7 |
| (vii) | 非唯一性 | — | R8 |

*证明* 逐条由 §2–§7 的命题给出；没有一步需要未列出的假设。$\square$

**缺口（必须与定理同时引用）**

- **G1（同一度量）**：(ii)(iii) 使用 R2 的"均匀小片"度量；(v) 使用层长收缩的"事件图"度量；(vi) 使用常负曲率的自由传播模型。三者不是同一个度量。把"由 AI 逻辑直接生成、同时保成本、保因果、保曲率与俘获"的单一构造出来，是 §10 待证 1。**本文不主张"一个几何同时满足全部"**。
- **G2（AI 原生度量）**：R2 的构造是"给定图与映射"的外在几何，不保证它就是 AI 真实表示所诱导的度量（续篇的优先研究 1）。
- **G3（普遍俘获）**：R7 是条件性命中版本，依赖**全局**负曲率；目标局部负曲率不够（§6.4b 反例）。"曲率必然产生普遍渐近俘获"仍是研究目标。
- **G4（复杂性与问题对应）**：把俘获区域接到指定问题（例如 SAT 解集）并对所有合法 AI 建立量词，是另一座桥；本文不承担，也不产生 $P\ne NP$ 的任何结论。

---

## §9 与库内文稿的关系

| 文稿 | 关系 |
| --- | --- |
| [A0 稿](IHKST-A0-知识全包性与内禀空间无限维性.md) | 公理 A0.1–A0.5 与定理 A0-1；本文 R1 是其单篇复述（空间构造与 V0.1 命题 5.1 同构，〔实例〕） |
| [负曲率稿](IHKST-知识光锥容量与负曲率必要性.md) | 容量 ⇒ 非负 Ricci 不可能；本文 R3/R4 的连续化版本（〔对应 C17〕，按一处计数） |
| [加厚稿](IHKST-计算图加厚与连续知识时空.md) | 距离夹逼、熵桥、有限窗口因果；本文 R2/R3/R6 重述并补证，R6 升级为全局精确 |
| [V0.9 续篇](IHKST-V0.9-续篇-曲率与渐近俘获.md) | 本文的素材来源；R5–R8 的对应内容已在此稿，本文重新陈述并加证明/边界 |
| [V0.1 命题 5.1](IHKST-V0.1-内禀希尔伯特知识时空理论.md) | 空间构造的归属（〔实例〕，按一处计数） |
| [六阶段台账](IHKST-研究进度与阶段路线图.md) | 本文对应阶段二（R1）、阶段三（R2）、阶段五容量侧（R3/R4）、阶段六的条件性部分（R7） |

---

## §10 边界与待证

1. **单一度量**：构造一个同时满足 R2、R6、R7 的度量（或证明不可能），是目前最大缺口。
2. **AI 原生度量**：由 AI 自身逻辑与转移分布诱导的度量/曲率，而非任取加厚。
3. **普遍俘获**：去掉自由传播、方向密度与全局负曲率假设后的俘获定理（主动导航、自适应方向、变曲率空间）。
4. **概率保真**：把转移概率推送到几何路径空间（F5），并证明不改变统计性质。
5. **体积—概率关系**：几何体积、可达状态数、单次轨迹、历史概率测度四者的定量关系（续篇 §6 已区分，但未证等式）。
6. **离散曲率 → 黎曼曲率**：Ollivier–Ricci 的连续极限需要尺度/采样条件（本文不证）。
7. **高维局部曲率**：Chern–Gauss–Bonnet 形式，而非 $\int K$。
8. **无界度与增长维数**：把 $b$ 与 $d$ 放进参数（`01-猜想修正 III` 的维度增长路线）。
9. **与问题集合的对应**：把俘获区接到具体问题族并处理量词。
10. **复杂性分离**：无。

---

## §11 文献与工具

| 部件 | 出处 |
| --- | --- |
| 可分无限维希尔伯特空间同构 | 经典泛函分析 |
| Bishop–Gromov 体积比较 | 标准比较定理 |
| Gauss–Bonnet / Chern–Gauss–Bonnet | 微分几何标准结果（如 do Carmo） |
| 双曲几何、测地边界、裤片 | 双曲几何经典（如 Ratcliffe） |
| 负曲率三角形比较（Alexandrov） | 比较几何标准结果 |
| Jacobi/Riccati/Raychaudhuri | 经典广义相对论与黎曼几何（如 O'Neill） |
| 图的黎曼加厚 / 正则邻域 | 度量几何与图几何化的标准构造 |
| Ollivier–Ricci 曲率 | Ollivier, J. Funct. Anal. 256 (2009) |
| 偏置随机游走吸收概率 | 经典随机过程（赌徒破产） |

**【注 11.1】** 本表只列"部件在文献里叫什么"，不是完整引用，也未核对版本。

---

## 附录 A 事件层常数核算

**A.1 构造回顾** $\varepsilon_t=2^{-t-4}$，$\varepsilon_0=1/16$，$\sum_t\varepsilon_t=1/8$；$\ell_t=c_K(1-\varepsilon_t)$；事件区域直径 $\le c_K\varepsilon_t/4$。

**A.2 合法路径（引理 5.2）** 长度 $\le\sum_{i=t_1}^{t_2-1}c_K(1-\varepsilon_i)+\sum_{t=t_1}^{t_2}c_K\varepsilon_t/4$。当 $\Delta t\ge1$ 时，$\sum_{i=t_1}^{t_2-1}\varepsilon_i\ge\varepsilon_{t_2-1}=2\varepsilon_{t_2}$，故右端 $\le c_K\Delta t-\frac{3c_K}{4}\cdot2\varepsilon_{t_2}+\frac{c_K}{4}\varepsilon_{t_2}=c_K\Delta t-\frac{5c_K}{4}\varepsilon_{t_2}<c_K\Delta t$。$\Delta t=0$ 时在同一事件区域内，距离 $0$。

**A.3 非法路径（引理 5.3）** 记 $F_t,B_t$ 为层 $t$ 的正/反向跨越数。

1. **$|\mathrm{net}_t|\le1$**：时间坐标序列在层 $t$ 与 $t+1$ 之间往返；若两次同向跨越之间没有反向跨越，时间坐标无法回到层 $t$／层 $t+1$。形式化：把每次跨越按时间顺序排列，层的值在每次跨越后改变 $\pm1$；连续两次 $+1$ 跨越之间必有一次 $-1$ 跨越，否则层值不会回落。故 $F_t\le B_t+1$、$B_t\le F_t+1$。
2. **求和**：
   $$
   \sum_{\text{crossings}}\varepsilon_t
   =\sum_t(F_t+B_t)\varepsilon_t
   =\sum_t|\mathrm{net}_t|\varepsilon_t+2\sum_t\min(F_t,B_t)\varepsilon_t
   \le\sum_t\varepsilon_t+\frac{2}{16}\sum_t B_t
   =\frac18+\frac{n_b}{8},
   $$
   其中 $\sum_t\min(F_t,B_t)\le\sum_tB_t=n_b$、$\varepsilon_t\le1/16$。
3. **代入**：
   $$
   L\ge c_K\Bigl[(n_f+n_b)-\frac18-\frac{n_b}{8}\Bigr]
   =c_K\Bigl[\Delta t+\frac{15}{8}n_b-\frac18\Bigr].
   $$
   $n_b\ge1$ 时 $L\ge c_K(\Delta t+14/8)=c_K(\Delta t+7/4)$。$\square$

**A.4 不完备性检查** 层长 $\ge15c_K/16>0$，局部有限性给出有限半径只涉及有限构件，故构造完备。

---

## 附录 B 常曲率方向测度的体积估计

设 $S^{d-1}$ 的角半径 $\alpha$ 球冠为 $C_\alpha$。对 $d\ge2$，

$$
I_d(\alpha)=\frac{|C_\alpha|}{|S^{d-1}|}
=\frac{\int_0^\alpha\sin^{d-2}\theta\,d\theta}{\int_0^\pi\sin^{d-2}\theta\,d\theta}
\ \sim\ \frac{\alpha^{d-1}}{(d-1)\int_0^\pi\sin^{d-2}\theta\,d\theta}
\quad(\alpha\to0).
$$

由引理 6.2，$\sin\alpha=\sinh(\kappa r)/\sinh(\kappa L)\sim2\sinh(\kappa r)\,e^{-\kappa L}$（$r$ 固定、$L\to\infty$），故

$$
I_d(\alpha)\ \sim\ \frac{\bigl(2\sinh(\kappa r)\bigr)^{d-1}}{(d-1)\int_0^\pi\sin^{d-2}\theta\,d\theta}\ e^{-(d-1)\kappa L}.
$$

特别地 $d=2$：$I_2(\alpha)=\alpha/\pi$，与均匀半圆方向的比例一致。$\square$
