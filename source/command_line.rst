Command Line
============

The toolkit installs the command ``pysyslink``, that compiles and simulates the models without the editor, for example from a script. The engine has its
own command, ``PySysLinkBase``, that is started by the first one.

pysyslink
---------

``pysyslink run <model>``
    Compile a model and simulate it. It uses the simulation options, the initialization script and the toolkit configuration
    :ref:`of the model <model-files>`.

``pysyslink compile <model>``
    Only compile a model, to check that it does not have errors or to inspect the result.

``pysyslink export-blocks <output>``
    Write the description of all the available blocks in a JSON file. It is used to generate the block reference of this documentation. With
    ``--toolkit-config <file>``, it has the blocks of a :doc:`toolkit configuration <toolkit_configuration>`. It is available in the versions
    after 0.4.0.

``pysyslink --list-log-topics``
    Show the topics of the log messages.

``pysyslink --help``
    Show all the commands. ``pysyslink run --help`` shows the options of one of them.

The three commands have these options for their :ref:`messages <log-messages>`. Only one of them can be used:

``--log-level <level>``
    ``silent``, ``error`` or ``warning``. **Default:** ``warning``

``--verbose <topics>``
    Also show the debug messages of some topics, separated by commas, such as ``solver,events``.

``--extra-verbose``
    Show all the messages.

Files
~~~~~

A simulation of ``model.pslk`` creates two files in the folder of the model. They are written again each time:

``model_low_level_system.yaml``
    The compiled model.

``model_simulation_output.json``
    The results, described in :doc:`simulation`. The :doc:`simulation options <simulation_options>` can change its name.

Use in Scripts
~~~~~~~~~~~~~~

The exit code is 0 if everything is correct, and 1 if there is an error in the compilation or in the simulation. The messages are written in the
standard error:

.. code-block:: bash

    pysyslink run model.pslk 2> log.txt || echo "The simulation failed"

This Python script simulates a model with several values of a parameter. The initialization script of the model reads the value from an environment
variable:

.. code-block:: python

    # init_script.py
    import os

    k = float(os.environ.get("GAIN", 1))

.. code-block:: python

    # sweep.py
    import json
    import os
    import subprocess

    for gain in (0.5, 1, 2):
        subprocess.run(["pysyslink", "run", "model.pslk"], env={**os.environ, "GAIN": str(gain)}, check=True)

        with open("model_simulation_output.json") as file:
            displays = json.load(file)["Displays"]
        for name, signal in displays.items():
            print(gain, name, signal["values"][-1])

PySysLinkBase
-------------

The engine simulates a compiled model:

.. code-block:: bash

    PySysLinkBase model_low_level_system.yaml options.yaml

It has the same options for the messages, and ``--list-log-topics``. It does not know the default values of the
:doc:`simulation options <simulation_options>`, so its file needs at least these ones:

.. code-block:: yaml

    StartTime: 0
    StopTime: 10
    RunInNaturalTime: false
    NaturalTimeSpeedMultiplier: 1

    BlockIdsInputOrOutputAndIndexesToLog: []
    SaveToJson: true
    OutputJsonFile: output.json

    SolversConfiguration:
      default:
        Type[string]: odeint
        ControlledSolver[string]: runge_kutta_dopri5

    PluginDirs:
      - /usr/lib/pysyslink_plugins/block_type_supports
    PluginConfiguration:
      BasicCppSupport/libraryPluginPath[string]: /usr/lib/pysyslink_plugins

The format of the compiled model is described in :doc:`model_format`.
