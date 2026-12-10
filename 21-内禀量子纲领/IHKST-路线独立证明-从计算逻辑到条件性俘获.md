# IHKST 路线独立证明：从全包内禀空间到条件性渐近俘获

## 单篇证明稿（自足；条件性定理链）

**文件性质**：独立证明稿（路线级）。文内给出定义、构造及各命题的推导，所用经典比较定理在相应步骤注明。

**日期**：2026 年 12 月 11 日

**状态**：R1–R8 的结论分别在其明示假设下成立。命题 8.1 排除了对一般成本图统一实现 R2 与 H7′ 的方案。复杂性分离及与指定问题的对应见 §8、§10。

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

1. §8 将 R1–R8 按七项结论列出，各项分别使用表中注明的假设。
2. 图距按步计，每条成本图边长为 $c_K$。离散事件图的因果判据为 $d_{\mathcal E}=\Delta t$，连续时空的判据为 $d_g\le c_K\Delta t$。
3. 补出事件层构造的常数证明（附录 A）：合法路径 $\le c_K\Delta t$、非法路径 $\ge c_K(\Delta t+7/4)$，因此全局因果精确。
4. 把续篇的粗估计 $h_\theta\le2(d-1)\kappa c_K$ 改写为构造性熵桥 $h_\theta\le(1+\varepsilon)c_Kh_g$；并说明它与负曲率稿的常数差异（§4.6）。
5. R7 使用全程自由测地传播、发射方向条件密度的一致上界和总发射数预算。H7′ 给出推出球冠估计的一组充分几何条件。
6. 删除"有效知识/正确方向"一类价值语汇，统一用完整可达域、方向测度、首次离开时间（与续篇的修订一致）。

**复核记录（2026-12-11，外部复核）**：首版有两处实质错误与若干细节问题，均已更正并补反例：

1. **R7 的几何条件**：首版只约束目标球附近的曲率。§6.4b 构造了局部满足该条件而 $W(n^2)\ge1/3$ 的圆柱。修订后的 H7′ 对整个传播空间使用比较定理，H6 规定总发射数和每次发射的条件分布。
2. **R2/R6 的光滑化**：首版用"$1+\eta$ 磨光吸收"，只能保证新距离 $\ge$ 旧距离$/(1+\eta)$，不足以恢复系数 $1$ 的下界。现改为**乘积领圈整片重合**的拼接：两侧在重合区度量逐点相同，最终度量 $C^\infty$ 且长度精确。
3. **H4 的口径**：首版写"曲率有上界"可保证体积下界，错误；双曲尖端（曲率恒为 $-a^2$）深处球体积坍缩是反例。现改为"一致有界几何（单射半径与曲率尺度）"。
4. **R3 的分离球**：半径取 $\rho=\min(c_K/2,\delta_0)$，使分离性和 H4 的体积下界 $c_*\rho^d$ 同时成立。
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
   对**全部**事件对成立。可在每个标记事件处同时取得非零空间曲率。单条输出历史另有一个精确保留步数距离、可按给定输出编码指定曲率的实现（推论 R6.1 与 §5.5）。
6. **R7**：在 H7′ 的完备单连通空间中，$\sec\le-\kappa^2<0$。若每次从距固定半径目标球的球心至少 $L_n$ 处全程沿测地线传播，发射方向条件密度一致有界，预算 $T$ 内总发射数 $N(T)\le\lfloor T\rfloor$，则 $W(T)\le CTe^{-(d-1)\kappa L_n}$。若 $L_n/\ln n\to\infty$，任意固定多项式预算下 $W\to0$（§6）。
7. **R8**：同一组标记点之间的最短距离、同一组标记事件之间的因果可达关系可以对应不同曲率与不同体积增长（非唯一性反例，§7）。

**不主张**：

- 各项结论分别量化其度量。命题 8.1 给出满足 H2、H3 的成本图，对该图，R2 在 $0<\varepsilon<1$ 时与 H7′ 的全局曲率条件不相容。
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

**【假设 H4（维数与正则性）】** 空间维数 $d\ge2$ 固定，单射半径有一致正下界，截面曲率绝对值有一致上界。因而存在 $\delta_0,c_*>0$，使每个中心、每个 $0<\delta\le\delta_0$ 都满足 $\operatorname{Vol}B(x,\delta)\ge c_*\delta^d$。单有曲率上界不能保证这一点。例如在双曲尖端 $dr^2+e^{-2ar}d\varphi^2$ 中，固定半径球包含在宽 $2\delta$ 的坐标带内，该带体积随中心 $r_0\to\infty$ 趋于零。R2 固定尺度后仅用有限种紧致光滑模板与相同的圆柱，接缝有统一宽度的乘积邻域，故有上述一致局部几何界。

