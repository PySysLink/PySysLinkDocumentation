DC Motor with a PID Controller
==============================

This example controls the speed of a DC motor with a PID, whose output voltage is limited. It shows how to divide a model in
subsystems, and how to parametrize it with an initialization script.

.. note::
    The full model is available in `dc_motor <https://github.com/PySysLink/PySysLinkExamples/tree/main/dc_motor>`_.

System Description
------------------

The current :math:`i` and the speed :math:`\omega` of the motor depend on the voltage :math:`v` and the load torque
:math:`T_L`:

.. math::

    L \frac{di}{dt} = v - R i - K \omega

.. math::

    J \frac{d\omega}{dt} = K i - b \omega - T_L

The parameters are defined in ``init_script.py``, so the blocks use their names instead of their values:

.. code-block:: python

    # Parameters of a DC motor, and its PID controller with a limited voltage
    resistance = 1.0
    inductance = 0.05
    motor_constant = 0.1
    inertia = 0.01
    friction = 0.02

    reference_speed = 25.0
    load_torque = 0.3
    maximum_voltage = 12.0

    Kp = 0.8
    Ki = 2.5
    Kd = 0.02
    derivative_filter = 50.0

System Model
------------

The reference is a :block:`Step` at 0.5 seconds, and the load torque is another one at 4 seconds:

.. image:: _static/media/dc_motor/diagram.png
    :alt: Model of the motor with its controller

The links have names, such as *speed* or *voltage*, that are shown in the legends of the scopes. Double click on a link to give it a
name.

Motor
~~~~~

The motor is a :block:`subsystem`. Double click on it to see its content, which has another two subsystems, one for each equation:

.. image:: _static/media/dc_motor/motor.png
    :alt: Content of the subsystem of the motor

The :block:`input_port` and :block:`output_port` blocks are the ports of the subsystem. The equations are built inside of the electrical and
mechanical parts, with an :block:`Adder` for the terms of the right side and an :block:`Integrator`. For example, the gains of the
``Adder`` of the electrical part are ``1 / inductance``, ``-motor_constant / inductance`` and ``-resistance / inductance``.

.. tip::
    To move some blocks to a new subsystem, select them and press ``Ctrl+G``. The links that cross its border get their ports.

Controller
~~~~~~~~~~

The :block:`PID` block has all the elements of the controller:

.. image:: _static/media/dc_motor/pid.png
    :alt: Properties of the PID block
    :width: 70%

- ``LimitOutput``: The output is limited between ``LowerLimit`` and ``UpperLimit``, as the power supply of the motor.
- ``AntiWindup``: The integral would grow without limits while the voltage is saturated. With ``back calculation``, the difference
  between the output and its limit is used to stop it.
- ``DerivativeSetpointWeight``: With ``0``, the derivative is only applied to the measurement, so a step of the reference does not produce a peak.

Results
-------

Run the simulation, and double click on the ``Speed`` scope:

.. image:: _static/media/dc_motor/speed.png
    :alt: Reference and speed of the motor
    :width: 80%

The speed reaches the reference in about half a second, and it recovers after the load torque of the second 4, thanks to the
integral. The other scope explains the first part of the response, which is not faster because the voltage is in its limit of 12 V:

.. image:: _static/media/dc_motor/voltage_and_current.png
    :alt: Voltage and current of the motor
    :width: 80%

In steady state, the values can be calculated from the equations. With :math:`T_L = 0.3` and :math:`\omega = 25`, the current is
:math:`(0.02 \cdot 25 + 0.3) / 0.1 = 8` A and the voltage is :math:`8 + 0.1 \cdot 25 = 10.5` V.

The model has a ``MaximumTimeStep`` in ``simulation_options.yaml``. The solver does not need it, it only gives more points to the
plots:

.. code-block:: yaml

    StopTime: 6
    SolversConfiguration:
      default:
        # Only to have enough points to draw the plots
        MaximumTimeStep[double]: 0.02
