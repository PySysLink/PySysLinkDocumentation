Getting Started
===============

The supported user workflow has three parts:

* the PySysLinkBase bundle, which provides the simulation runtime and plugins;
* the ``pysyslink-toolkit`` Python package, which compiles high-level models;
* the PySysLink VS Code extension, which edits ``.pslk`` files and starts simulations.

Installation
------------

.. note::
    Windows is not yet supported. You can test PySysLink on a Windows machine using wsl

Install the PySysLinkBase bundle using the release artifact for your platform.
The bundle release provides ``tar.gz``, ``deb``, and ``rpm`` packages.

You can find the artifacts on the releases of `PySysLinkBaseBundle <https://github.com/PySysLink/PySysLinkBaseBundle>`_.

Installing PySysLinkBaseBundle in Ubuntu:

.. code-block:: bash

    wget https://github.com/PySysLink/PySysLinkBaseBundle/releases/download/v0.2.0/PySysLinkBaseBundle-0.1.0-Linux-x86_64.deb

    sudo apt install ./PySysLinkBaseBundle-0.1.0-Linux-x86_64.deb

    PySysLinkBase --help

    which PySysLinkBase


You also need the high level Python utilities installed on the Python interpreter you will be using. For example, let us create the one we will use for the tutorial.

Create a folder for the tutorial, create a Python environment and install the Toolkit:

.. code-block:: bash

    mkdir ~/pysyslink_test
    cd ~/pysyslink_test

    python -m venv venv

    source venv/bin/activate

    python -m pip install pysyslink-toolkit

    pysyslink --help

.. note::
    Make sure that the python interpreter *bin* folder is in *$PATH*. If it is not, add it, for example with the following command:
    
    .. code-block:: 

        export PATH=$PATH:~/pysyslink_test/venv/bin

Finally, install the PySysLink editor extension from the VS Code Marketplace.

.. image:: _static/media/pysyslinkeditor_vscodemarket.png

First run
---------

.. note::
    The full code for the getting started example is available in `getting_started <https://github.com/PySysLink/PySysLinkExamples/tree/main/getting_started>`_.

Open the ``pysyslink_test`` folder in VSCode:

.. code-block::

    cd ~/pysyslink_test
    code .

You need to select the Python interpreter to use. Select it with ``CTR+P`` -> ``Python: Select Interpreter`` -> ``venv (3.1X.X) ./venv/bin/python``.

Create a file named ``model.pslk``, and open it. An editor canvas should appear:

.. image:: _static/media/empty_pslk.png

Generate three new files, so that your folder looks like this:

.. code-block:: text

    example/
    |-- .venv/
        |-- bin/activate
    |-- model.pslk
    |-- simulation_options.yaml
    |-- toolkit_config.yaml
    |-- init_script.py

In the ``toolkit_config.yaml`` file the configuration of the high level ``pysyslink-toolkit`` is defined. 
On it, the paths to discover block library plugins are defined. Copy the following content to the file: 

.. code-block:: yaml

    plugin_paths:
        - /lib/pysyslink_plugins


And change the ``plugin_paths`` to point to your PySysLinkBase installation. 

.. note:: 
    Check your actual installation path with the ``which PySysLinkBase`` command. You will find the ``pysyslink_plugins`` folder on the ``../lib`` folder relative to the ``PySysLinkBase`` executable.

    e.g.:

    ``/usr/local/bin/PySysLinkBase`` -> ``/usr/local/lib/pysyslink_plugins``

    ``/usr/bin/PySysLinkBase`` -> ``/usr/lib/pysyslink_plugins``

In the ``simulation_options.yaml`` file the configurations of the low level simulation are defined, used by ``PySysLinkBase``. Copy this to the file:

.. code-block:: yaml

    StartTime: 0
    StopTime: 5
    RunInNaturalTime: false
    NaturalTimeSpeedMultiplier: 1
    SolversConfiguration:
        default:
            Type[string]: odeint
            ControlledSolver[string]: rosenbrock4_controller
            AbsoluteTolerance[double]: 1.0e-08
            RelativeTolerance[double]: 1.0e-08
    BlockIdsInputOrOutputAndIndexesToLog: []
    PluginDirs:
        - /lib/pysyslink_plugins/block_type_supports
    PluginConfiguration:
        BasicCppSupport/libraryPluginPath[string]: /lib/pysyslink_plugins
        BasicPythonSupport/pythonModulePaths[vector<string>]:
            - ./
    SaveToJson: true
    OutputJsonFile: ./simulation_output.json

And change the ``PluginDirs`` and the ``BasicCppSupport/libraryPluginPath`` paths to the correct ones, as before.

In the ``init_script.py`` file variables and objects can be initialized to parametrize the high level model:

.. code-block:: python

    import math

    k = math.sqrt(2.0)

Configure the file references on the ``model.pslk`` file using the file selectors on the top menu. Do so by clicking the browse buttons.

.. image:: _static/media/configure_files.png

Now, you should be able to click the ``Refresh Palette`` button and read the available block libraries:

.. image:: _static/media/block_library.png

.. tip::

    If it fails, make sure that the Python interpreter is selected on VSCode, and that the ``pysyslink_toolkit`` is installed on the interpreter. 
    
    Close and open the ``model.pslk``, or close and open the VSCode window.

Drag and drop the blocks from the block palette to the canvas. Connect the blocks to each other using links.
You can build a model, for example the one below:

.. image:: _static/media/quickstart_model.png

To edit the parameters of a block, double click on it:

.. image:: _static/media/block_parameter_editor.png

Run the simulation clicking the run button on the top right of the editor. This will compile the high level ``model.pslk`` 
file, and generate the ``model_low_level_system.yaml`` file, containing the low level system description. This is simulated by 
``PySysLinkBase``, and the ``simulation_output.json`` file will be generated, containing the output captured by ``scope`` or 
``display`` blocks. Double click on the ``scope`` block to see the plot of the output:

.. image:: _static/media/scope_output.png


.. _text-view-label:

Text View of pslk file
----------------------

You can inspect or edit the ``model.pslk`` file-s underlying text model opening it with the integrated
text editor:

.. image:: _static/media/open_as_text.png


.. Next steps
.. ----------

.. * Read :doc:`architecture` to understand the files and components involved.
.. * Read :doc:`model_format` when writing or reviewing a ``.pslk`` file.
.. * Read :doc:`troubleshooting` when plugin discovery or shared-library loading fails.
