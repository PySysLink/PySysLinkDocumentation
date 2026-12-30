First Model
===========

In this tutorial a first order system is drawn, simulated and parametrized. It introduces the usual workflow of PySysLink, and needs
the three parts described on :doc:`installation`.

The system follows its input :math:`u` with a speed proportional to the error, where :math:`k` is a constant gain:

.. math::

    \frac{dx}{dt} = k \, (u - x), \quad x(0) = 0

.. note::
    The finished model is available in `getting_started <https://github.com/PySysLink/PySysLinkExamples/tree/main/getting_started>`_.

Create the Model
----------------

Open the folder of the virtual environment in VS Code:

.. code-block:: bash

    cd ~/pysyslink_test
    code .

Select the Python interpreter where the toolkit is installed: press ``Ctrl+Shift+P``, write ``Python: Select Interpreter``, and
choose the one of ``./venv/bin/python``.

Create an empty file named ``model.pslk``, and open it. The editor appears, with the canvas on the left and the block palette on
the right:

.. image:: _static/media/first_model/empty_model.png
    :alt: Editor with an empty model

.. tip::
    If the palette is empty, make sure that the Python interpreter is selected, and that ``pysyslink-toolkit`` is installed on it.
    Then click on the refresh button of the palette, or close and open the file.

Add the Blocks
--------------

The blocks of the palette are grouped in categories. Drag these ones to the canvas, from left to right:

* :block:`Constant`, from *Sources*, which is the input :math:`u`;
* :block:`Adder` and :block:`Gain`, from *Math*;
* :block:`Integrator`, from *Continuous*, whose output is the state :math:`x`;
* :block:`scope`, from *Sinks*, which stores its input to plot it.

.. image:: _static/media/first_model/add_block.png
    :alt: Adder block dragged from the palette to the canvas

.. tip::
    You can also double click on an empty place of the canvas, write part of the name of a block, and press ``Enter``.

Edit the Properties
-------------------

Double click on a block to open its properties. The ``Adder`` has a gain for each one of its inputs. Set the second one to ``-1``,
in order to subtract it, and click on **Apply & Close**:

.. image:: _static/media/first_model/adder.png
    :alt: Properties of the Adder block
    :width: 80%

In the same way, set the ``Gain`` property of the **Gain** block to ``2``.

Connect the Blocks
------------------

Drag from the output of a block to the input of the next one to connect them with a link.

The output of the integrator is also the feedback of the system. To take it from the link that goes to the scope, keep ``Ctrl``
pressed and drag from that link to the free input of the ``Adder``. This creates a branch, which carries the same signal:

.. image:: _static/media/first_model/model.png
    :alt: Finished model

Run the Simulation
------------------

Click on the run button, on the top right of the editor. The model is saved and simulated in a terminal, where the messages of the
simulation are shown. Two files are created next to the model:

:model_low_level_system.yaml:
    The compiled model, which is what the engine simulates.

:model_simulation_output.json:
    The results, with the signals of the scopes.

When the simulation finishes, double click on the scope to see its plot:

.. image:: _static/media/first_model/scope.png
    :alt: Plot of the scope, with a gain of 2

The output is the expected :math:`x(t) = 1 - e^{-2t}`. If the window of the scope stays open, the plot is updated after each
simulation.

Use Variables
-------------

The properties of the blocks can be Python expressions. Their variables are defined in an initialization script, that is executed
each time the model is compiled. Create a file named ``init_script.py`` next to the model:

.. code-block:: python

    time_constant = 0.4

    k = 1 / time_constant

And set the ``Gain`` property to ``k``:

.. image:: _static/media/first_model/gain.png
    :alt: Gain property set to the variable k
    :width: 80%

Set the Simulation Options
--------------------------

By default, a simulation takes 10 seconds. The options of the simulation are changed in another file, named
``simulation_options.yaml``. Only the options that change are needed:

.. code-block:: yaml

    StopTime: 5

The editor finds both files by their names, and shows them on the top controls. The block shows the value of the expression:

.. image:: _static/media/first_model/variables.png
    :alt: Model with the initialization script and the simulation options

.. note::
    These files are optional, and they are used by all the models of the folder. To use a file with another name or in another
    folder, select it with the button next to its name.

Run the simulation again. The response is now a bit faster, and it stops at 5 seconds:

.. image:: _static/media/first_model/scope_variables.png
    :alt: Plot of the scope, with a gain of 2.5

.. _text-view-label:

Text View of the Model
----------------------

A ``.pslk`` file is a JSON document, so it can be compared and tracked with version control tools. You can inspect or edit it with
the integrated text editor: right click on the file, and select **Open With...** and **Text Editor**.

.. image:: _static/media/open_as_text.png
    :alt: Open With menu of VS Code for a pslk file

Next Steps
----------

* :doc:`introduction` describes the components of PySysLink, and what happens when a model is simulated.
* :doc:`editor` is the first page of the user guide, which describes all the features.
* :doc:`continuous_systems` and :doc:`solvers_example` are more complete examples.
* :doc:`block_library_reference` describes all the available blocks.
