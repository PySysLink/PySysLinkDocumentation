Variables
---------

The variables are defined in a JSON file, with their names, their types (``double``, ``int``, ``bool`` or ``string``) and, optionally, their
initial values:

.. code-block:: json

    {
      "variables": [
        {"name": "speed", "type": "double", "initial": 0.0},
        {"name": "reference", "type": "double", "initial": 10.0},
        {"name": "running", "type": "bool", "initial": true}
      ]
    }

Connect the output of the block to a :block:`ReadValue` or a :block:`WriteValue` block for each variable that the model uses. Other programs
find the variables in the ``Objects`` folder of the server, whose address is ``opc.tcp://<computer>:4840``.

These blocks are discrete, and their sample time is the one of the blocks that are connected to them. Set the simulation option
``RunInNaturalTime`` to ``true`` to simulate at the speed of the clock, as the other programs usually need.

.. warning::
    The server does not have any security: all the computers that can connect to its port can read and write the variables.
