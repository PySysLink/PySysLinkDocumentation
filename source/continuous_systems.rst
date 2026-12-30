Continuous Systems Examples
===========================

.. note::
    The full code for the continuous systems examples is available in `continuous_systems <https://github.com/PySysLink/PySysLinkExamples/tree/main/continuous_system>`_.


Create a new model, as described on :doc:`getting_started`. The configuration files are optional.

You can create systems with continuous states using integrator blocks:

.. image:: _static/media/continuous_systems/integrator.png

You can combine them in different configurations in order to get the desired models, including feedback systems:

.. image:: _static/media/continuous_systems/three_integrators.png

As an alternative, you can define continuous systems using ``StateSpace`` blocks:

.. image:: _static/media/continuous_systems/siso_system_feedback.png

The same block can have several inputs and outputs. Set its ``DataType`` to ``matrix<double>``, and its input and output are columns with all the signals:

.. image:: _static/media/continuous_systems/mimo_system.png

The input column can be built with a ``PackMatrix`` block, and the output one separated with ``UnpackMatrix``. The properties of the blocks are some times better edited on the text view of the model, as shown in here :ref:`text-view-label`.

.. note:: 
    You can find the block you want to edit by copying the block ID from its properties editor window, and searching it on the text view of the model.

.. code-block:: json

    {
      "id": "tdpSsU75RqSecklvpXp63M9cLZwLAKSq",
      "blockLibrary": "core_BasicBlocks",
      "blockType": "StateSpace",
      "label": "StateSpace",
      "x": 920,
      "y": 1330,
      "rotation": 0,
      "inputPorts": 1,
      "outputPorts": 1,
      "inputPortTypes": [
        {
          "port_category": "FullySupportedSignalValue",
          "inheritance_group": 0,
          "signal_value_type": "matrix<double>"
        }
      ],
      "outputPortTypes": [
        {
          "port_category": "FullySupportedSignalValue",
          "inheritance_group": 0,
          "signal_value_type": "matrix<double>"
        }
      ],
      "properties": {
        "DataType": {
          "type": "enum",
          "value": "matrix<double>",
          "options": [
            "double",
            "matrix<double>"
          ]
        },
        "A": {
          "type": "matrix<double>",
          "value": "[[0.0, 1.0, 0.01, 0.01],[-0.25, -1.0, 0.01, 0.01],[0.01, 0.01, 0.0, 1.0],[0.01, 0.01, -0.15625, -0.25]]"
        },
        "B": {
          "type": "matrix<double>",
          "value": "[[0.0, 0.0],[0.25, 0],[0.0, 0.0],[0, 0.015625]]"
        },
        "C": {
          "type": "matrix<double>",
          "value": "[[1.0, 0.0, 0.0, 0.0],[0.0, 0.0, 1.0, 0.0]]"
        },
        "D": {
          "type": "matrix<double>",
          "value": "[[0.0, 0.0],[0.0, 0.0]]"
        },
        "InitialState": {
          "type": "double[]",
          "value": [
            0,
            0,
            0,
            0
          ]
        },
        "ContinuousSampleTimeGroup": {
          "type": "int",
          "value": "1"
        }
      },
      "blockRenderInformation": {
        "shape": "square",
        "icon": "",
        "text": "$\\dot{x} = Ax + Bu$",
        "show_image_and_text": false,
        "figure": null,
        "default_width": 140,
        "default_height": 60,
        "min_width": 60,
        "min_height": 20,
        "max_width": 360,
        "max_height": 160,
        "input_ports": 1,
        "output_ports": 1,
        "input_port_types": [
          {
            "port_category": "FullySupportedSignalValue",
            "inheritance_group": 0,
            "signal_value_type": "matrix<double>"
          }
        ],
        "output_port_types": [
          {
            "port_category": "FullySupportedSignalValue",
            "inheritance_group": 0,
            "signal_value_type": "matrix<double>"
          }
        ],
        "input_port_labels": [
          null
        ],
        "output_port_labels": [
          null
        ]
      }
    }

Initializing blocks from Python Control
---------------------------------------

Any blocks properties can be initialized using the python initialization script, and so is possible with the ``StateSpace`` block. 
The systems can be defined using `python-control <https://python-control.readthedocs.io/en/0.10.2/>`_ in the ``init_script.py`` (or your scripts name) file:

.. code-block:: python

    import control


    def second_order_state_space(wn, zeta):
        """Create a second-order transfer function and convert it to state space."""

        # G(s) = wn² / (s² + 2*zeta*wn*s + wn²)
        numerator = [wn**2]
        denominator = [1.0, 2.0 * zeta * wn, wn**2]

        transfer_function = control.tf(numerator, denominator)

        # Convert transfer function to state-space
        state_space = control.ss(transfer_function)

        return state_space


    # Example
    wn = 2.0
    zeta = 0.7

    system = second_order_state_space(wn, zeta)

    A = system.A
    B = system.B
    C = system.C
    D = system.D

    print("A =", A)
    print("B =", B)
    print("C =", C)
    print("D =", D)


And then these variables can be used to initialize the properties of the block, with ``A.tolist()``, ``B.tolist()``, ``C.tolist()`` and ``D.tolist()``:

.. image:: _static/media/continuous_systems/python_control.png
