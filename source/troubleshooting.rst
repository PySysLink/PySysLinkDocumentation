Problems and Log Messages
=========================

Where to Look
-------------

* The messages of a simulation are in its terminal, **PySysLink Simulation**.
* The error of a block is in its properties window.
* The messages of the editor are in the output channel **PySysLink**: select **View**, **Output**, and the name of the channel.

Each message has its time, its level, and the part of PySysLink where it comes from. A block is described with its name, its type and its
identifier:

.. code-block:: text

    00:28:31.055 ERROR [toolkit/compile] Compilation failed: Error in block 'speed' (Gain, id 5ogS...): ...

When a simulation fails, the first error is usually the cause of the others. ``PySysLinkBase ended with exit code 1`` only says that the
simulation did not finish.

The Editor
----------

The palette is empty, or the blocks are not drawn
    The editor needs the toolkit. Select the Python interpreter where ``pysyslink-toolkit`` is installed, with ``Ctrl+Shift+P`` and
    ``Python: Select Interpreter``, and click on the refresh button of the palette.

The palette only has a few blocks
    The simulation engine is not found, so the toolkit only has its own blocks. Check that ``PySysLinkBase --help`` works in a terminal,
    and the ``plugin_paths`` of the :ref:`toolkit configuration <toolkit-configuration>`, if the model has one.

The file is opened as text
    Right click on it, and select **Open With...** and **PySysLink Editor**.

Compilation
-----------

``name 'k' is not defined``
    A property uses a variable that is not in the initialization script. Check its name, and that the script is the one shown on the top controls.

``Initialization script ... load failed``
    The script has an error, which is at the end of the message. Run the script with Python to have more details.

``Incompatible port types``
    A link connects ports of different types. Change the ``DataType`` of one of the blocks, or add a :block:`TypeConversion` block. See
    :doc:`signals_and_ports`.

``The input port 0 of block ... has nothing connected, so its type is not known``
    Connect the port, or choose the type of the block instead of ``Inherited``.

``needs a goto block with the tag ... in the same system``
    The tags of the :block:`from` and :block:`goto` blocks must be the same, and both blocks must be in the same subsystem.

``No plugin could compile block ...``
    The library of the block is not installed, or it is in a folder that is not in the :ref:`toolkit configuration <toolkit-configuration>`.

Simulation
----------

``The simulation engine is not installed``
    The command ``PySysLinkBase`` is not found. Install the engine, as described in :doc:`installation`. If it is in a folder of your own, add
    its folder ``bin`` to the ``PATH`` of the terminal.

``Block ... has nothing connected to the input port 1``, and ``Sample time propagation failed``
    The first message has the block with a free input. Connect it, for example to a :block:`Constant`, or remove the input.

``Block ... inherits its sample time``
    The block can not work with the sample time of the connected ones. It is usually a :block:`Delay` after a continuous or a constant block: set
    its ``SampleTime``.

``Algebraic loop found``
    The blocks of the message depend on each other at the same instant. See :ref:`algebraic-loops`.

``Block ..., that is continuous, is connected directly to block ..., that is discrete``
    It is only a warning. Add the block that the message proposes to remove it, as described in :doc:`time`.

``Block ..., that is in the ContinuousSampleTimeGroup 1, is connected directly to block ..., that is in the 2``
    The blocks have different solvers. Give them the same group, or exchange the signal with a fixed period, as described in :ref:`several-solvers`.

``The matrices do not have the same size``
    Check the dimensions of the signals that arrive to the block, and of its properties.

The simulation does not advance
    The steps of the solver are too small. See how to choose another one in :doc:`simulation`. The topic ``solver`` of the log, described below,
    shows the duration of each step.

Results
-------

The scope does not have a plot, or it does not change
    Check that the last simulation did not fail. The results are the ones of the last simulation that finished.

The plot has corners, or very few points
    The solver uses long steps. Set ``MaximumTimeStep``, as described in :doc:`time`.

A short pulse is ignored
    It is shorter than the steps of the solver. Set ``MaximumTimeStep`` with a value shorter than the pulse.

Plugins
-------

``The plugin ... could not be loaded, its blocks are not available``
    It is a warning, and the simulation continues without that plugin. The end of the message has the library that is missing. If the model uses its
    blocks, install the :ref:`optional packages <optional-packages>`.

``The plugin ... was built for an older version of PySysLinkBase``
    Install the last version of the engine. If the plugin is not part of it, build it again.

``The FMU blocks need the Python package fmpy``
    Install it in the environment of the toolkit, with ``pip install fmpy``. In version 0.4.0 this warning is shown also in the models without
    FMU blocks, and it does not affect them.

.. _log-messages:

More Messages
-------------

By default, only the errors and the warnings are shown. The setting ``pysyslink.log.level`` of VS Code changes it, for the editor and the
simulations:

.. list-table::
    :header-rows: 1
    :widths: 25 75

    * - Level
      - Messages
    * - ``silent``
      - None
    * - ``error``
      - Only the errors
    * - ``warning``
      - Errors and warnings
    * - ``verbose``
      - Also the ones of the topics in ``pysyslink.log.topics``
    * - ``extra-verbose``
      - All of them

The topics are the names between brackets, such as ``engine/solver``. It is also possible to write only the first part, ``engine``, for all its
topics. This command shows the list:

.. code-block:: bash

    pysyslink --list-log-topics

In a terminal, the options of the command do the same:

.. code-block:: bash

    pysyslink run --verbose solver,events model.pslk

    pysyslink run --extra-verbose model.pslk 2> log.txt

Reporting a Problem
-------------------

Write an issue in the repository of the part that fails: the `editor <https://github.com/PySysLink/PySysLinkEditor/issues>`_, the
`toolkit <https://github.com/PySysLink/PySysLinkToolkit/issues>`_ or the `engine <https://github.com/PySysLink/PySysLinkBase/issues>`_. Include
the versions, the messages with ``--extra-verbose``, and the smallest model that has the problem.
