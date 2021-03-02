# + pycharm={"name": "#%%\n"}
# test-runtime.py
# %time %run ../vol1_updated/ft10_poisson_extended.py


# +
# # !rm -rf poisson_extended/

# + pycharm={"name": "#%%\n"}
# %time %run ../vol1_updated/ft10_poisson_extended.py
# -


# $$r = {\ln(E_i/E_{i-1})\over\ln (h_i/h_{i-1})}{\thinspace .}$$
# https://fenicsproject.org/pub/tutorial/sphinx1/._ftut1006.html#computing-convergence-rates-2

# $$
# \Phi (\mathbf{x}) =\sum ^{N}_{j=1}\frac{q_{j}}{4\pi \epsilon _{0} \epsilon _{e}}\frac{1}{| \mathbf{x-x}_{j}| }
# $$


# +
from dolfin import *
import matplotlib.pyplot as plt
# import sys

def test_warps(cuts = (4, 10)):
    'doc here'
    n = 7 ** 2
    l=12
    mesh = UnitSquareMesh(n,n)
    f = Expression(
        "sin(6 * (x[0] + x[1])) * exp(-100 * (pow(x[0] - 0.7, 2) + pow(x[1] - 0.7, 2)))"
        + "+exp(-100 * (pow(x[0] - 0.2, 2) + pow(x[1] - 0.2, 2)))*a",
        degree=2, a=sys.maxsize
    )

    # f(.3,.3)=1e5

#     plot(f, mode="warp", mesh=mesh)
#     plt.show()
    # plot(f, mesh=mesh)
    # plt.show()

    mesh = RectangleMesh((Point(-l,-l)), Point(l, l), n, n*2)
    V = FunctionSpace(mesh, "CG", 1)
    u = Function(V)

    poles = (4, 10)
    # make and apply point source
    # make plane charge
    side, fwd = poles # (4, 10)
    corner = Point(-side / 2, -fwd / 2)
    mesh_coords = RectangleMesh(
        corner, Point() - corner, side - 1, fwd - 1).coordinates()

    # q = 20 mV / cm
    num_src = side * fwd
    q = 20 / num_src
    q_l = (-q,) * side + (q,) * (num_src - side)

    points = [
        (Point(a), b_)
        for a, b_ in zip(mesh_coords, q_l)
    ]

    p = PointSource(V, points)
    # p = PointSource(V,Point(0,0.5),1)
    p.apply(u.vector())

    plot(u)
    plt.show()
    plot(u, mode="warp")

    return

display(test_warps.__doc__, test_warps.__name__)
plt.figure(figsize=(10,10))
test_warps()

# sys.float_info.max,sys.maxsize
# (5,)*20+(1,)

"""
from paraview.vtk.numpy_interface import dataset_adapter as dsa
spp=dsa.WrapDataObject(servermanager.Fetch(GetActiveSource())).PointData['f_115']
GetActiveSource().Isosurfaces=spp
Render()
GetActiveSource().Isosurfaces=np.linspace(-2,.5,10)
dir(GetActiveSource())
"""

