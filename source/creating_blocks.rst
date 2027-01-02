Creating Blocks
===============

There are several ways to add a block. Use the first one of this table that is enough:

.. list-table::
   :header-rows: 1
   :widths: 27 48 25

   * - Way
     - When
     - Description
   * - Submodel
     - The block can be drawn with the blocks that exist
     - :ref:`submodels`
   * - Python, C++ or Julia code in the model
     - The code is only for some models
     - :doc:`external_code`
   * - Python block library
     - The block is a combination of other blocks, that depends on its properties
     - `Python Block Library`_
   * - C++ block library
     - The block has a new behavior, and has to be fast
     - `C++ Block Library`_
   * - Block type
     - The engine has to execute blocks of another language or program
     - `New Block Type`_

The last three ones are described in this page. In all of them, a file with the extension ``.pslkblp.yaml`` describes the block for the editor: its
properties, its ports and how it is drawn. Its syntax is in :doc:`block_library_syntax`.

.. note::
    The code of this page is available in `custom_blocks <https://github.com/PySysLink/PySysLinkExamples/tree/main/custom_blocks>`_.

Python Block Library
--------------------

A high level block does not exist in the simulation. When the model is compiled, a Python class replaces it with low level blocks. These blocks are
simulated in C++, so the result is as fast as if they were drawn.

In this example, a first order system is made with an adder and an integrator:

.. math::

    \dot{y} = \frac{K u - y}{T}

The library has two files in the same folder. The first one, ``first_order.pslkblp.yaml``, describes the block:

.. literalinclude:: code/custom_blocks/python_blocks/first_order.pslkblp.yaml
    :language: yaml

The second one, ``first_order.py``, compiles it:

.. literalinclude:: code/custom_blocks/python_blocks/first_order.py
    :language: python

``_compile_block`` receives the block with its properties already evaluated. ``BlockComposition`` creates the low level blocks and the links between
them:

``composition.inputs``
    List with the inputs of the block.

``composition.add(name, block_class, inputs, configuration)``
    Add a low level block, and return its output. Each value of the configuration has its type. The inputs are the ones of the block or the outputs of
    other blocks. In a loop there is one that does not exist yet, so its type is given instead, ``"double"`` in the example. The output has the
    type of the first input, or the one of the optional argument ``output_type``.

``composition.connect(source, destination, port)``
    Connect an output to an input of another block. It closes the loops.

``composition.set_output(port, signal)``
    Select the signal of an output of the block.

``composition.build()``
    Return the result.

The low level blocks are the ones of the libraries that start with ``core_`` in the :doc:`block library <block_library_reference>`. Their ports and their
properties are in their pages, such as the one of :block:`Integrator`. In the block class, the library is written without ``core_``.

.. note::
    ``ContinuousSampleTimeGroup`` is the number of the solver. The blocks of the palette use the group 1, and the engine uses the group 0 if a
    continuous block does not have the property. So give it to all the continuous blocks, or they can not be connected to the other ones.

Using the Library
~~~~~~~~~~~~~~~~~

Add the folder to the :doc:`toolkit configuration <toolkit_configuration>` of the model:

.. literalinclude:: code/custom_blocks/toolkit_config.yaml
    :language: yaml

After refreshing the palette, the block is in *Uncategorized*, or in the category of your own :ref:`palette <block-palette>`. Double click on it to
see its properties:

.. image:: _static/media/custom_blocks/first_order_diagram.png
    :alt: Model with a step, the FirstOrder block and a scope

With a gain of 2 and a time constant of 0.5 s, the output reaches 63% of its final value half a second after the step:

.. image:: _static/media/custom_blocks/first_order_plot.png
    :alt: Response of the first order system to the step
    :width: 80%

To find an error in the class, run ``pysyslink compile`` with the model. Its messages can be shown with
``pysyslink_toolkit.logs.get_logger("compile").debug(...)`` and the option ``--verbose compile``. The compiled model has the
low level blocks, as described in :ref:`low-level-format`.

Other Methods
~~~~~~~~~~~~~

The class can also have these methods, that are optional:

``_get_block_render_information(self, high_level_block, pslk_path)``
    How the block is drawn, when the syntax of the YAML file is not enough. For example, the ports of a block that depend on the content of a file.
    Call the method of ``BlockLibraryPlugin`` first, and change its result.

``_get_block_html(self, high_level_block, pslk_path)``
    HTML that is shown in the properties window, like the plots of the scopes. The text and the tables already have the colors of the editor. For the
    images, ``high_level_block.theme`` is ``light`` or ``dark``.

C++ Block Library
-----------------

The engine loads the libraries of C++ blocks with ``BlockTypeSupportsBasicCpp``. In this example, a block gives the highest value of its input since
the start of the simulation. It has four files.

``PeakHold.h`` has the block:

.. literalinclude:: code/custom_blocks/cpp_blocks/PeakHold.h
    :language: cpp

The properties are read with ``TryGetConfigurationValue``, with their type. The last argument of ``SimulationBlockCpp`` is the *direct feedthrough*:
``true`` if the output in an instant depends on the input in the same instant. With ``false``, the block can be in a loop.

