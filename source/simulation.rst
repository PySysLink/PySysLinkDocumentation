Simulation and Results
======================

Running a Simulation
--------------------

Click on the run button, on the top right of the editor. The model is saved, compiled and simulated in a terminal of VS Code, with the Python
interpreter that is selected on it. To stop a simulation before its end, press ``Ctrl+C`` in the terminal.

The editor runs the command ``pysyslink``, that can also be used in any other terminal or in a script, with the environment of the toolkit
active:

.. code-block:: bash

    pysyslink run model.pslk

``pysyslink compile`` only creates the compiled model, to check that it does not have errors or to inspect it.

.. note::
    If a simulation fails, the results of the previous one are kept. Check the terminal before looking at the scopes.

.. _simulation-options:

Simulation Options
------------------

The options are in a YAML file, ``simulation_options.yaml`` or the one that is :ref:`selected in the model <model-files>`. Write only the ones that
change:

.. code-block:: yaml

    StopTime: 20
    SolversConfiguration:
      default:
        RelativeTolerance[double]: 1.0e-6
        MaximumTimeStep[double]: 0.05

The options of the solvers have their type between brackets. An option that does not exist is ignored, with a warning. The most common ones are:

.. list-table::
    :header-rows: 1
    :widths: 32 20 48

    * - Option
      - Default
      - Description
    * - ``StartTime``, ``StopTime``
      - 0, 10
      - Interval to simulate, in seconds
    * - ``SolversConfiguration``
      - See below
      - Solvers of the continuous blocks
    * - ``RunInNaturalTime``
      - ``false``
      - Simulate at the speed of a clock
    * - ``NaturalTimeSpeedMultiplier``
      - 1
      - With 2, twice as fast as the clock
    * - ``OutputJsonFile``
      - ``<model>_simulation_output.json``
      - File with the results
    * - ``AutomaticRateTransitions``
      - ``true``
      - Convert the signals between continuous and discrete blocks, as described in :doc:`time`

The file with `all the options <https://github.com/PySysLink/PySysLinkToolkit/blob/main/src/pysyslink_toolkit/simulation_options/default_simulation_options.yaml>`_
has their description and their default values.

Choosing a Solver
~~~~~~~~~~~~~~~~~

The default solver, ``runge_kutta_dopri5`` with tolerances of ``1e-8``, is appropriate for most of the systems. Change it in these cases:

The simulation is very slow, or its steps are very small
    The system can be stiff: it has parts that are much faster than the others. Use the implicit solver, with
    ``ControlledSolver[string]: rosenbrock4_controller``. A larger tolerance, such as ``1e-6``, also makes the simulation faster.

The step has to be constant
    Use ``Type[string]: EulerForward`` or ``EulerBackward``, with the step in ``FirstTimeStep[double]``. Their error is much bigger.

All the solvers and their options are described in :doc:`continuous_solvers`, and compared in :doc:`solvers_example`.

End of the Simulation
~~~~~~~~~~~~~~~~~~~~~

The simulation ends at ``StopTime``. The :block:`StopSimulation` block ends it before, when its input is true. With the action ``error``, the
simulation fails with a message, to detect conditions that must not happen.

Scopes
------

A :block:`scope` plots its inputs. Double click on it after a simulation to see the plot. If its window stays open, the plot is drawn
again after each simulation, also if it is started from another terminal.

The number of inputs is a property of the scope. The legend has the :ref:`names of the signals <signal-names>`.

Custom Plots
~~~~~~~~~~~~

With the property ``CustomPlot``, the plot is drawn by a Python script with matplotlib. The list ``signals`` has the inputs of the scope. For
example, the scopes join the values of a signal with lines. In the model of :doc:`time`, this script draws the discrete signal as it is, constant
between its samples:

.. code-block:: python

    continuous, discrete = signals
    plt.plot(continuous.time, continuous.values, label=continuous.label)
    plt.step(discrete.time, discrete.values, where="post", label=discrete.label)
    plt.legend()

.. image:: _static/media/user_guide/custom_plot.png
    :alt: Plot of a continuous and a discrete signal, drawn with a script
    :width: 80%

The page of the :block:`scope` block describes all the variables of the script.

Results File
------------

The signals of the scopes, and the ones of the :block:`Display` blocks, are saved in ``<model>_simulation_output.json``. Each signal has the list
of its times and the one of its values. The name of the signal is the identifier of the block, which is shown in its properties and saved in the
model. This script plots the first input of the block with the name ``scope``:

.. code-block:: python

    import json

    import matplotlib.pyplot as plt

    with open("model.pslk") as file:
        model = json.load(file)
    with open("model_simulation_output.json") as file:
        displays = json.load(file)["Displays"]

    scope = next(block for block in model["blocks"] if block["label"] == "scope")
    signal = displays["BasicCppBlock/" + scope["id"]]

    plt.plot(signal["times"], signal["values"])
    plt.show()

The other inputs of a scope have their number at the end, starting at 1: ``scope["id"] + "_1"`` is the second one.

.. note::
    The solver chooses its steps, so the times are not equally spaced, and each signal has its own ones. Use ``np.interp`` to have the values at
    other times.

HDF5 Files
~~~~~~~~~~

The JSON file is written at the end of the simulation, from the memory. For long simulations, the results can be written in an HDF5 file while the
simulation runs:

.. code-block:: yaml

    SaveToFileContinuously: true
    HDF5FileName: results.h5

    # Do not keep the results in memory
    SaveToVectors: false
    SaveToJson: false

The signals have the same names as in the JSON file, and are read for example with the Python package ``h5py``:

.. code-block:: python

    import h5py

    with h5py.File("results.h5") as file:
        signal = file["Displays/BasicCppBlock/" + scope["id"]]
        times, values = signal["times"][:], signal["values"][:]

.. note::
    The scopes read the JSON file, so without it they do not have a plot.
