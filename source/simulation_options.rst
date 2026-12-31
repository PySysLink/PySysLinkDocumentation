Simulation Options
==================

These are all the options of a simulation, with their default values. They are written in a YAML file, ``simulation_options.yaml`` or the one that is
:ref:`selected in the model <model-files>`, that only needs the options that change:

.. code-block:: yaml

    StopTime: 20
    SolversConfiguration:
      default:
        RelativeTolerance[double]: 1.0e-6

An option without a value has the default one. An option that does not exist is ignored, with a warning. The relative paths are relative to the folder
of the model.

Time
----

``StartTime``, ``StopTime``
    Interval to simulate, in seconds. **Default:** ``0`` and ``10``

``RunInNaturalTime``
    Simulate at the speed of a clock, instead of as fast as possible. It is needed to exchange signals with other programs, for example with the
    :block:`OPCUAServer` block. **Default:** ``false``

``NaturalTimeSpeedMultiplier``
    Speed of the simulation with ``RunInNaturalTime``. With 2, it goes twice as fast as the clock. **Default:** ``1``

Results
-------

``SaveToJson``
    Write the results in a JSON file at the end of the simulation. The scopes read them from it. **Default:** ``true``

``OutputJsonFile``
    Path of the JSON file. **Default:** ``<model>_simulation_output.json``

``SaveToFileContinuously``
    Write the results in an HDF5 file while the simulation runs. It needs ``HDF5FileName``. **Default:** ``false``

``HDF5FileName``
    Path of the HDF5 file. **Default:** none

``SaveToVectors``
    Keep the results in memory, which is needed to write the JSON file. It can be disabled in long simulations that are saved in HDF5.
    **Default:** ``true``

``BlockIdsInputOrOutputAndIndexesToLog``
    More signals to save, besides the ones of the scopes and the displays. **Default:** ``[]``

Each item of the last option has the identifier of a block of the compiled model, ``input`` or ``output``, and the number of the port, starting at 0:

.. code-block:: yaml

    BlockIdsInputOrOutputAndIndexesToLog:
      - [my_block, output, 0]

These signals are in the group ``LoggedSignals`` of the results, with the name ``my_block/output/0``. The identifiers are in the file
``<model>_low_level_system.yaml``. The ones of the blocks that are inside of a subsystem, or that are made of several blocks, have more than one part,
such as ``my_block/state``. The format of the results is described in :doc:`simulation`.

Solvers
-------

``SolversConfiguration`` has the options of the solvers of the continuous blocks, which are described in :doc:`continuous_solvers`:

.. code-block:: yaml

    SolversConfiguration:
      default:
        RelativeTolerance[double]: 1.0e-6
      2:
        ControlledSolver[string]: rosenbrock4_controller

``default`` is used by all the blocks, except for the ones whose ``ContinuousSampleTimeGroup`` has its own solver, with the number of the group as its
name. In both cases, the options that are not written have their default value.

The names of these options, and the ones of the plugins, have their type between brackets. They are read by each solver and each plugin, so a wrong
name does not give any warning.

Continuous and Discrete Blocks
------------------------------

``AutomaticRateTransitions``
    When a continuous block is connected to a discrete one without a conversion block between them, the solver stops at the samples of the discrete
    block, as with the conversion block. **Default:** ``true``

``FailOnMixedRateTransition``
    Only without ``AutomaticRateTransitions``. Those connections are an error, or if it is ``false`` the result depends on the steps of the solver.
    **Default:** ``true``

The conversion blocks are described in :doc:`time`.

Plugins
-------

``PluginDirs``
    List with the folders of the plugins of the engine. **Default:** ``<installation>/lib/pysyslink_plugins/block_type_supports``

``PluginConfiguration``
    Options of the plugins. The ones of the installed plugins are:

    ``BasicCppSupport/libraryPluginPath[string]``
        Folder with the libraries of C++ blocks. **Default:** ``<installation>/lib/pysyslink_plugins``

    ``BasicPythonSupport/pythonVersion[string]``
        Version of Python for the Python blocks, such as ``"3.12"``. **Default:** the newest one that is installed

    ``BasicPythonSupport/pythonEnvironment[string]``
        Folder of a virtual environment for the Python blocks. **Default:** none

    ``BasicPythonSupport/pythonModulePaths[vector<string>]``
        More folders where the Python blocks can import modules. **Default:** none

``<installation>`` is the folder where the engine is installed: ``/usr`` with the packages of the releases, and ``/usr/local`` if it was built from its
sources. The toolkit finds it from the location of the command ``PySysLinkBase``.

For example, to run the Python blocks with the packages of a virtual environment:

.. code-block:: yaml

    PluginConfiguration:
      BasicPythonSupport/pythonEnvironment[string]: ./venv