### 1.5 俘获部分的假设

**【假设 H6（传播律与预算）】** 每次发射从位置 $o$ 和单位方向 $u\in S_o\mathcal M$ 出发，以速度 $c_K$ 沿同一条测地线传播，直至首次命中或本次尝试结束。发射点及是否发射可依赖已有历史。给定本次发射前的历史、发射决定和位置 $o$，方向的条件分布关于 $S_o\mathcal M$ 上的归一化面积测度具有密度，且几乎处处不超过同一常数 $D$。预算 $T$ 内各发射点合计的总发射数满足 $N(T)\le\lfloor T\rfloor$（几乎必然）。例如每次发射在启动时从总预算扣除至少一个单位即可保证此界。

**【假设 H7′（全局负曲率）】** $(\mathcal M,g)$ 完备单连通，且截面曲率**处处** $\le-\kappa^2$（$\kappa>0$）；目标球 $B(c_n,r)$ 的半径 $r$ 固定，$L_n>r$，且每次发射点到 $c_n$ 的距离 $\ge L_n$（发射点可不同，距离下界相同）。**局部负曲率不够**：§6.4b 给出反例。

**路线假设总表**

| 编号 | 内容 | 用于 |
| --- | --- | --- |
| H1, H1′ | 可数宇宙、全包公理、可数判别族与权重 | R1 |
| H2 | 可逆、单位步、有界度（成本）；事件图（因果） | R2、R6 |
| H3 | $h_\theta>0$ | R3、R4 |
| H4 | 固定维数、局部体积正则性 | R3 |
| H5 | 距离夹逼的几何（R2 构造） | R2–R4 |
| H6 | 全程测地传播，条件方向密度 $\le D$，总发射数 $N(T)\le\lfloor T\rfloor$ | R7 |
| H7′ | 完备单连通，全局 $\sec\le-\kappa^2<0$，各发射点到球心距离 $\ge L_n>r$ | R7 |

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

1. **状态片**。每种度数 $m\le b$ 取一个球面去 $m$ 个开圆盘的模板（$m=0$ 取球面，自环计两个端口）。在互不相交的边界领圈上取坐标 $(s,\varphi)$，令 $\varphi$ 的周期为 $2\pi$。从任意光滑度量 $h$ 出发，在领圈内用光滑截断函数 $\chi$ 取 $(1-\chi)h+\chi(ds^2+d\varphi^2)$，其中 $\chi$ 在靠边的一带等于 $1$，靠内端等于 $0$。两正定度量的凸组合光滑正定，边界附近恰为乘积，边界圆为测地线。对所有模板用同一因子缩放长度，使含领圈的最大内在直径 $\le\delta$。因模板有限，所有端口有相同半径，并可选取共同的正领圈宽度。
2. **连接件** $C_e=[0,c_K]\times S^1$：轴长 $c_K$、周长匹配的平圆柱。
3. **乘积领圈**：每条圆柱 $C_e$ 的轴段为 $[0,c_K]\times S^1_{r_e}$，两端各带一段与之光滑衔接的乘积领圈 $[0,w]\times S^1_{r_e}$（$0<w<\delta/4$）；状态片的每个边界圆也带等距的乘积领圈 $[0,w]\times S^1_{r_e}$，领圈计入状态片直径。
4. **拼接**：把圆柱两端的领圈与相邻状态片的领圈按等距对应**整片重合**（圆柱总长 $c_K+2w$，两端各重合宽度 $w$）。两侧在重合领圈上的度量逐点相同，故得到**光滑**度量，无需磨光。循环边的两端重合到同一状态片的两个边界圆。
5. **升维**：$d>2$ 时取乘积 $\mathcal M_\theta^{2}\times S^{d-2}_\rho$（$\rho$ 充分小）；距离不小于底空间，且底空间路径拉升后长度不变。
6. **映射**。在每个状态片内选定一点 $F_\theta(X)$。升维时其球面坐标固定。图不连通时逐分支构造，跨分支距离按 $+\infty$ 计。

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

