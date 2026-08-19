Toolkit Quickstart
==================

PySysLinkToolkit provides the command-line path for compiling and running a
high-level ``.pslk`` model.

Install the Toolkit in the Python environment used by the editor or shell:

.. code-block:: bash

    python -m pip install pysyslink-toolkit

Compile a model
---------------

From the directory containing the model, run:

.. code-block:: bash

    pysyslink compile path/to/model.pslk

The compiler reads the high-level JSON model, resolves its referenced Toolkit
configuration and initialization script, validates the model, and writes a
low-level YAML representation.

Run a model
-----------

.. code-block:: bash

    pysyslink run path/to/model.pslk

The run command performs the compilation step and starts the PySysLinkBase
runtime with the generated model and simulation configuration.

Relative paths
--------------

Paths in a ``.pslk`` file, including ``simulation_configuration``,
``toolkit_configuration_path``, and ``initialization_python_script_path``, are
resolved relative to the model file. Plugin directories in the referenced
configuration must exist in the environment where the command runs.

Initialization scripts
----------------------

When a model specifies an initialization script, Toolkit executes that Python
file before compiling the high-level system. It captures the resulting Python
environment, including variables and objects. Block properties can then use
those values when parameter fields and similar expressions are resolved.

For example, a script can define a gain or a matrix and the model can refer to
that name instead of repeating the value in the ``.pslk`` file.

.. note:: TODO: verify

   Add the exact expression syntax and a tested command/output example after
   the release package and parser behavior are confirmed.