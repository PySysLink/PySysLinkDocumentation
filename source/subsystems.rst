Subsystems and Submodels
========================

There are two ways of dividing a model in parts:

.. list-table::
    :header-rows: 1
    :widths: 24 38 38

    * -
      - Subsystem
      - Submodel
    * - Where it is
      - In the model that contains it
      - In its own ``.spslk`` file
    * - Use
      - Organize a large diagram
      - Use the same system several times, or in several models
    * - Variables
      - The ones of the model
      - Its own parameters, and the ones of the model
    * - A change
      - Affects only that subsystem
      - Affects all the blocks that use the file

When the model is compiled, both are replaced by their content. They do not change the results of the simulation, nor its speed.

.. _subsystems:

Subsystems
----------

To create a subsystem from a part of a diagram, select its blocks and press ``Ctrl+G``. The links that cross the border of the selection get their
ports, with the names of the blocks where they come from. This is the model of :doc:`getting_started`, with the ``Adder`` and the ``Gain`` in a
subsystem:

.. image:: _static/media/user_guide/subsystem.png
    :alt: Model with a subsystem
    :width: 80%

Double click on it to see its content. The buttons at the top go back to the systems that contain it:

.. image:: _static/media/user_guide/subsystem_inside.png
    :alt: Content of the subsystem

An empty subsystem can also be added from the palette, in the category *Subsystems*.

Ports
~~~~~

The ports are the blocks :block:`input_port` and :block:`output_port`. Add one of them to have another port. Its name is the label of the port, and its
property ``PortIndex`` is the position, starting at 0. All the ports of a subsystem must be connected inside of it, and its inputs also
outside.

.. _submodels:

Submodels
---------

A submodel is a block with its own content and its own parameters, for example a controller that is used with different gains:

1. Add the :block:`submodel` block, from the category *Subsystems*, and double click on it.
2. Select its file. To create a new one, write its name, such as ``pid.spslk``, and click on **Open submodel**.
3. Draw its content, with :block:`input_port` and :block:`output_port` blocks for its ports.
4. Click on **Edit mask** to define its parameters.
5. Save it. The blocks that use it get its ports and parameters, and keep the values that they already had.

The complete process, with images, is in the example :doc:`example_pid_submodel`.

Mask
~~~~

The mask has the parameters in YAML, and an optional Python script that calculates more variables from them:

.. image:: _static/media/pid_submodel/mask.png
    :alt: Mask of a submodel
    :width: 70%

:configurationValues:
    The list of parameters. Each one has a ``name``, a ``type`` and a ``defaultValue``, and it can also have a ``label``, a ``unit``, a
    ``description``, and the limits ``min`` and ``max``.

:blockText:
    The text that is drawn on the block.

:blockShape, blockWidth and blockHeight:
    The shape of the block, which can be ``square``, ``triangle``, ``circle`` or ``tag``, and its size.

**Check mask** shows the errors, and the value of all the variables. All the options of the parameters are described in :ref:`block-properties`.

Variables
~~~~~~~~~

The blocks of a submodel can use the variables of the model, the parameters of the mask and the variables of its script. If several of them
have the same name, the last ones are used. The variables of a submodel are not visible outside of it, nor in other submodels.

The value of a parameter is an expression of the system where the block is. For example, a parameter ``Kp`` can have the value ``2 * k``, where
``k`` is a variable of the model.

Context
~~~~~~~

A submodel can not be simulated by itself. While it is edited, the **Context** of the top controls is the block that is being shown: its model
has the variables and the results of the scopes. It is the block from where the submodel was opened, and it can be changed. **← Back** returns to
its system.

The diagram is always drawn with the default values of the parameters.