**（完备性）** 由 $1$-Lipschitz 投影，有限半径的几何球仅能遇到投影与相应图球相交的构件。图的度数有界、边长固定为 $c_K>0$，故这样的顶点与边只有有限多个。每个构件紧致，因而每个闭球紧致，逐分支完备。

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

*证明* 图半径 $T$ 内的状态数记为 $N_T$。由夹逼上界，这些状态的像到 $F(X_0)$ 的距离至多为 $R=(1+\varepsilon)c_KT$。由夹逼下界，任意两个不同的像相距至少 $c_K$。取 $\rho=\min(c_K/2,\delta_0)>0$。以各像为中心的半径 $\rho$ 开球两两不交，都包含于 $B_g(F(X_0),R+\rho)$，且每个体积至少为 $c_*\rho^d$（H4）。于是

$$
N_T\ \le\ \frac{\operatorname{Vol}_g(B_g(F(X_0),R+\rho))}{c_*\rho^d}.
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

**缩放与积分**。§3.1 的乘积领圈保证边界测地。若模板长度统一乘以 $\lambda$，则 $K$ 乘以 $\lambda^{-2}$，面积元乘以 $\lambda^2$，故积分曲率保持不变。

### 4.6 注：三种曲率与常数差异

1. **不要混用**：Ollivier–Ricci（离散概率）、黎曼（本文）、Gauss 积分（二维拓扑）是三个量；续篇给出的离散例子（三度树 $\kappa=-2/3$、$K_4$ 完全图 $\kappa=+2/3$）不进入本文的 R4。
2. **常数**：[负曲率稿](IHKST-知识光锥容量与负曲率必要性.md) 在"几何须分辨状态"（H-ε）的假设下得到无 $(1+\varepsilon)$ 的常数；本文用构造自动满足分辨，代价是夹逼损失 $(1+\varepsilon)$。两者同形〔对应 C17〕，按一处计数。
3. **曲率界的尺度**。固定 $\varepsilon,c_K$ 和模板后，紧致模板上的曲率有统一下界，二维连接圆柱与乘积领圈上的高斯曲率为零。若有 $m\ge3$ 的分支片，R5 保证该片某处曲率为负；在一族长度缩放因子 $\lambda\to0$ 的构造中，该处曲率按 $\lambda^{-2}$ 放大。R4 约束每个固定构造的 Ricci 下确界。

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

**构造**。按事件的入度与出度选取 §3.1 的模板，入端口的模板半径取 $2$，出端口取 $1$（在截断公式中分别使用 $ds^2+4d\varphi^2$ 和 $ds^2+d\varphi^2$）。事件度有界，模板种类有限。所有宽度均取在精确乘积区之内。设模板的最大内在直径为 $A>0$，取 $0<\lambda\le c_K/(4A)$。第 $t$ 层将模板长度乘以 $\lambda\varepsilon_t$，含领圈的事件片直径至多为 $c_K\varepsilon_t/4$。第 $t$ 层出端口和第 $t+1$ 层入端口的半径分别为 $\lambda\varepsilon_t$ 与 $2\lambda\varepsilon_{t+1}$，两者恰好相等。每条边取该半径的平圆柱，保留精确自由段轴长 $\ell_t$，两端各加与相应端口等宽的乘积领圈，按 §3.1 重合拼接。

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
2. **尺度代价**。层长 $\ell_t$ 随 $t$ 递增趋于 $c_K$，端口半径与事件片直径随 $\varepsilon_t$ 收缩。在无穷多层的圆柱中点，固定半径 $0<\rho<15c_K/32$ 的球始终位于自由段内，二维体积至多为 $4\pi\rho\lambda\varepsilon_t$。因此 R3 所需的一致体积下界不能直接沿用。若同一非平坦模板在任意高层出现，其非零曲率的绝对值随缩放而无界。
3. **与加厚稿的关系**：加厚稿注 8.5 说明"固定 $\varepsilon$ 的黎曼距离只能保有限窗口"；R6 用非一致的层长把非法路径的成本推高到 $>c_K\Delta t$，从而得到**全局**精确，代价见上一条。
4. **高维**：$d>2$ 时取乘积 $\mathcal M^2\times S^{d-2}$，距离不小于底空间、合法路径可沿固定截面走，故 R6 仍成立。

### 5.5 带曲率的知识时空与稳定输出

