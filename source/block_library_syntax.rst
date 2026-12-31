Block Library Syntax
====================

The files ``.pslkblp.yaml`` describe the blocks for the editor and the toolkit: their properties, their ports, and how they are drawn. :doc:`creating_blocks`
explains how to use them. This one has a block with a variable number of inputs, and it is the example of the next sections:

.. literalinclude:: code/variable_ports.pslkblp.yaml
    :language: yaml

Libraries
---------

These are the keys of the file:

``pluginName``
    Name of the plugin, for the messages.

``pluginType``
    ``highLevelBlockLibrary`` if the blocks are compiled by a Python class, or ``coreBlockLibrary`` if they are blocks of the engine.

``blockType``
    In a ``coreBlockLibrary``, the name of the plugin of the engine that executes the blocks, such as ``BasicCpp``. In the other ones, ``high_level``.

``metadata``
    In a ``highLevelBlockLibrary``, ``pythonFilename`` is the path of the file with the class, relative to this one.

``commonBlocks``
    Optional. Definitions that are shared by several blocks, as described in `Common Definitions`_.

``blockLibraries``
    List of libraries. Each one has a ``name``, and the list of its blocks in ``blockTypes``. The editor adds ``core_`` to the name if it is a
    ``coreBlockLibrary``.

Blocks
------

Each block has these keys. Only the name and the number of ports are required:

``name``
    Name of the block. It is also its label when it is added to a model.

``description``
    Text of the properties window and the palette, with one paragraph at most.

``configurationValues``
    List of `Properties`_.

``inputPortNumber``, ``outputPortNumber``, ``inputPortTypes``, ``outputPortTypes``, ``inputPortLabels``, ``outputPortLabels``
    The `Ports`_.

``blockShape``, ``blockWidth``, ``blockHeight``, ``blockText``, ``blockTextExpression``
    The `Appearance`_.

``commonBlock``
    Name of the common definition that it uses.

``metadata``
    Optional. ``category`` is the name of a category, that is only informative. The palette is organized in
    :ref:`its own file <block-palette>`.

.. _block-properties:

Properties
----------

``name``
    Name of the property. It is the one that is used in the expressions, and in the code of the block.

``type``
    One of the types of the next table.

``defaultValue``
    Value in the new blocks, and in the ones that were created before the property existed.

``label``, ``description``
    Text that is shown instead of the name, and help of the property.

``unit``
    Unit that is shown next to the value. It is only a text.

``min``, ``max``
    Limits of a number, or of all the values of a list. The result of the expressions is also checked.

``options``
    Values of an ``enum``. Each one is a text, or a ``label`` and a ``value`` to show a different text.

``filters``
    Extensions of a ``file``, such as ``{FMU files: [fmu]}``.

``language``
    Language of a ``code``, such as ``python`` or ``cpp``.

``readonly``
    With ``true``, the value can not be edited.

``visibleWhen``
    Values that other properties must have to show this one, such as ``{TimeDomain: discrete}``. A list accepts any of its values, and if there are
    several properties all of them must match. A hidden property keeps its value.

These are the types:

.. list-table::
   :header-rows: 1
   :widths: 38 62

   * - Type
     - Value
   * - ``bool``, ``int``, ``double``, ``complex_double``
     - A number or an expression. ``float`` is the same as ``double`` in the editor
   * - ``double[]``, ``int[]``, ``bool[]``, ``string[]``...
     - A list
   * - ``vector<double>``, ``matrix<double>``...
     - A vector, or a matrix as a list of rows
   * - ``string``, ``multiline``
     - A text of one or several lines
   * - ``enum``
     - One of the ``options``
   * - ``file``, ``directory``
     - A path, relative to the model. It is selected in a dialog
   * - ``color``
     - A color, such as ``"#336699"``
   * - ``code``
     - A code editor. Its content is never evaluated as an expression

The type can also be the name of another property. With ``type: DataType``, the value has the type that is selected in ``DataType``, and with
``type: DataType[]`` it is a list of them.

Ports
-----

