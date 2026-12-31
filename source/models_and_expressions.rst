Models and Expressions
======================

A model is a ``.pslk`` file with the diagram: its blocks, the values of their properties, and the links between them. This page describes the
other files that a model can use, and how to write values that depend on variables.

.. _model-files:

Files of a Model
----------------

A model can be simulated without any other file. There are three optional ones:

.. list-table::
    :header-rows: 1
    :widths: 25 30 45

    * - File
      - Name
      - Without it
    * - Simulation options
      - ``simulation_options.yaml``
      - The simulation takes 10 seconds, with the default solver
    * - Initialization script
      - ``init_script.py``
      - The properties can not use variables
    * - Toolkit configuration
      - ``toolkit_config.yaml``
      - The installed blocks, and the default palette

The files with these names are used by all the models of their folder. To use another one, select it with the button next to its name on the top
controls of the editor. The selected file has priority, and its path is saved in the model, relative to it. The button with a cross stops using
it.

The paths that are written in a block, such as the one of a table or a netlist, are also relative to the folder of the model. In this way, a
folder with a model can be moved or shared with all its files.

The simulation creates other two files in the same folder, that do not need to be saved with the model, since they are written again each time:
the compiled model, ``<model>_low_level_system.yaml``, and the results, ``<model>_simulation_output.json``. Some blocks with external code also
create a ``build`` folder.

.. _initialization-script:

Initialization Script
---------------------

It is a Python file, that is executed each time the model is compiled or drawn. All its variables can be used in the properties of the blocks:

.. code-block:: python

    import numpy as np

    # Mass, damping and stiffness
    m = 2.0
    c = 0.4
    k = 8.0

    natural_frequency = np.sqrt(k / m)

The script can import other modules, read files or design a controller. As it is executed often, long calculations make the editor slower. Save
their results in a file, and read it from the script.

The diagram is updated when the script is saved.

.. _expressions:

Expressions
-----------

The numeric properties accept any Python expression, in the scalars and in the items of the lists and matrices:

.. image:: _static/media/user_guide/expressions.png
    :alt: Matrices of a StateSpace block with the variables of the script
    :width: 80%

These names are always available, besides the ones of the initialization script. If a variable of the script has the same name, it replaces them:

* ``np`` and ``math``, the modules NumPy and math;
* ``pi``, ``inf`` and ``nan``;
* ``sin``, ``cos``, ``tan``, ``asin``, ``acos``, ``atan``, ``atan2``, ``sinh``, ``cosh``, ``tanh``, ``sqrt``, ``exp``, ``log``, ``log10``,
  ``floor`` and ``ceil``.

The matrices are written as a list of rows, ``[[1, 0], [0, 1]]``, or with NumPy, ``np.eye(2)``. The powers use the syntax of Python, ``x**2``.

.. note::
    The expressions are evaluated once, when the model is compiled. They are not updated during the simulation. A value that changes with time has
    to be a signal of the model.

Expressions in Texts
~~~~~~~~~~~~~~~~~~~~

In the texts, the paths and the options, the expression is written between ``${`` and ``}``, to distinguish it from the rest of the text. For
example, ``measurements/${motor}_${2 * n}.csv``. To write the text ``${``, use ``$${``. The code of a block is never changed: it receives the
variables with its ``Parameters`` property.

Errors
~~~~~~

If an expression can not be evaluated, the block shows it as it is written, and the properties window has the error:

.. image:: _static/media/user_guide/expression_error.png
    :alt: Error of a Gain block with a variable that is not defined
    :width: 80%

The same error stops the compilation when the model is simulated. Until it is fixed, a block whose number of ports depends on the expression keeps
the ports that it had, with their links.

.. _toolkit-configuration:

Toolkit Configuration
---------------------

This file is only needed to use blocks of other libraries, or to organize the palette in another way:

.. code-block:: yaml

    plugin_paths:
      - /usr/lib/pysyslink_plugins
      - ./my_plugins

    block_palette_path: ./my_block_palette.yaml

The paths are relative to the file. ``plugin_paths`` replaces the default folder, which is the one of the installed blocks, so it has to be added
to keep them. Its path is ``/usr/lib/pysyslink_plugins`` with the packages of the releases, and ``/usr/local/lib/pysyslink_plugins`` if the engine was built
from its sources. All its values, and the format of the palette, are described in :doc:`toolkit_configuration`.
