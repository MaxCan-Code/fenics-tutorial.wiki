FROM quay.io/fenicsproject/stable

RUN sed -ir "282 s/^/#/" /usr/local/lib/python3.6/dist-packages/dolfin/common/plotting.py

# RUN curl -sL https://deb.nodesource.com/setup_lts.x | sudo -E bash -
# RUN apt update && apt-get install -y nodejs python-qt4 libgl1-mesa-glx

RUN pip install -U pip jupyterlab-lsp # vedo k3d pyvista ipyvtk_simple

RUN pip install -U jupyterlab_code_formatter black isort

RUN pip install git+https://github.com/krassowski/python-language-server.git@main # 'python-language-server[all]'

RUN pip install -U git+https://github.com/ekaschalk/jedhy.git git+https://github.com/Calysto/calysto_hy.git
RUN python3 -m calysto_hy install

RUN pip install -U pandas jupytext jupyterlab

WORKDIR /home/fenics

# EXPOSE 8888
ENTRYPOINT ["jupyter", "lab", "--ip=0.0.0.0", "--allow-root"]

# sed stuff
# https://stackoverflow.com/a/2112496
# https://stackoverflow.com/a/36265344

# node stuff
# https://github.com/nodesource/distributions/blob/master/README.md#debinstall