**推论 R6.1（因果关系与非零曲率的同时实现）**。对 H2 下任一非空事件图，可以选择 R6 的二维空间度量，使每个标记点 $F(E)$ 都有负的高斯曲率，同时保持 R6 对全部标记事件对的因果等价。每个事件片有 $m$ 个端口时，其积分曲率为 $2\pi(2-m)$。

*证明* 在 §5.2 的每种事件片模板内部选一个与端口领圈分离的坐标圆盘，以盘心为标记点。在较小的同心盘内指定度量 $du^2+\cosh^2(u)\,dv^2$，其高斯曲率为 $-1$。在两盘之间用光滑截断函数将它与原度量作凸组合。所得度量正定光滑，领圈仍取 §5.2 指定的乘积度量。模板种类有限，改好后重取最大直径 $A$，再依 §5.2 选择 $\lambda$。第 $t$ 层标记点的曲率即为 $-(\lambda\varepsilon_t)^{-2}$。含领圈的直径预算、相邻端口半径和圆柱自由段长度仍满足引理 5.2、5.3，故完备性与 R6 的双向因果判据同时成立。边界仍为测地线，R5 的 Gauss–Bonnet 计算给出所述积分。静态直积度量 $G=-c_K^2d\tau^2+g$ 在空间切平面上的截面曲率等于 $g$ 的高斯曲率，所以对应时空的曲率张量在每个标记事件处非零。$\square$

**单条输出历史的显式模型**。设固定输入与规则产生历史 $E_t=(X_t,t)$，$t=0,1,\ldots$（有限历史同理），记第 $t$ 步的可观测输出为 $z_t$。即使所有 $z_t$ 相同，事件仍由时钟区分。在 $\mathbb R^2$ 上取坐标 $(x,y)$，标记 $F(E_t)=(c_Kt,0)$。为表达希望区分的输出特征，可选定一个编码 $s(z)\in[0,1]$。给定 $\kappa_0>0$，令 $\psi$ 为取值在 $[0,1]$ 的光滑函数，支集包含于 $(-1/3,1/3)$ 且 $\psi(0)=1$。设

$$
a(x)=\kappa_0^2\!\left[1+\sum_t s(z_t)\psi(x/c_K-t)\right],\qquad
h(x,y)=\cosh\!\big(y\sqrt{a(x)}\big),\qquad
g=dy^2+h(x,y)^2dx^2 .
$$

各项支集互不相交，和局部有限，故 $g$ 光滑。因 $h\ge1$，$g$ 支配欧氏度量，故完备。沿 $y=0$ 有 $h=1$，任何连接两个标记点的路径长度又至少为 $|\Delta x|$，所以 $d_g(F(E_i),F(E_j))=c_K|j-i|$。在静态直积中，标记事件 $E_i$ 可因果到达 $E_j$ 当且仅当 $i\le j$，对应这条历史的全部前后关系。

对上述度量，$\Gamma^y_{xx}=-hh_y$，$\Gamma^x_{xy}=h_y/h$，$\Gamma^x_{xx}=h_x/h$。代入曲率公式得 $K=-h_{yy}/h=-a(x)$。因而整个空间满足 $K\le-\kappa_0^2$，且

$$
K(F(E_t))=-\kappa_0^2\bigl(1+s(z_t)\bigr).
$$

同一编码得到同一标记曲率，编码值不同则标记曲率不同。如果只要求存在一个非平坦实现，取 $s\equiv0$ 即得到常曲率 $-\kappa_0^2$ 的模型。此处 $s$ 是明确给定的输出读数，例如可以取 AI 自身记录的二值判定；仅观察到重复输出时，其语义解释及曲率尺度仍有选择余地。该模型实现的是一条带时钟的历史。若固定输出还能由不同的合法内部历史产生，它们之间的全部因果关系由推论 R6.1 处理。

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

**引理 6.2**【已证·初等】在常曲率 $-\kappa^2$ 的双曲空间 $\mathbb H^d_{-\kappa^2}$ 中，设起点到半径 $r$ 的目标球的球心距离为 $L>r$。命中该球的初始方向半角 $\alpha$ 满足

$$
\sin\alpha=\frac{\sinh(\kappa r)}{\sinh(\kappa L)},
\qquad
m_{\mathrm{dir}}=\frac{|C_\alpha|}{|S^{d-1}|}
\ \asymp\ C_{\kappa,r,d}\,e^{-(d-1)\kappa L}\quad(L\to\infty),
$$

