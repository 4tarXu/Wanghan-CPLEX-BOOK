# Formula Catalog

All formulas use one display block per expression so they render in MathJax, KaTeX, and plain Markdown viewers.

## Generic OPL model

$$\max\{\text{or}\ \min\; f(x): x \in X,\; g(x) \le 0\}$$

## Production planning

$$\max \sum_{p\in P} cm_p q_p$$

$$\sum_{p\in P} a_{pm}q_p \le cap_m \quad \forall m\in M$$

$$0\le q_p\le demand_p \quad \forall p\in P$$

## Sparse production options

$$\min \sum_{o\in O} cost_o q_o$$

$$\sum_{o\in O:\,product(o)=p}q_o\ge demand_p \quad \forall p\in P$$

$$\sum_{o\in O:\,plant(o)=a}q_o\le capacity_a \quad \forall a\in A$$

## Set covering

$$\min \sum_{i\in I}y_i$$

$$\sum_{i\in I:\,t_{ij}\le T}y_i\ge 1 \quad \forall j\in J$$

$$y_i\in\{0,1\} \quad \forall i\in I$$

## Minimum-cost flow

$$\min \sum_{(i,j)\in E}c_{ij}x_{ij}$$

$$\sum_{j:(i,j)\in E}x_{ij}-\sum_{h:(h,i)\in E}x_{hi}=s_i \quad \forall i\in V$$

$$x_{ij}\ge 0 \quad \forall (i,j)\in E$$

## Weighted Manhattan location

$$\min K\sum_{s\in S}\sum_{a\in\{x,y\}}d_s\lvert coord_{sa}-coord_{La}\rvert$$

## Revenue-management DLP

$$\max \sum_{i\in R}r_i x_i$$

$$\sum_{i\in R}a_{hi}x_i\le C_h \quad \forall h\in H$$

$$x_i\le D_i \quad \forall i\in R$$

## Capacitated lot sizing

$$\min \sum_{t=1}^{T}(s_tz_t+h_ti_t+p_tq_t)$$

$$i_t=i_{t-1}+q_t-d_t \quad \forall t=1,\ldots,T$$

$$q_t\le c_tz_t \quad \forall t=1,\ldots,T$$

$$z_t\in\{0,1\},\;q_t\ge0,\;i_t\ge0 \quad \forall t=1,\ldots,T$$

## Binary logic linearizations

$$x_1\Rightarrow x_2\;\Longleftrightarrow\;x_1\le x_2$$

$$x_1\land x_2\;\Longleftrightarrow\;x_1+x_2=2$$

$$x_1\lor x_2\;\Longleftrightarrow\;x_1+x_2\ge1$$

$$x_1\oplus x_2\;\Longleftrightarrow\;x_1+x_2=1$$
