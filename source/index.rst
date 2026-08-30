PySysLink
=========

PySysLink is a block-based simulation framework for building and running
dynamic system models.

PySysLink Advantages
--------------------

* **Model visually in VS Code:** 
   Build block diagrams, set parameters, connect typed ports, and run simulations 
   without leaving the editor.
* **Keep models readable and portable:** 
   Models and intermediate artifacts are stored as text-based files that can be reviewed, 
   shared, and tracked with version control.
* **Modular and layered architecture:** 
   The framework is divided into different components, as described on the 
   :doc:`architecture` page. These components provide strong separation of concerns, 
   and great extensibility, in order to facilitate further development.
* **Extensible with custom blocks:** 
   Add high-level Toolkit blocks or runtime plugin libraries without changing 
   the core simulation engine.
* **Integrated with Python:** 
   Initialization scripts can define shared parameters and objects that are 
   available while the model is compiled.
* **Fully Open Source:** 
   All the code is licensed under GPL 3 or Apache 2 licenses. The development is 
   open for open source contributors and collaboration.

Start with :doc:`getting_started`, then continue with the detailed descriptions of 
each of the components on the framework.

.. * :doc:`quickstart_editor` for visual model building.
.. * :doc:`quickstart_toolkit` for compiling and running a model from the command line.
.. * :doc:`architecture` for the system boundaries and generated files.

.. note::

   This documentation is an initial rewrite. Commands, release links, and
   screenshots marked ``TODO: review`` or ``TODO: verify`` need confirmation
   against the release you are using.

.. toctree::
   :maxdepth: 2
   :caption: User Guide

   getting_started
   .. quickstart_editor
   .. quickstart_toolkit

.. toctree::
   :maxdepth: 2
   :caption: Examples

   continuous_systems
   solvers_example

.. toctree::
   :maxdepth: 2
   :caption: Concepts

   .. architecture
   introduction
   continuous_solvers

.. toctree::
   :maxdepth: 2
   :caption: Reference

   .. model_format
   .. simulation_configuration
   .. signal_types
   .. block_library_reference
   .. troubleshooting
   api/library_root

.. toctree::
   :maxdepth: 2
   :caption: Development

   .. plugins
   .. contributing
   roadmap
