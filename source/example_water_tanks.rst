Water Tanks
===========

This example has two tanks in series, and a pump that is switched on and off to control the level of the first one. It uses nonlinear
blocks, whose sudden changes are found by the solver.

.. note::
    The full model is available in `water_tanks <https://github.com/PySysLink/PySysLinkExamples/tree/main/water_tanks>`_.

System Description
------------------

The level of each tank changes with the difference between its inlet and its outlet. The outlet depends on the square root of the
level:

.. math::

    A_1 \frac{dh_1}{dt} = q_{in} - c_1 \sqrt{h_1} - q_{leak}

.. math::

    A_2 \frac{dh_2}{dt} = c_1 \sqrt{h_1} - c_2(h_2) \sqrt{h_2}

The opening of the second valve, :math:`c_2`, is a table that depends on the level. The first tank has a leak from the second 10.

System Model
------------

The upper row is the first tank with its pump, and the lower one is the second tank:

.. image:: _static/media/water_tanks/diagram.png
    :alt: Model of the two water tanks

Pump
~~~~

The pump is a :block:`Relay`, a block with hysteresis. It is switched on when the level goes below 0.8, and off when it goes above 1.2.
Its input is the difference between the middle level and the measured one, so the thresholds are half of the interval:

.. image:: _static/media/water_tanks/pump.png
    :alt: Properties of the Relay block
    :width: 70%

A :block:`RateLimiter` represents that the flow of the pump can not change immediately.

Leak and Valves
~~~~~~~~~~~~~~~

- :block:`Switch`: Selects between the leak and a flow of zero. Its control input is the :block:`Clock`, that is compared with ``leak_time``.
- :block:`MathFunction`: The square root of the level.
- :block:`LookupTable`: The opening of the second valve. Its ``Breakpoints`` are levels and its ``Values`` are openings, both defined in the
  initialization script. The values between them are interpolated.
- :block:`Product`: Multiplies the opening and the square root to get the outlet of the second tank.

Results
-------

.. image:: _static/media/water_tanks/levels.png
    :alt: Levels of the two tanks
    :width: 80%

The first level oscillates around the limits of the pump. It goes a bit out of them, because of the time that the pump needs to change
its flow. The second tank filters these oscillations. From the second 10, the leak makes the level go down faster and up slower.

.. image:: _static/media/water_tanks/flows.png
    :alt: Flow of the pump and outlet of the second tank
    :width: 80%

Zero Crossings
--------------

The ``Relay`` and the ``Switch`` change their output suddenly. If a step of the solver went over one of these instants, the result
would depend on the size of the step. Since their property ``ZeroCrossingDetection`` is active, the solver finds the instant of the
change, and continues from there. The options ``ActivateEvents`` and ``EventTolerance`` of :doc:`continuous_solvers` configure this
search.