其中 $C_\alpha$ 是球面 $S^{d-1}$ 上的角半径为 $\alpha$ 的球冠。

*证明* 取包含起点、球心与命中点的 2-平面；在该平面内作切线直角三角形，得 $\sin\alpha=\sinh(\kappa r)/\sinh(\kappa L)$。球冠面积对小 $\alpha$ 满足 $|C_\alpha|/|S^{d-1}|\asymp\alpha^{d-1}$；而 $\sin\alpha\asymp e^{-\kappa L}$，故 $m_{\mathrm{dir}}\asymp e^{-(d-1)\kappa L}$。$\square$

### 6.3 引理（一般负曲率）

**引理 6.3**【已证·比较定理】设 $(\mathcal M,g)$ 完备单连通，$\sec\le-\kappa^2<0$。令 $d(o,c)=L>r$，从 $o$ 发出的单位速射线 $\gamma$ 与从 $o$ 到 $c$ 的方向夹角为 $\alpha$。若 $\gamma$ 命中半径 $r$ 的目标球，则

$$
\sin\frac{\alpha}{2}\ \le\ \frac{\sinh(\kappa r)}{\sinh(\kappa L)} .
$$

*证明* 设 $p=\gamma(s)$ 为命中点。由 Cartan–Hadamard 定理，射线各段均最短，故 $|s-L|\le d(p,c)\le r$。取 $q=\gamma(L)$，有 $d(q,c)\le |s-L|+r\le2r$。三角形 $oqc$ 的两腰都是 $L$。由全局上曲率界的三角形比较，其顶角 $\alpha$ 至多为曲率 $-\kappa^2$ 模型中同边长三角形的顶角 $\bar\alpha$。双曲余弦定理给出 $\sinh(\kappa L)\sin(\bar\alpha/2)=\sinh(\kappa d(q,c)/2)\le\sinh(\kappa r)$，即得所求。$\square$

### 6.4 命题 R7（条件性俘获）

**命题 R7（命中型渐近俘获）**【已证·条件性：H6、H7′】令 $W(T)$ 为预算 $T$ 内至少一次命中 $B(c_n,r)$ 的概率，每次发射点到球心的距离至少为 $L_n>r$。固定 $d,r,\kappa,D$，有

$$
\boxed{\ W(T)\ \le\ D\,C_{\kappa,r,d}\,T\,e^{-(d-1)\kappa L_n}\ }.
$$

若 $L_n/\ln n\to\infty$，则对任意固定多项式界 $T=n^p$，$W(n^p)\to0$。

即：对每个固定 $c>0$，$\Pr(\text{命中}\le n^c)\to0$——这是"渐近概率俘获"的一个**命中版本**。

*证明* 固定一次发射的位置与发射前历史。由 H6，全程轨迹是该初始方向的测地线的一段。由引理 6.3，所有能命中的方向都落在以球心方向为轴、角半径 $\beta_n=2\arcsin(\sinh(\kappa r)/\sinh(\kappa L_n))$ 的球冠中。当 $L_n\to\infty$，有 $\beta_n=O(e^{-\kappa L_n})$。附录 B 的球冠面积公式给出归一化面积上界 $C_{\kappa,r,d}e^{-(d-1)\kappa L_n}$。在其余有界的 $L_n>r$ 区间内，面积至多为 $1$，增大同一常数即可覆盖。乘以条件密度上界 $D$，即得每次发射的条件命中概率上界。把预算内的发射依次编号到 $\lfloor T\rfloor$，空缺编号的命中事件取空集。取全概率再用联合界即得结论。最后 $p\ln n-(d-1)\kappa L_n\to-\infty$，故 $W(n^p)\to0$。$\square$

**注 6.4**。证明只在球冠面积估计处使用 H7′。若对某类计算图能直接得到同样的方向测度上界，H6 下的联合界同样适用。方向可以依赖历史并满足同一条件密度界。若只限制每次尝试的持续时间，并行发射的总数需要另行计入预算。

**反例 6.4b（局部负曲率不足）** 取 $\mathcal M=\mathbb R\times S^1$，$g=dx^2+f(x)^2d\varphi^2$，$f(x)=a(2-\cos x)$，取 $0<a<r/\pi$、$r=1/4$。起点 $o=(0,0)$，目标中心 $c_n=(2\pi n,0)$，目标球 $B(c_n,r)$，$L_n=d(o,c_n)=2\pi n$（沿 $x$ 轴最短）。

