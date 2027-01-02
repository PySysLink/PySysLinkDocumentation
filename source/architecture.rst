Architecture
============

The introduction describes the :doc:`general structure <introduction>` of PySysLink. This page describes each part with more detail, for the ones that
want to extend it or to change it.

.. list-table::
   :header-rows: 1
   :widths: 22 18 60

   * - Part
     - Language
     - Responsibility
   * - `PySysLinkEditor <https://github.com/PySysLink/PySysLinkEditor>`_
     - TypeScript
     - Draws and edits the models. It does not know the blocks nor what they do, it asks the toolkit.
   * - `PySysLinkToolkit <https://github.com/PySysLink/PySysLinkToolkit>`_
     - Python
     - Knows the available blocks, evaluates the properties, and compiles the models.
   * - `PySysLinkBase <https://github.com/PySysLink/PySysLinkBase>`_
     - C++
     - The engine. It simulates a list of blocks and links, that are created by its plugins.
   * - `Plugins and block libraries <https://github.com/PySysLink>`_
     - C++, Python
     - The blocks. `PySysLinkBaseBundle <https://github.com/PySysLink/PySysLinkBaseBundle>`_ builds and installs all of them with the engine.

They only share files, whose formats are in :doc:`model_format`. Because of this, each one can be used, tested or replaced without the other ones.

Editor
------

The extension has two processes. The one of VS Code opens and saves the files, and runs the simulations in a terminal. The one of the web view draws the
diagram and the windows of the properties.

The extension starts a Python process with the toolkit, in the environment that is selected in VS Code, and keeps it running. The editor asks it for the
palette, the drawing of each block, the types of the ports, the result of the expressions and the plots of the scopes. So a new block does not need
changes in the editor.

Toolkit
-------

``pysyslink run`` and the button of the editor do the same. The model is compiled in these steps:

1. Read the model and its :ref:`configuration files <model-files>`.
2. Load the block libraries, from the ``.pslkblp.yaml`` files of the plugin folders.
3. Run the initialization script, and evaluate the properties with its variables.
4. Replace the submodels and the subsystems with their content, and the *goto* and *from* blocks with links.
5. Propagate the types of the inherited ports, and check that the connected ports have the same type.
6. Compile each block. The Python class of its library returns one or more low level blocks, and the links between them.
7. Write the compiled model and the options of the simulation, and start the engine.

The low level blocks, whose libraries start with ``core_`` in the editor, are written as they are in the step 6.

Engine
------

The engine loads the plugins of ``PluginDirs`` and creates the blocks. Each plugin, or *BlockTypeSupport*, registers the values of ``BlockType``
that it executes:

.. list-table::
   :header-rows: 1
   :widths: 40 60

   * - Plugin
     - Blocks
   * - ``BlockTypeSupportsBasicCpp``
     - Libraries of C++ blocks, such as the basic ones
   * - ``BlockTypeSupportsBasicPython``
     - Code of the :block:`PythonFileBlock` and :block:`PythonBlockEmbedded` blocks
   * - ``BlockTypeSupportsSharedLibrary``
     - Shared libraries with a C interface, and the code of the :block:`CppBlockEmbedded`, :block:`CMakeBlock` and Julia blocks
   * - ``BlockTypeSupportsFMU``
     - FMU files
   * - ``BlockTypeSupportsNgspice``
     - SPICE circuits
   * - ``BlockTypeSupportsGHDL``
     - VHDL designs
   * - ``BlockTypeSupportsBasicCommunication``
     - OPC UA servers

Before the simulation, the engine resolves the inherited sample times, as described in :doc:`time`, and sorts the blocks. A block is calculated after the
ones that are connected to its inputs with *direct feedthrough*, which are the ones that change its output in the same instant. If there is no possible
order, there is an :ref:`algebraic loop <algebraic-loops>`.

Then it advances from one instant to the next one. In each one of them:

1. The outputs of the active blocks are calculated, in order: the continuous ones, and the discrete ones that have a sample in that instant.
2. The states of those blocks are updated, when all the inputs have their final value.
3. The results are saved.

Between two instants, each solver integrates the states of its group of continuous blocks. For it, the outputs are also calculated in *minor steps*, that
are not saved. If a block has an event in the step, such as a saturation that starts, the step is made shorter to finish in it. The
:doc:`solvers <continuous_solvers>` are independent of the blocks.
