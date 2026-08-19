Simulation Configuration
========================

The simulation configuration controls the runtime rather than the visual model.
The debug example uses a YAML file with settings like these:

.. code-block:: yaml

    StartTime: 0
    StopTime: 20
    RunInNaturalTime: false
    NaturalTimeSpeedMultiplier: 1
    SolversConfiguration:
      default:
        Type[string]: odeint
        ControlledSolver[string]: rosenbrock4_controller
        AbsoluteTolerance[double]: 1.0e-08
        RelativeTolerance[double]: 1.0e-08

Important settings include:

* start and stop time;
* natural-time execution and its speed multiplier;
* solver type, controller, and tolerances;
* plugin directories and plugin configuration;
* signals selected for logging; and
* output format and destination.

The runtime can save simulation results as JSON. HDF5 output should remain
available for larger or downstream analysis workflows.

.. note:: TODO: verify

   Confirm the exact HDF5 configuration keys and the current release command
   for selecting HDF5 output.

Continuous simulation
---------------------

Adaptive continuous solvers can choose internal steps independently of the
requested simulation range. Saved timestamps therefore do not necessarily form
a fixed-step sequence.

Initialization scripts
----------------------

The Toolkit runs ``initialization_python_script_path`` before compiling the
high-level model. It captures the script's Python environment, including
variables and objects, and uses that environment to resolve parameter fields
and related expressions.