1. **局部条件成立**：$K=-f''/f=-\cos x/(2-\cos x)$。目标球内 $|x-2\pi n|\le1/4$，故 $K\le-\cos(1/4)/(2-\cos(1/4))<-1/2$，与 $n$ 无关。
2. **到达截面即命中**：$x=2\pi n$ 处整圆周长 $2\pi f(2\pi n)=2\pi a<2r$，故该圆周全部落在 $B(c_n,r)$ 内。
3. **固定比例方向线性时间到达**：令 $\alpha$ 为初始方向与 $+x$ 轴的夹角。测地线守恒量 $J=f^2\dot\varphi=a\sin\alpha$（$f(0)=a$）；因 $f\ge a$，

$$
\dot x^2=1-\frac{J^2}{f^2}\ge1-\sin^2\alpha=\cos^2\alpha\ge\frac14
\qquad(|\alpha|\le\pi/3),
$$

且初始 $\dot x>0$，故 $\dot x\ge1/2$ 恒成立。这些方向在时间 $\le2L_n/c_K$ 内到达 $x=2\pi n$，即命中目标球。

取一次尝试，在时刻 $1$ 发射并在 $S^1$ 上均匀抽方向（$D=1$）。这满足 H6 的总发射数预算，且

$$
W(1+2L_n/c_K)\ \ge\ \frac13,
$$

由于 $L_n/\ln n\to\infty$，对充分大的 $n$ 也有 $W(n^2)\ge1/3$。因此，仅约束目标球附近的负曲率不足以推出 R7 的指数界或其渐近结论。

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
- 在两度量的恒等对应下，连续直积时空的光锥不同。

*构造* 取 $\mathcal M=\mathbb R\times S^1$，$g_f=dx^2+f(x)^2d\varphi^2$，标记 $F(k_n)=(n,0)$。任何连接 $(i,0)$ 与 $(j,0)$ 的路径长度至少为 $|i-j|$，沿轴取等号。由静态直积的判据，所有标记事件对的因果关系相同。取 $a>0$，令 $f_0=1$、$f_1=\cosh(ax)$。因 $f_j\ge1$，两空间的有界闭球均落在紧致坐标带内，故度量完备。由 $K=-f''/f$，两者曲率分别恒为 $0$ 和 $-a^2$。在 $x=\pi$ 处，向量 $\partial_\tau+c_K\partial_\varphi$ 在第一种直积度量下为类光，在第二种度量下为类空，故该处光锥不同。以 $(0,0)$ 为球心，半径 $R>\pi$ 的球包含 $|x|<R-\pi$ 的整条带，且位于 $|x|<R$ 内：先沿 $x=0$ 的圆周转到所需角度，耗长至多 $\pi$，再沿轴线走即可。由面积元 $f_j(x)\,dx\,d\varphi$ 积分，两种球体积的增长阶分别为 $\asymp R$ 和 $\asymp e^{aR}$。$\square$

**引理 7.1（局部曲率积分恒等式）** 对 $g=du^2+f(u)^2d\varphi^2$，$K=-f''/f$，故

$$
\int K\,dA=\int_0^\ell\int_0^{2\pi}\Bigl(-\frac{f''}{f}\Bigr)f\,d\varphi\,du=-2\pi\bigl[f'(\ell)-f'(0)\bigr].
$$

若两端平直连接（$f'(0)=f'(\ell)=0$），则 $\int K\,dA=0$；非恒定的 $f$ 必使 $K$ 在正负之间变化。$\square$

**注 7.2** 这不是"曲率无关紧要"，而是：**距离与因果不足以确定度量**；要谈曲率必须同时指定度量类（例如常负曲率）或规范条件。这是 R3/R4 与 R7 不能共用"任意度量"的原因。

---

## §8 路线定理

**定理 R（路线定理，条件性合取）** 下表每行的结论在该行所列假设下成立，各行的存在量词分别作用于本行的构造。

