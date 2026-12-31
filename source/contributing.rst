Building and Contributing
=========================

PySysLink is developed in the repositories of its `GitHub organization <https://github.com/PySysLink>`_:

.. list-table::
   :header-rows: 1
   :widths: 36 64

   * - Repository
     - Content
   * - `PySysLinkEditor <https://github.com/PySysLink/PySysLinkEditor>`_
     - Extension of VS Code
   * - `PySysLinkToolkit <https://github.com/PySysLink/PySysLinkToolkit>`_
     - Python package
   * - `PySysLinkBaseBundle <https://github.com/PySysLink/PySysLinkBaseBundle>`_
     - Engine, plugins and basic blocks. Each one is a submodule with its own repository
   * - `PySysLinkDocumentation <https://github.com/PySysLink/PySysLinkDocumentation>`_
     - This documentation
   * - `PySysLinkExamples <https://github.com/PySysLink/PySysLinkExamples>`_
     - Models of the examples

Each part can be built independently, with the released version of the other ones. The parts are described in :doc:`architecture`.

The :doc:`contribution guidelines <contribution_guidelines>` explain how to propose a change, in which repository, and the
license of the contributions. This page explains how to build and test each part. There are ideas in the :doc:`roadmap`.

.. _build-engine:

Engine
------

Download the bundle with all its submodules:

.. code-block:: bash

    git -c url."https://github.com/".insteadOf="git@github.com:" clone --recurse-submodules \
        https://github.com/PySysLink/PySysLinkBaseBundle.git
    cd PySysLinkBaseBundle

Install the dependencies. In Fedora:

.. code-block:: bash

    sudo dnf install gcc-c++ cmake ninja-build git pkgconf-pkg-config boost-devel eigen3-devel yaml-cpp-devel yaml-cpp-static \
        hdf5-devel hdf5-static highfive-devel libaec-static zlib-ng-compat-devel zlib-ng-compat-static libstdc++-static \
        spdlog-devel fmt-devel open62541-devel ghdl python3-devel

Build and install it in ``/usr/local``:

.. code-block:: bash

    cmake -S . -B build -G Ninja
    cmake --build build
    sudo cmake --install build

After changing the code, repeat the last two commands. Do not install it in more than one place, because the first ``PySysLinkBase`` of the ``PATH``
is the one that is used.

.. note::
    The bundle can not be built directly in Debian and Ubuntu, as their static libraries are in another folder. The
    `Dockerfile <https://github.com/PySysLink/PySysLinkBaseBundle/blob/main/Dockerfile>`_ of the repository builds it in any distribution, and
    creates the same packages as the releases. The README has the commands, and more options of the build.

Tests
~~~~~

The tests are built with the option ``BUNDLE_TESTS``, in another folder. They need a Python environment with ``pytest``, ``scipy``, ``fmpy`` and
``pysyslink_toolkit``:

.. code-block:: bash

    cmake -S . -B build_tests -DBUNDLE_TESTS=ON -DPython3_EXECUTABLE=/path/to/venv/bin/python
    cmake --build build_tests
    ctest --test-dir build_tests --output-on-failure

The folder ``tests`` has complete models, that are simulated with the installed engine and compared with an analytical solution or with one that is
calculated in Python:

.. code-block:: bash

    PYSYSLINK_PREFIX=/usr/local python -m pytest tests

Adding a Basic Block
~~~~~~~~~~~~~~~~~~~~

The basic blocks are in the repository `BlockLibrariesBasicBlocksBasicCpp <https://github.com/PySysLink/BlockLibrariesBasicBlocksBasicCpp>`_, in two
libraries. Both are explained in :doc:`creating_blocks`:

* ``BasicBlocks`` has the low level blocks, written in C++. In a ``.pslk`` file its name is ``core_BasicBlocks``.
* ``composed_blocks`` has high level blocks written in Python. When the model is compiled, each one becomes one or more
  blocks of ``BasicBlocks``, so they need nothing else in the simulation.

The first one has a folder for each category in ``src``. The folder has a ``.cpp`` file, which registers the blocks for each
data type, and a ``.yaml`` file, with what the editor shows. To add a low level block, write its class and add it to both files.

To add a composed block, write in ``toolkit_composed_blocks_plugin`` a function that builds it with
``BlockComposition``, and add its description to the ``.pslkblp.yaml`` file next to it.

In both cases, add the block to the default palette, which is in the toolkit, and a test with its expected result.

Toolkit
-------

It needs Python 3.10 or newer. Install it in a virtual environment, in editable mode, so that the changes are used without installing it again:

.. code-block:: bash

    git clone https://github.com/PySysLink/PySysLinkToolkit.git
    cd PySysLinkToolkit
    python -m venv venv
    source venv/bin/activate
    pip install -e ".[test]"
    pytest

Select this environment in VS Code to use it in the editor.

Editor
------

It needs `Node.js <https://nodejs.org>`_:

.. code-block:: bash

    git clone https://github.com/PySysLink/PySysLinkEditor.git
    cd PySysLinkEditor
    npm ci
    npm install -g typescript
    code .

Press ``F5`` to open another window of VS Code with the extension. After changing the code, run ``Developer: Reload Window`` in that window.

These are the tests. The ones of the browser use the real windows of the editor:

.. code-block:: bash

    npm run lint
    npm run test:unit

    npx playwright install chromium   # Only the first time
    npm run test:browser

Documentation
-------------

It is written in reStructuredText and built with Sphinx. Doxygen creates the pages of the C++ API from the code of the engine:

.. code-block:: bash

    git clone --recurse-submodules https://github.com/PySysLink/PySysLinkDocumentation.git
    cd PySysLinkDocumentation
    pip install -r requirements.txt
    doxygen Doxyfile.in
    make html

The first page is ``build/html/index.html``.

The pages of the blocks are created from the descriptions of their YAML files, that are exported to ``block_reference/blocks.json``. The README of that
folder explains how to update them, and how to add more information to the page of a block.

The images of the editor are created by a program, that opens the example models and takes the snapshots. After a change in the look of the editor, run it
in the repository of the editor to update them. The repositories of the examples and of the documentation have to be in the same folder as the one of the
editor, and the toolkit in the active Python environment:

.. code-block:: bash

    npm run snapshots
