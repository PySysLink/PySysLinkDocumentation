Usage
-----

1. Double click on the block, and select the file of the submodel, whose extension is ``.spslk``. To create a new one, write its name and
   click on **Open submodel**.
2. Draw its content. The :block:`input_port` and :block:`output_port` blocks are the ports of the submodel.
3. Click on **Edit mask** to define its parameters, and save the file. The blocks that use it get its ports and parameters.

The mask has the parameters of the block, written in YAML, and an optional Python script that calculates more variables from them:

.. code-block:: yaml

    blockText: PI
    configurationValues:
      - {name: Kp, type: double, defaultValue: 1.0}
      - {name: Ti, type: double, defaultValue: 0.5, unit: s}

.. code-block:: python

    Ki = Kp / Ti

The blocks of the submodel can use its parameters, the variables of its script, and the ones of the model where it is used. If they have the
same name, the ones of the submodel are used. The values of the parameters can be different in each block.

A submodel can not be simulated by itself. The simulation options and the toolkit configuration are the ones of the model that uses it.
