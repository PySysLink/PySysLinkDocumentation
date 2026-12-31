Model Format
============

The models are JSON files, that can be read, compared and saved in a version control system, and that other programs can create. This page describes
their content, and the format of the compiled model.

.. _pslk-format:

Models
------

This is a complete ``.pslk`` file, with a constant connected to a scope. It can be simulated, or opened with the editor:

.. literalinclude:: code/minimal_model.pslk
    :language: json

These are the keys of the file:

:version: A counter, that the editor increases with each change of the file.
:blocks: List of blocks.
:links: List of links.
:subsystems: List of subsystems.
:simulation_configuration: Optional. Path of the simulation options.
:initialization_python_script_path: Optional. Path of the initialization script.
:toolkit_configuration_path: Optional. Path of the toolkit configuration.

The paths are relative to the file of the model. Without them, the files with the reserved names are used, as described in :ref:`model-files`.

Blocks
~~~~~~

:id: Unique identifier. The editor uses 32 random letters and numbers, but it can be any text.
:label: Name of the block.
:blockLibrary, blockType: The type of the block, such as ``composed_blocks`` and ``PID``. The names of the libraries of low level blocks start with ``core_``.
:x, y: Position of its upper left corner, in pixels.
:rotation: 0, 90, 180 or 270 degrees.
:inputPorts, outputPorts: Number of ports.
:inputPortTypes, outputPortTypes: Type of each port.
:properties: The properties, by name. The ones that are missing have their default value.
:blockRenderInformation: Optional. How the block is drawn, calculated by the toolkit. ``width`` and ``height`` are its size, if it was changed.

Each property has a ``type`` and a ``value``, that is an expression if it is a text and the type is numeric. The editor also saves ``metadata``, with the
other data of the :ref:`definition of the property <block-properties>`.

The type of a port has these keys:

:port_category: ``FullySupportedSignalValue`` for a port with a known type, or ``Inherited``.
:signal_value_type: The type of the signal, such as ``double`` or ``matrix<double>``.
:inheritance_group: The inherited ports of a block with the same number have the same type.
:supported_port_types_for_inheritance: Types that an inherited port accepts.

The number of ports and their types depend on the properties, and the editor updates them. A program that writes a model has to give the correct ones.

Links
~~~~~

A link goes from an output to one or more inputs, and it is a tree of horizontal and vertical segments:

:id: Unique identifier.
:name, namePosition: Optional. The name of the signal, and where it is drawn.
:sourceId, sourcePort: Block and output where it starts. The ports are numbered from 0.
:sourceX, sourceY: Position of the start.
:segmentNode: The first segment. Each one has an ``id``, its ``orientation`` (``Horizontal`` or ``Vertical``), its position in the other axis in ``xOrY``,
    and the list of the segments that start on it in ``children``.
:targetNodes: The ends of the link. The key is the identifier of the last segment, and the value has the block and the input in ``targetId`` and
    ``port``, and its position in ``x`` and ``y``.

Only the identifiers and the ports change the simulation.

Subsystems
~~~~~~~~~~

A subsystem has an ``id``, a ``label``, a position and ports like a block. Its content is in ``jsonData``, with its own ``blocks``, ``links`` and
``subsystems``. The blocks ``input_port`` and ``output_port`` of ``subsystems_library`` are its ports, with their number in the property ``PortIndex``.

.. _spslk-format:

Submodels
---------

A ``.spslk`` file has ``version``, ``blocks``, ``links`` and ``subsystems``, like a model, and two texts instead of the paths:

:mask: The parameters and the look of the block, in YAML, with the syntax of :ref:`submodel-mask`.
:initialization_script: Python code that calculates more variables.

.. _low-level-format:

Compiled Models
---------------

The file ``<model>_low_level_system.yaml`` only has blocks of the engine, with the final values of their properties. This is the previous model, with
``k = 1`` in its initialization script:

.. code-block:: yaml

    Blocks:
    - DataTypeCategory[string]: FullySupportedSignalValue
      DataType[string]: double
      Value[double]: 2.0
      Id[string]: constant
      Name[string]: Constant
      BlockType[string]: BasicCpp
      BlockClass[string]: BasicBlocks/Constant
      InputPortNumber[int]: 0
      InputPortTypes[vector<string>]: []
      OutputPortNumber[int]: 1
      OutputPortTypes[vector<string>]:
      - FullySupportedSignalValue.double
    - Id[string]: scope
      Name[string]: Scope Result Display 1
      BlockType[string]: BasicCpp
      BlockClass[string]: BasicBlocks/Display
      InputPortNumber[int]: 1
      InputPortTypes[vector<string>]:
      - FullySupportedSignalValue.double
      OutputPortNumber[int]: 0
      OutputPortTypes[vector<string>]: []
    Links:
    - Id[string]: link_segment
      Name[string]: link_segment
      SourceBlockId[string]: constant
      SourcePortIdx[int]: 0
      DestinationBlockId[string]: scope
      DestinationPortIdx[int]: 0

The type of each value is in its name, between brackets. ``BlockType`` selects the plugin that executes the block, and ``BlockClass`` the block of that
plugin. A link only has one destination, so the ones with branches are divided.

This file is written again in each compilation, so it should not be edited nor added to the version control.
