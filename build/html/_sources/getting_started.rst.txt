Getting Started
===============

The supported user workflow has three parts:

* the PySysLinkBase bundle, which provides the simulation runtime and plugins;
* the ``pysyslink-toolkit`` Python package, which compiles high-level models;
* the PySysLink VS Code extension, which edits ``.pslk`` files and starts simulations.

Installation
------------

Install the PySysLinkBase bundle using the release artifact for your platform.
The bundle release provides ``tar.gz``, ``deb``, and ``rpm`` packages.

.. note:: TODO: review

   Add the current release URL, package names, and the exact installation
   command for each supported platform.

Create a Python environment and install the Toolkit:

.. code-block:: bash

    python -m venv .venv
    . .venv/bin/activate
    python -m pip install pysyslink-toolkit

Install the PySysLink editor extension from the VS Code Marketplace.

.. note:: TODO: verify

   Confirm the published extension name and the minimum supported VS Code and
   Python versions.

First run
---------

Open a ``.pslk`` model in VS Code and run it from the PySysLink editor. The
model refers to a simulation configuration and a Toolkit configuration. Those
paths are resolved relative to the model file.

For a command-line run, see :doc:`quickstart_toolkit`. For the editor workflow,
see :doc:`quickstart_editor`.

The model is compiled before it is simulated. The generated low-level YAML is
an intermediate file and normally should not be edited by hand.

Next steps
----------

* Read :doc:`architecture` to understand the files and components involved.
* Read :doc:`model_format` when writing or reviewing a ``.pslk`` file.
* Read :doc:`troubleshooting` when plugin discovery or shared-library loading fails.
