Installation
============

PySysLink has three parts, and the three are needed:

* the PySysLinkBase bundle, which provides the simulation engine and its plugins;
* the ``pysyslink-toolkit`` Python package, which compiles the models and starts the simulations;
* the PySysLink VS Code extension, which edits the models.

The requirements are a Linux system with a 64 bit x86 processor, Python 3.10 or later, and
`VS Code <https://code.visualstudio.com/>`_.

.. note::
    Windows is not yet supported. You can test PySysLink on a Windows machine using
    `WSL <https://learn.microsoft.com/windows/wsl/install>`_, following the steps for Ubuntu.

Simulation Engine
-----------------

Install the PySysLinkBase bundle with the package for your distribution. In Ubuntu or Debian:

.. code-block:: bash

    wget https://github.com/PySysLink/PySysLinkBaseBundle/releases/download/v0.4.0/PySysLinkBaseBundle-0.4.0-Linux-x86_64.deb

    sudo apt install ./PySysLinkBaseBundle-0.4.0-Linux-x86_64.deb

In Fedora:

.. code-block:: bash

    sudo dnf install https://github.com/PySysLink/PySysLinkBaseBundle/releases/download/v0.4.0/PySysLinkBaseBundle-0.4.0-Linux-x86_64.rpm

The packages have been tested in Ubuntu 22.04, Ubuntu 24.04 and Fedora 44. Check that the engine is found:

.. code-block:: bash

    PySysLinkBase --help

All the versions are on the `releases of PySysLinkBaseBundle <https://github.com/PySysLink/PySysLinkBaseBundle/releases>`_,
also as a ``tar.gz`` file. For other systems, the engine can be
:ref:`built from its sources <build-engine>`.

Toolkit
-------

The toolkit is installed in the Python interpreter that you use with your models. A virtual environment in the folder of the
models is recommended:

.. code-block:: bash

    mkdir ~/pysyslink_test
    cd ~/pysyslink_test

    python3 -m venv venv

    source venv/bin/activate

    python -m pip install pysyslink-toolkit

    pysyslink --help

.. note::
    In Ubuntu and Debian, the module that creates the virtual environments is in another package:
    ``sudo apt install python3-venv``.

Editor
------

Install the `PySysLinkEditor <https://marketplace.visualstudio.com/items?itemName=PySysLink.pysyslink-editor>`_ extension
from the VS Code Marketplace: search for ``pysyslink`` in the *Extensions* view, and click on **Install**.

.. image:: _static/media/pysyslinkeditor_vscodemarket.png
    :alt: PySysLinkEditor in the Extensions view of VS Code

The `Python extension <https://marketplace.visualstudio.com/items?itemName=ms-python.python>`_ of Microsoft is
installed with it, since the editor uses the interpreter that is selected on it.

The installation is now complete. Continue with :doc:`getting_started`.

.. _optional-packages:

Optional Packages
-----------------

The blocks that use external code need the tools of that code. Install only the ones that your models use:

.. list-table::
    :header-rows: 1
    :widths: 20 40 40

    * - Blocks
      - Ubuntu
      - Fedora
    * - FMU
      - ``pip install fmpy``, in the environment of the toolkit
      - The same
    * - Embedded C++
      - ``sudo apt install g++ cmake libeigen3-dev``
      - ``sudo dnf install gcc-c++ cmake eigen3-devel``
    * - Julia
      - The ones of embedded C++, and `Julia <https://julialang.org/downloads/>`_ with its official installer
      - The same
    * - Python
      - ``sudo apt install libpython3.12`` in 24.04, ``libpython3.11`` in 22.04
      - ``sudo dnf install python3-libs``
    * - Ngspice
      - The version of the distribution is too old
      - ``sudo dnf install libngspice``
    * - GHDL
      - The version of the distribution does not work
      - ``sudo dnf install ghdl``

.. note::
    Without ``fmpy``, the models with FMU blocks can not be simulated. The other models do not need it.

The Python blocks are executed by the engine with the shared library of Python 3.11 or later. It can be a different version from
the one of the toolkit.

Updating
--------

Update the three parts together, since each version of the editor and of the toolkit is tested with the engine of the same version:

* the engine, installing the package of the new version as above;
* the toolkit, with ``python -m pip install --upgrade pysyslink-toolkit``;
* the editor, from the *Extensions* view. By default, VS Code updates it automatically.
