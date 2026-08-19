PySysLink
=========

PySysLink is a block-based simulation framework. Build a model in the VS Code
editor, compile it with the Toolkit, and run it with the PySysLinkBase runtime.

Start with :doc:`getting_started`, then follow the path that matches how you
work:

* :doc:`quickstart_editor` for visual model building.
* :doc:`quickstart_toolkit` for compiling and running a model from the command line.
* :doc:`architecture` for the system boundaries and generated files.

.. note::

   This documentation is an initial rewrite. Commands, release links, and
   screenshots marked ``TODO: review`` or ``TODO: verify`` need confirmation
   against the release you are using.

.. toctree::
   :maxdepth: 2
   :caption: User Guide

   getting_started
   quickstart_editor
   quickstart_toolkit

.. toctree::
   :maxdepth: 2
   :caption: Concepts

   architecture
   introduction

.. toctree::
   :maxdepth: 2
   :caption: Reference

   model_format
   simulation_configuration
   signal_types
   block_library_reference
   troubleshooting
   api/library_root

.. toctree::
   :maxdepth: 2
   :caption: Development

   plugins
   contributing
   roadmap
