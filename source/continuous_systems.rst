Continuous Systems Examples
===========================

.. note::
    The full code for the continuous systems examples is available in `continuous_systems <https://github.com/PySysLink/PySysLinkExamples/tree/main/continuous_system>`_.


Create a new model, as described on :doc:`getting_started`. The configuration files are optional.

Integrators
-----------

You can create systems with continuous states using :block:`Integrator` blocks. The integral of a constant is a ramp:

.. image:: _static/media/continuous_systems/integrator.png
    :alt: Integrator with a constant input

.. image:: _static/media/continuous_systems/integrator_plot.png
    :alt: Integral of the constant
    :width: 80%

You can combine them in different configurations in order to get the desired models, including feedback systems. The following model is a
second order system with little damping:

.. math::

    \ddot{y} + 0.2 \, \dot{y} + y = u

.. image:: _static/media/continuous_systems/three_integrators.png
    :alt: Second order system built with integrators

.. image:: _static/media/continuous_systems/three_integrators_plot.png
    :alt: Step response of the second order system
    :width: 80%

.. tip::
    To rotate a block, such as the :block:`Gain` of the feedback, select it and press ``Ctrl+R``.

State Space Systems
-------------------

As an alternative, you can define continuous systems using :block:`StateSpace` blocks, whose properties are the matrices of the system:

.. math::

    \dot{x} = A x + B u, \quad y = C x + D u

.. image:: _static/media/continuous_systems/siso_system_feedback.png
    :alt: State space system with feedback

.. image:: _static/media/continuous_systems/siso_system_feedback_plot.png
    :alt: Response of the system with feedback
    :width: 80%

Several Inputs and Outputs
~~~~~~~~~~~~~~~~~~~~~~~~~~

The same block can have several inputs and outputs. Set its ``DataType`` to ``matrix<double>``, and its input and output are columns with all the signals:

.. image:: _static/media/continuous_systems/mimo_system.png
    :alt: State space system with two inputs and two outputs

The input column can be built with a :block:`PackMatrix` block, and the output one separated with :block:`UnpackMatrix`. The two outputs of this system are:

.. image:: _static/media/continuous_systems/mimo_system_first_output.png
    :alt: First output of the system
    :width: 80%

.. image:: _static/media/continuous_systems/mimo_system_second_output.png
    :alt: Second output of the system
    :width: 80%

The matrices can be edited item by item, or as an expression with a list for each row. Large ones are some times better edited on the text view of the model, as shown in here :ref:`text-view-label`.

.. note:: 
    You can find the block you want to edit by copying the block ID from its properties editor window, and searching it on the text view of the model.

The properties of this block are:

.. code-block:: json

    {
      "properties": {
        "DataType": {
          "type": "enum",
          "value": "matrix<double>"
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
        }
      }
    }

Initializing blocks from Python Control
---------------------------------------

Any blocks properties can be initialized using the python initialization script, and so is possible with the ``StateSpace`` block. 
The systems can be defined using `python-control <https://python-control.readthedocs.io/en/0.10.2/>`_ in the ``init_script.py`` (or your scripts name) file. Install it first in the environment of the toolkit, with ``python -m pip install control``:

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

.. image:: _static/media/continuous_systems/python_control_properties.png
    :alt: Properties of the StateSpace block with the matrices of python-control
    :width: 70%

.. image:: _static/media/continuous_systems/python_control.png
    :alt: Model with the system of python-control

.. image:: _static/media/continuous_systems/python_control_plot.png
    :alt: Step response of the system
    :width: 80%