``inputPortNumber`` and ``outputPortNumber`` are a number, or an `expression <Expressions_>`_ with the properties.

Types
~~~~~

``inputPortTypes`` and ``outputPortTypes`` have the type of each port. The keys select the ports, that are numbered from 0:

.. list-table::
   :header-rows: 1
   :widths: 24 76

   * - Key
     - Ports
   * - ``0``, ``1``...
     - One port
   * - ``0-3``, ``1-len(Gains)``
     - A range, with the last one included. The limits can be expressions
   * - ``all``
     - All of them, except for the ones that are selected by the previous keys
   * - ``by_configuration``
     - All of them, from a property with a list of types, whose name is in ``configuration_value``
   * - ``others``
     - The ones that are not selected by any other key

And these are the keys of a type:

``signal_value_type``
    The :doc:`type of the signal <signals_and_ports>`, or the name of a property that has it, such as ``DataType``.

``signal_value_type_expression``
    An expression that gives the type, instead of the previous one. For example, ``"'double' if Single else DataType"``.

``port_category``
    ``FullySupportedSignalValue``, which is the default one, or ``Inherited`` to get the type from the connected ports. It can also be the name of a
    property.

``supported_port_types_for_inheritance``
    List of the types that an inherited port accepts. ``[FullySupportedSignalValueType.Any]`` accepts all of them.

``inheritance_group``
    The inherited ports with the same number have the same type. **Default:** ``0``, so all the ports of the block have the same one.

The properties ``DataTypeCategory`` and ``DataType`` of the example are used in this way in all the blocks of the palette. When the type is inherited,
``_compile_block`` receives the final one in ``DataType``.

Labels
~~~~~~

``inputPortLabels`` and ``outputPortLabels`` have the texts that are drawn next to the ports. They are a list in ``labels``, or an expression in
``generator`` that returns it. This expression also has the variable ``PortCount``, with the number of ports. A port without a label has ``null``, or
``None`` in the expression.

.. code-block:: yaml

    outputPortLabels:
      labels: [speed, current]

Appearance
----------

``blockShape``
    ``square``, ``triangle``, ``circle`` or ``tag``, which is a square with a pointed side. **Default:** ``square``

``blockWidth``, ``blockHeight``
    Size of the new blocks, in pixels. **Default:** ``140`` and ``60``

``blockText``
    Text inside of the block. It can have LaTeX equations between ``$``. **Default:** the name of the block

``blockTextExpression``
    Expression that returns the text, to show the value of the properties. For example, ``"'K = ' + str(Gain)"``.

Expressions
-----------

The expressions of these files are calculated each time that a property is edited, so they only have a small part of Python:

* the properties of the block, by their name;
* numbers, texts, lists, list comprehensions and f-strings;
* the operators ``+``, ``-``, ``*``, ``/`` and ``%``, the comparisons, ``in``, ``and``, ``or``, ``not`` and ``if ... else``;
* the functions ``len``, ``max``, ``min``, ``abs``, ``int``, ``range`` and ``str``.

.. warning::
    ``/`` is an integer division, as these expressions are mostly used for the number of ports. ``5 / 2`` is 2.

If an expression has a comma, a colon or quotes, write all of it between quotes, so that it is a text of YAML.

Common Definitions
------------------

Each item of ``commonBlocks`` has the same keys as a block. The blocks with its name in ``commonBlock`` get its properties, the types of its ports and
its appearance, and they can add more or replace them. The number of ports and their labels are not inherited.

.. _submodel-mask:

Mask of a Submodel
------------------

The mask of a :ref:`submodel <submodels>` has the keys ``configurationValues``, ``blockText``, ``blockTextExpression``, ``blockShape``, ``blockWidth`` and
``blockHeight``, with the same syntax. The ports are the ones that are drawn in the submodel.

.. code-block:: yaml

    blockText: PI
    configurationValues:
      - {name: Kp, type: double, defaultValue: 1.0, label: Proportional gain}
      - {name: Ti, type: double, defaultValue: 0.5, unit: s, min: 0}