These methods can be written for a block:

.. list-table::
   :header-rows: 1
   :widths: 36 64

   * - Method
     - Description
   * - ``ComputeOutputsOfCppBlock``
     - Return the outputs. The solver calls it several times for each instant, so it must not change the block.
   * - ``UpdateStatesOfCppBlock``
     - Optional. Update the internal values of the block. It is called once for each instant, with the final value of the inputs.
   * - ``GetEvents``
     - Optional. Return the instants when the block changes suddenly, that depend on its inputs, such as a zero crossing.
   * - ``GetKnownEvents``
     - Optional. Return the ones that are known at the start, such as the one of a step.

The blocks with continuous states, that are integrated by the solver, inherit from ``SimulationBlockCppWithContinuousStates``. They also need
``GetContinuousStates``, ``SetContinuousStates`` and ``GetContinuousStateDerivativesOfCppBlock``. ``Integrator.h``, of the
`basic blocks <https://github.com/PySysLink/BlockLibrariesBasicBlocksBasicCpp/tree/main/src>`_, is a short example. The other ones of that library are
examples of discrete blocks, events, or blocks with several data types.

``RegisterBlocks.cpp`` creates the blocks of the library, from the name that the model has in ``BlockClass``:

.. literalinclude:: code/custom_blocks/cpp_blocks/RegisterBlocks.cpp
    :language: cpp

``my_cpp_blocks.pslkblp.yaml`` describes the block for the editor. The type of the plugin is ``coreBlockLibrary``, so it does not need a Python class,
and ``blockType`` is the plugin of the engine:

.. literalinclude:: code/custom_blocks/cpp_blocks/my_cpp_blocks.pslkblp.yaml
    :language: yaml

``CMakeLists.txt`` builds the library and installs it in the folder of the engine:

.. literalinclude:: code/custom_blocks/cpp_blocks/CMakeLists.txt
    :language: cmake

It needs the engine, a C++ compiler, CMake, and the development packages of Eigen and fmt. In Fedora they are ``gcc-c++``, ``cmake``, ``eigen3-devel`` and
``fmt-devel``, and in Ubuntu ``g++``, ``cmake``, ``libeigen3-dev`` and ``libfmt-dev``. From the folder of the example:

.. code-block:: bash

    cmake -S cpp_blocks -B build
    cmake --build build
    sudo cmake --install build

The library is loaded in the next simulation, and the block is in the palette after refreshing it. This model measures the overshoot of a second order
system:

.. image:: _static/media/custom_blocks/peak_hold_diagram.png
    :alt: Model with a second order system and the PeakHold block

.. image:: _static/media/custom_blocks/peak_hold_plot.png
    :alt: The output of PeakHold keeps the highest value of the signal
    :width: 80%

.. note::
    To develop a library without installing it in the system, extract the ``.tar.gz`` package of the engine in a folder of your user, and write its
    ``bin`` folder first in the ``PATH``. CMake, the toolkit and the engine use the installation of the ``PATH``, so ``sudo`` is not needed.

.. warning::
    All the libraries are loaded together in the engine. If two of them have a class with the same name, one is used instead of the other and the
    simulation ends with an error of memory. Write the classes of each library in its own namespace, as in the example.

The library has to be built again for each new version of the engine, as the classes that it uses may have changed.

New Block Type
--------------

A block type teaches the engine to execute blocks of another kind, for example the ones of another language. It is a library that registers a factory,
which receives all the properties of the block and creates it. ``Plugin.cpp`` is the smallest one:

.. literalinclude:: code/custom_blocks/block_type/Plugin.cpp
    :language: cpp

``my_language.pslkblp.yaml`` describes its blocks for the editor. All the ones with this ``blockType`` are created by the factory:

.. literalinclude:: code/custom_blocks/block_type/my_language.pslkblp.yaml
    :language: yaml

``CMakeLists.txt`` is similar to the one of the previous section. The name of the library starts with ``BlockTypeSupports``, and it is installed in a
folder inside of ``lib/pysyslink_plugins/block_type_supports``:

.. literalinclude:: code/custom_blocks/block_type/CMakeLists.txt
    :language: cmake

.. note::
    With the packages of the releases, a block type has to be built with the version 9.1.0 of fmt, which is the one of the engine. With another one, the
    engine shows an ``undefined symbol: fmt::v9`` warning when it loads the plugin. If the engine is
    :ref:`built from its sources <build-engine>`, use the same version for both. This does not affect the libraries of C++ blocks.

``pluginConfiguration`` has the values of ``PluginConfiguration`` of the :doc:`simulation options <simulation_options>`.

The class of the block implements ``ISimulationBlock``, or ``ISimulationBlockWithContinuousStates``, that are described in the
:doc:`C++ API <api/library_root>`. The messages of ``PSL_LOG_DEBUG`` are shown with ``--verbose plugin/my-language``.

`BlockTypeSupportsSharedLibrary <https://github.com/PySysLink/BlockTypeSupportsSharedLibrary>`_ is a complete example, with events, continuous states, and
the description of the blocks for the editor.
