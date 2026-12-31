Time
====

Each block is calculated at certain instants of the simulation, which are its sample time. A model can combine continuous blocks, such as a
physical system, with discrete ones, such as a digital controller.

Sample Times
------------

:Continuous:
    The block is calculated in all the steps of a :doc:`solver <continuous_solvers>`, that chooses their duration. The blocks with a
    derivative, such as :block:`Integrator` or :block:`StateSpace`, are continuous.

:Discrete:
    The block is calculated with a fixed period, in seconds, starting at the start of the simulation. Between two samples, its outputs do
    not change.

:Constant:
    The block is only calculated once, like :block:`Constant`.

:Inherited:
    The block has the sample time of the blocks that are connected to it. This is the case of the blocks that only do a calculation with their
    inputs, such as :block:`Gain`, and of the ones whose ``SampleTime`` property is ``-1``, which is the default value of many blocks.

The blocks that can work in both ways have a ``TimeDomain`` property, with the options ``continuous`` and ``discrete``.

.. tip::
    It is enough to set the period in one of the blocks of a discrete part of the model, usually the first one, and use ``-1`` in the other
    ones. A few blocks need its value for their equations, and do not have this option: see their page in
    :doc:`block_library_reference`.

A :block:`Delay` block only works in discrete time, so it can not inherit the sample time of a continuous or a constant block. Set its period in
this case.

Connecting Continuous and Discrete Blocks
-----------------------------------------

Use these blocks at the border between both parts of a model:

* :block:`ContinuousToDiscrete` samples a continuous signal with a period.
* :block:`DiscreteToContinuous` makes a continuous signal from the samples, that keeps the last value or follows the line of the last
  two.

In this model, a sine is sampled every 0.2 seconds:

.. image:: _static/media/user_guide/sampling.png
    :alt: Model with a ContinuousToDiscrete block
    :width: 80%

.. image:: _static/media/user_guide/custom_plot.png
    :alt: Continuous signal and its samples
    :width: 80%

If the blocks are connected directly, the engine does the same conversion, and shows a warning with their names. With the option
``AutomaticRateTransitions: false`` it is an error instead. In both cases the solver stops exactly at each sample.

Discrete blocks with different periods can be connected directly. Each one reads the last value of the other.

.. _algebraic-loops:

Algebraic Loops
---------------

The output of a :block:`Gain` depends on its input at the same instant, but the output of an :block:`Integrator` depends on the past values of
its input. In a feedback where all the blocks are of the first kind, each block needs the result of the next one, and none of them can be the
first. This is an algebraic loop, and PySysLink does not solve them:

.. code-block:: text

    ERROR [engine] Algebraic loop found: 'g' (BasicBlocks/Gain, id g) -> 'a' (BasicBlocks/Adder, id a) -> ...

To remove it, solve the equation by hand and draw its result, or add to the loop a block that represents the delay of the real
system: a :block:`Delay` in a discrete loop, or an :block:`Integrator` or a :block:`TransferFunction` with more poles than zeros in a continuous
one.

Steps of the Solver
-------------------

The default solver has a variable step. It uses small steps when the signals change fast and long ones when they are smooth, with the
tolerances of the :ref:`simulation options <simulation-options>`. So the points of the results are not equally spaced.

:Events:
    The solver finds the instant of the corners and the jumps of the signals, such as the ones of :block:`Saturation` or :block:`Step`, and
    makes a step there. The blocks that have them can disable it with the property ``ZeroCrossingDetection``.

:Systems without states:
    The error of a step is calculated from the states of the continuous blocks. If a part of the model does not have any, nothing limits the
    step. For example, a :block:`Clock` connected to a :block:`Trigonometry` block gives only 12 points in 10 seconds. The source blocks,
    such as :block:`SignalGenerator`, limit the step by themselves.

If a plot has too few points, or the solver goes over a short change of a signal, set the longest step:

.. code-block:: yaml

    SolversConfiguration:
      default:
        MaximumTimeStep[double]: 0.01

.. _several-solvers:

Several Solvers
~~~~~~~~~~~~~~~

The property ``ContinuousSampleTimeGroup`` of the continuous blocks is the number of the solver that calculates them. Two independent systems in
the same model can have a solver each, with their own options, as in :doc:`solvers_example`.

Two continuous blocks with different groups can not be connected directly, because the steps of their solvers are not synchronized. The simulation
ends with an error that has the names of the blocks. There are two solutions:

* Use the same group in both blocks. It is the most accurate option, and the best one in most of the models.
* Add a :block:`ContinuousToDiscrete` and a :block:`DiscreteToContinuous` block between them, with the same period. Each one has the group of the
  continuous block that it is connected to. Both solvers stop at each sample to exchange the signal.

In the second case, the period is a source of error, as the signal is only updated at the samples. The error is smaller with a shorter period, and
with the option ``first order`` in the property ``Hold`` of :block:`DiscreteToContinuous`. For example, this is the largest error in 10 seconds of an
oscillator with an amplitude of 1 and a period of 6.28 seconds, that is divided between two solvers:

.. list-table::
    :header-rows: 1
    :widths: 30 35 35

    * - Period of the exchange
      - ``zero order``
      - ``first order``
    * - 0.1 s
      - 0.61
      - 0.034
    * - 0.01 s
      - 0.049
      - 0.00034
    * - 0.001 s
      - 0.0048
      - 0.0000034

A constant or a discrete block can be connected to blocks of several groups, as its output does not change between its samples.

.. note::
    In version 0.4.0 and older, some of these models are simulated without any message, and their results are wrong.
