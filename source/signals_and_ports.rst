Signals and Ports
=================

The links carry signals from the output ports of the blocks to the input ports. Each signal has a type, that is checked when the model is
compiled, and it can have a name.

Types
-----

.. list-table::
    :header-rows: 1
    :widths: 35 65

    * - Type
      - Value
    * - ``double``
      - Real number. It is the default type of most of the blocks
    * - ``int``
      - Integer number
    * - ``bool``
      - ``true`` or ``false``, for the logic signals
    * - ``complex_double``
      - Complex number
    * - ``string``
      - Text
    * - ``matrix<double>``, ``matrix<int>``, ``matrix<bool>``, ``matrix<complex_double>``
      - Matrix of any of the types above, except texts

A port has only one type, and both ends of a link must have the same one. Place the pointer over a port to see its number, its name and its type.

There are no automatic conversions. To connect two ports with different types, add a :block:`TypeConversion` block between them.

Choosing the Type of a Block
~~~~~~~~~~~~~~~~~~~~~~~~~~~~

The blocks that work with several types have two properties:

:DataTypeCategory:
    With ``FullySupportedSignalValue``, the type is the one of ``DataType``. With ``Inherited``, it is the type of the signals that are connected
    to the block.

:DataType:
    The type of the ports. The values of the block, such as the gain of :block:`Gain`, have the same type.

The inherited types are resolved when the model is compiled, following the links. Some block of the chain must have a type of its own.

Matrices
--------

A group of signals is a matrix with one column. For example, the states of a :block:`StateSpace` block are a matrix of ``n`` rows and one
column. These blocks build and divide matrices:

* :block:`PackMatrix` joins scalar signals in a matrix, and :block:`UnpackMatrix` gets all its elements.
* :block:`Selector` gets some elements of a matrix.
* :block:`Concatenate` joins several matrices.

The dimensions are not part of the type, so they are only checked during the simulation. The :block:`Gain` and :block:`Product` blocks can
multiply matrices or their elements, depending on a property.

.. _signal-names:

Names
-----

Double click on a link to give a name to its signal. Drag the name to move it to other places next to the link. The name can have LaTeX
equations between ``$``, such as ``$\dot{x}$``.

The names do not change the simulation. They are used in the legends of the scopes. If the link of an input does not have a name, the
legend shows the one of the block where the signal comes from.

.. note::
    The interactive plots show the equations as they are written. To draw them, set ``PlotFormat`` to ``static`` in the :block:`scope`.

Goto and From Blocks
--------------------

The long links that cross a diagram can be replaced with a :block:`goto` and a :block:`from` block with the same tag. The signal that
arrives to the ``goto`` block is the output of all the ``from`` blocks with its tag. They must be in the same system, since each
subsystem has its own tags.
