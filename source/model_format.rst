Model Format
============

A ``.pslk`` file is a JSON document describing the high-level model used by the
editor and Toolkit.

A model normally contains:

* ``version``;
* ``blocks``;
* ``links``;
* ``simulation_configuration``;
* ``toolkit_configuration_path``; and
* optionally ``initialization_python_script_path``.

Blocks contain an identifier, library and type names, label, position, ports,
port types, properties, and render information. Links connect an output port to
an input port by block identifier and port index. Subsystems may contain nested
blocks and links before compilation flattens them for the runtime.

Paths
-----

Referenced paths are resolved relative to the ``.pslk`` file. Keep companion
files next to the model when possible:

.. code-block:: text

    example/
    |-- model.pslk
    |-- lowLevelOptions.yaml
    |-- toolkit_config.yaml
    `-- initParam.py

The generated low-level YAML is a runtime input, not the primary authoring
format. Its block and link identifiers may differ from the high-level model.

Properties and expressions
--------------------------

Block properties have a declared type and a value. Values may be literals or
expressions supported by the Toolkit parser. An initialization script can place
variables and objects in the compilation environment so properties can refer to
shared parameters instead of duplicating them.

.. note:: TODO: verify

   Add the complete property expression grammar and a minimal tested example.
