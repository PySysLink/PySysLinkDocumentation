Architecture
============

PySysLink separates model editing, model compilation, and simulation execution.
Each stage owns a different representation of the system.

The model lifecycle
-------------------

.. code-block:: text

    VS Code editor
          |
          |  .pslk JSON: blocks, links, properties, layout
          v
    PySysLinkToolkit
          |
          |  validation, type propagation, compilation, link resolution
          v
    Low-level YAML
          |
          |  runtime blocks, runtime links, simulation configuration
          v
    PySysLinkBase
          |
          |  plugin loading and simulation
          v
    JSON or HDF5 output
          |
          v
    Editor displays and external analysis

The current editor example in ``editor/.debug_root/exampleFile`` follows this
path. It contains constants, continuous state-space blocks, matrix packing and
unpacking, and display blocks. The generated low-level model contains explicit
runtime block names and link indexes that the engine can execute.

Model editing
-------------

The VS Code extension owns the high-level ``.pslk`` representation. It stores
the model's block layout, labels, port declarations, signal types, properties,
links, and references to configuration files. The editor also uses Toolkit
metadata to populate the block palette and render blocks.

The model is intended to be edited at this level. Generated low-level YAML and
simulation output are derived files.

Compilation
-----------

PySysLinkToolkit prepares a model for the runtime. Depending on the model, it:

* loads high-level block plugins;
* executes the initialization Python script, when configured;
* resolves parameter expressions using the captured script environment;
* flattens nested systems;
* propagates and validates port types;
* converts high-level blocks into runtime blocks; and
* resolves high-level links into runtime link indexes.

The result is low-level YAML. It contains the information needed by the
runtime, without the editor's layout and interaction metadata.

Simulation
----------

PySysLinkBase loads the low-level YAML and the configured runtime plugins. It
creates the blocks, connects their ports, schedules discrete work, advances
continuous states with the selected solver, and writes configured outputs.

Continuous solvers may produce adaptive timestamps. A parameter such as a
sample time does not necessarily mean that every saved output row is separated
by that exact interval.

Plugin boundaries
-----------------

There are two distinct extension layers:

* **Toolkit plugins** describe high-level blocks used by the editor and compile
  them into runtime blocks and links.
* **Runtime plugins** provide block implementations to PySysLinkBase. A
  BlockTypeSupport plugin adapts a block interface to the runtime and loads
  concrete block libraries.

The runtime relationship is:

.. code-block:: text

    BlockType interface
          |
          v
    Concrete block library
          |
          v
    BlockTypeSupport plugin
          |
          v
    PySysLinkBase runtime

The exact plugin directories and release package names depend on the installed
bundle.

.. note:: TODO: review

   Replace the text diagrams with maintained diagrams after the architecture
   and plugin boundaries have been reviewed.