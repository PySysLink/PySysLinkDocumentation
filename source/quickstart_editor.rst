Editor Quickstart
=================

This walkthrough uses the working example at
``editor/.debug_root/exampleFile/test.pslk``. It is currently a developer
checkout example, so some paths may need adjustment for a released install.

.. note:: TODO: verify

   Confirm the release location of the example model and replace local plugin
   paths before presenting this as a copy-and-run tutorial.

Open and run a model
--------------------

1. Install the PySysLinkBase bundle, the Toolkit, and the PySysLink VS Code
   extension. See :doc:`getting_started`.
2. Open ``test.pslk`` in VS Code.
3. Open it with the PySysLink custom editor if VS Code does not select it
   automatically.
4. Run the simulation from the editor.

The example references these files relative to ``test.pslk``:

* ``lowLevelOptions.yaml`` contains the simulation time range, solver, plugin
  directories, and output file.
* ``toolkit_config.yaml`` contains Toolkit plugin search paths.
* ``initParam.py`` defines Python values used while compiling the high-level
  model.

The editor model
----------------

The example demonstrates several ordinary model operations:

* placing blocks from different libraries;
* setting scalar and matrix properties;
* connecting typed ports;
* branching one output to more than one destination;
* using continuous state-space blocks; and
* displaying scalar and matrix signals.

Resize, rotate, copy, and paste operations affect the editor representation.
They do not change the runtime model unless they change a block property or a
connection.

Generated files
---------------

Compilation creates a low-level YAML model. The runtime writes configured
simulation output, including display traces with time and value data. These are
useful for inspecting a run, but they are generated artifacts rather than the
main model input.

.. note:: TODO: review

   Add a screenshot showing the example model and its output once the editor
   layout and release workflow are stable.