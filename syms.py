# + [markdown] id="J6tf-QiYgg9g"
# Cousider a sphore placed at $\underline{x}_{0} =( x_{0} ,y_{0} ,z_{0})$ in an unkuown electriz field $\vec{E} =E_{0}( E_{x}\hat{x} +E_{y}\hat{y} +\hat{z})$
#
# where we assune it is uniform (across the sphene)
#
# The perturbation in the potenhal on a surface $z=0$ is
# \begin{equation*}
# \delta \phi =\tau \frac{E_{0}( E_{x}( x-x_{0}) +E_{y}( y-y_{0}) -z_{0})}{\left[( x-x_{0})^{2} +( y-y_{0})^{2} +z^{2}_{0}\right]^{3/2}}
# \end{equation*}
# set $\tau ^{\prime } =-\tau E_{0}$ and drop prime.
# \begin{equation*}
# \delta \phi =\tau \frac{( E_{x}( x_{0} -x) +E_{y}( y_{0} -y) +z_{0})}{\left[( x_{0} -x)^{2} +( y_{0} -y)^{2} +z^{2}_{0}\right]^{3/2}}
# \end{equation*}
# consider the perturbation at a receptor at
# \begin{equation*}
# \underline{x} =x_{i} \Rightarrow (x,y,z)=( x_{i} ,y_{i} ,0) :\ \ \delta \phi =\delta \phi _{i}
# \end{equation*}
# \begin{equation*}
# \Longrightarrow \delta \phi _{i} =\frac{\tau [ E_{x}( x_{0} -x_{i}) +E_{y}( y_{0} -y_{i}) +z_{0}]}{\left[( x_{0} -x_{i})^{2} +( y_{0} -y_{i})^{2} +z^{2}_{0}\right]^{3/2}} \quad i=1\dotsc n
# \end{equation*}
# $x_0 ,y_0 ,z_0 ,\tau ,E_x ,E_y$ are the unkuowns
#
# $\delta\phi _i ,x_i ,y_i$ known
# \begin{equation*}
# \delta \Phi (\mathbf{x} )=\frac{\Gamma a^{3}\mathbf{E}(\mathbf{x_{obj}}) \cdotp (\mathbf{x_i-x_{obj}})}{| \mathbf{x_i-x_{obj}}| ^{3}}
# \end{equation*}
# https://github.com/sympy/sympy/wiki
# -


# %config Completer.use_jedi = False

# + id="J6tf-QiYgg9g"
import sympy as sm

sm.init_printing()

# unknowns
x_0, y_0, z_0, tau, E_x, E_y = sm.symbols("x_0 y_0 z_0 tau E_x E_y", real=True)

# knowns
x_i, y_i = sm.symbols("x_i ,y_i", real=True)

# (Delta_x, Delta_y, z_0)
del_x_vec = sm.Matrix((x_0 - x_i, y_0 - y_i, z_0))
E_field = sm.Matrix((E_x, E_y, 1))

perturbation = tau * del_x_vec.dot(E_field) / del_x_vec.norm()**3
perturbation = tau * del_x_vec.T * E_field * (del_x_vec.norm() ** 3) ** -1

perturbation_pure = (
    tau
    * sm.UnevaluatedExpr(del_x_vec.T)
    * sm.UnevaluatedExpr(E_field)
    * sm.UnevaluatedExpr(del_x_vec.norm() ** 3) ** -1
)

perturbation, perturbation_pure


# + [markdown] id="5JLGCMIlxTu0"
# https://docs.sympy.org/latest/modules/matrices/matrices.html#sympy.matrices.matrices.MatrixCalculus.jacobian
#
# https://docs.sympy.org/latest/modules/matrices/matrices.html#basic-manipulation
#
# delta_phi_i = sm.symbols("\delta\phi_i")
#
# diff wrt
# symbs = (x_0, y_0, z_0, tau, E_x, E_y)
#
# pert_F = sm.Matrix([perturbation - delta_phi_i])
# pert_F = perturbation - sm.Matrix([delta_phi_i])
# display(pert_F, symbs)
#
# Jac = pert_F.jacobian(symbs)  # product + 2 chainz, actually just gradient
#
# display(perturbation_pure)
# J_pure = sm.Matrix([perturbation_pure]).jacobian(symbs)
#
# Jac.T
# del_x_vec, sm.Matrix([sm.UnevaluatedExpr(del_x_vec)]).jacobian(
#     symbs[:3]
# ), del_x_vec.jacobian(symbs[:3])


# + [markdown] id="vMFWmQgG_33b"
#
# \begin{gather*}
# \nabla \mathbf{f} =\nabla \begin{bmatrix}
# f_{1}\\
# f_{2}\\
# f_{3}
# \end{bmatrix} =\begin{bmatrix}
# \nabla f_{1}\\
# \nabla f_{2}\\
# \nabla f_{3}
# \end{bmatrix}\\
# \nabla =\left[\dfrac{\partial }{\partial x_{1}} ,\dfrac{\partial }{\partial x_{2}} ,\dfrac{\partial }{\partial x_{3}}\right]
# \end{gather*}

# + id="hz6Abn4xlY7I"
fir_3_ez = E_field

fir_3_har = -3 * del_x_vec * del_x_vec.T * E_field * del_x_vec.norm() ** -2

t_ = del_x_vec.T * E_field / tau

xy = del_x_vec[:-1, :]

pog = (fir_3_ez + fir_3_har).col_join(t_).col_join(xy)
pog_=pog

pog *= tau * del_x_vec.norm() ** -3

# sm.simplify(pog - Jac.T)

# pog_ = (fir_3_ez + fir_3_har).col_join(t_).col_join(xy)
# sm.simplify(pog_[:3,:]-E_field)

# sm.latex(perturbation_pure)

# sm.Matrix([del_x_vec.norm() ** -3]).jacobian(vars_).T*del_x_vec.norm() ** 3

Jac[:,:3].T,sm.UnevaluatedExpr(fir_3_ez) -3 * sm.UnevaluatedExpr( del_x_vec * del_x_vec.T * E_field * del_x_vec.norm() ** -2)

# + id="WqqhSW90tbPO"
import numpy as np

recept_loc = np.array(
    (
        (4, 1),
        (4, 2),
        (4, 3),
        (-4, 1),
        (-4, 2),
        (-4, 3),
    )
)

x_i_ = recept_loc[:, 0]
y_i_ = recept_loc[:, 1]