| 编号 | 结论 | 假设 | 判决 |
| --- | --- | --- | --- |
| (i) | 内禀空间无限维、$\cong\ell^2$ | H1, H1′ | R1 |
| (ii) | 距离夹逼与多项式等价 | H2（可逆成本图） | R2, R2.1 |
| (iii) | 熵桥与曲率下界；非负 Ricci 不可能 | H2, H3, H4, H5 | R3, R4, R4.1 |
| (iv) | 二维局部积分曲率 $2\pi(2-m)$ | R2 的二维版本 | R5 |
| (v) | 全局事件因果精确，可同时使标记事件处曲率非零 | H2（事件图） | R6、R6.1 |
| (vi) | 条件性命中俘获 | H6, H7′ | R7 |
| (vii) | 非唯一性 | — | R8 |

*证明* 逐条由 §2–§7 的命题给出；没有一步需要未列出的假设。$\square$

**命题 8.1（一般成本图的统一度量障碍）** 存在一个满足 H2、H3 的成本图，使得对每个 $0<\varepsilon<1$，任何满足 R2 距离夹逼的实现都无法同时满足 H7′ 的几何条件，即完备、单连通且 $\sec\le-\kappa^2$（某个 $\kappa>0$）。

*证明* 将无限二叉树的根与最近邻方格图 $\mathbb Z^2$ 的原点粘为一点，每条边均允许双向单位步转移。最大度数为 $6$。从原点出发，半径 $N$ 内至少包含树的第 $N$ 层的 $2^N$ 个顶点，故 $h_\theta\ge\ln 2$。树只有原点一个接入口，进入树再返回无法缩短方格内的距离。取方格上依次排列的四点 $(0,0),(N,0),(N,N),(0,N)$。相邻点距离为 $N$ 步，对角点距离为 $2N$ 步。

设一个实现同时满足两项条件。由全局曲率比较，H7′ 的空间是 $\mathrm{CAT}(-\kappa^2)$ 空间，从而满足 Gromov 双曲空间的四点不等式（经典定理，见 §11）。记四个像为 $a,b,c,d$。存在与 $N$ 无关的常数 $C<\infty$，使

$$
d_g(a,c)+d_g(b,d)\le
\max\{d_g(a,b)+d_g(c,d),\,d_g(a,d)+d_g(b,c)\}+C.
$$

由 R2，左端至少为 $4c_KN$，右端至多为 $2(1+\varepsilon)c_KN+C$。于是 $2(1-\varepsilon)c_KN\le C$ 对所有正整数 $N$ 成立，与 $\varepsilon<1$ 矛盾。$\square$

**路线的适用范围与待证问题**

- **G1（同一度量）**。(ii)(iii) 采用固定尺度的成本图度量，(v) 构造分层事件图度量，(vi) 在 H7′ 的传播空间上使用 H6。命题 8.1 已排除对全部 H2、H3 图同时实现 R2 和 H7′ 的方案。对特定图类能否兼顾成本、因果与命中估计，仍需分别证明。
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

1. **单一度量的适用图类**。一般图的 R2 与 H7′ 存在命题 8.1 的障碍。待证的是哪些受限图类允许同一度量保成本、保事件因果并满足 H7′，或者能否在保成本的几何中直接控制目标的命中方向测度。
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
| 上曲率界的全局三角形比较、负曲率空间的 Gromov 四点不等式 | Bridson 与 Haefliger，*Metric Spaces of Non-Positive Curvature*，II.1、II.4 与 III.H.1。[全局比较](https://webhomes.maths.ed.ac.uk/~v1ranick/papers/bridsonhaefligerx.pdf#page=216) · [双曲性与四点条件](https://webhomes.maths.ed.ac.uk/~v1ranick/papers/bridsonhaefligerx.pdf#page=433) |
| Jacobi/Riccati/Raychaudhuri | 经典广义相对论与黎曼几何（如 O'Neill） |
| 图的黎曼加厚 / 正则邻域 | 度量几何与图几何化的标准构造 |
| Ollivier–Ricci 曲率 | Ollivier, J. Funct. Anal. 256 (2009) |
| 偏置随机游走吸收概率 | 经典随机过程（赌徒破产） |

**【注 11.1】** §6.3 和命题 8.1 使用的比较几何结果已列出对应章节，其余各行标示经典工具及来源。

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

**A.4 完备性检查** 层长 $\ge15c_K/16>0$，局部有限性给出有限半径只涉及有限构件，故构造完备。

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

特别地，$d=2$ 时全圆上的球冠占比为 $\alpha/\pi$。若改在以球冠轴为中心的前向半圆上归一化，且 $\alpha\le\pi/2$，相应占比为 $2\alpha/\pi$，与 §6.6 的尖端示例一致。$\square$
