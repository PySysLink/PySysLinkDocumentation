PySysLink
=========

PySysLink is a block-based simulation framework for building and running
dynamic system models.

.. image:: _static/media/pendulum/diagram.png
    :alt: Model of a damped pendulum in the PySysLink editor
    :target: example_pendulum.html

.. image:: _static/media/pendulum/phase_portrait.png
    :alt: Speed of the pendulum against its angle
    :target: example_pendulum.html
    :width: 60%
    :align: center

PySysLink Features
--------------------

* **Model visually in VS Code:** 
   Build block diagrams, set parameters, connect typed ports, and run simulations 
   without leaving the editor.
* **Keep models readable and portable:** 
   Models and intermediate artifacts are stored as text-based files that can be reviewed, 
   shared, and tracked with version control.
* **Reuse parts of the models:** 
   Group blocks in subsystems, or save them as submodels with their own parameters, 
   to use them in any number of models.
* **Simulate external code together:** 
   Python, C++ and Julia code, FMU files, SPICE circuits and VHDL designs can be 
   blocks of the same model.
* **Integrated with Python:** 
   Initialization scripts can define shared parameters and objects that are 
   available while the model is compiled.
* **Modular and layered architecture:** 
   The framework is divided into different components, as described on the 
   :doc:`introduction` page. These components provide strong separation of concerns, 
   and great extensibility, in order to facilitate further development.
* **Extensible with custom blocks:** 
   Add high-level Toolkit blocks or runtime plugin libraries without changing 
   the core simulation engine.
* **Fully Open Source:** 
   All the code is licensed under GPL 3 or Apache 2 licenses. The development is 
   open for open source contributors and collaboration.

Start with the :doc:`installation`, and then build your :doc:`first model <getting_started>`.

.. toctree::
   :maxdepth: 2
   :caption: Getting Started

   introduction
   installation
   getting_started

.. toctree::
   :maxdepth: 2
   :caption: User Guide

   editor
   models_and_expressions
   signals_and_ports
   time
   subsystems
   simulation
   external_code
   troubleshooting

.. toctree::
   :maxdepth: 2
   :caption: Examples

   continuous_systems
   solvers_example
   example_pendulum
   example_dc_motor
   example_water_tanks
   example_signal_filter
   example_riccati_equation
   example_embedded_code
   example_inverted_pendulum
   example_rlc_circuit
   example_vhdl_filter
   example_bouncing_ball
   example_pid_submodel

.. toctree::
   :maxdepth: 2
   :caption: Block Reference

   block_library_reference

.. toctree::
   :maxdepth: 2
   :caption: Reference

   simulation_options
   continuous_solvers
   toolkit_configuration
   model_format
   command_line

.. toctree::
   :maxdepth: 2
   :caption: Development

   architecture
   creating_blocks
   block_library_syntax
   contribution_guidelines
   contributing
   api/library_root
   roadmap
