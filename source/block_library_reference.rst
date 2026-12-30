Basic Block Library
===================

The basic blocks are in two libraries, that are installed together:

* ``BasicBlocks`` has the low level blocks, written in C++. In a ``.pslk`` file its name is ``core_BasicBlocks``.
* ``composed_blocks`` has high level blocks written in Python. When the model is compiled, each one becomes one or more
  blocks of ``BasicBlocks``, so they need nothing else in the simulation.

The properties of each block, with their descriptions, are in its properties window in the editor.

Blocks
------

Sources
~~~~~~~

:Constant: A constant value of any type.
:Clock: The simulation time. *Composed.*
:Step: Jump from a value to another one. *Composed.*
:Ramp: Constant slope from a start time. *Composed.*
:SignalGenerator: Sine, square, triangle or sawtooth. *Composed.*
:TableSource: Signal given by a list of times and values. It can be repeated.
:FromFile: Signal given by two columns of a text file, such as a CSV. The file is read when the model is compiled. *Composed.*
:RandomNumber: Uniform or normal random numbers. The same seed always gives the same numbers.

Math
~~~~

:Adder: Sum of the inputs, each one with its gain. The number of ``Gains`` is the number of inputs.
:Gain: Product by a constant, also with matrices.
:Product: Product and division of the inputs. ``Operations`` has a character for each input: ``**/`` is
          the first one by the second one, divided by the third one.
:MinMax: Minimum or maximum of the inputs.
:MathFunction: ``exp``, ``log``, ``sqrt``, ``abs``, ``pow``, ``mod``... *Composed.*
:Trigonometry: ``sin``, ``cos``, ``atan2``, ``tanh``... *Composed.*
:Rounding: ``round``, ``floor``, ``ceil`` and ``fix``. *Composed.*
:Transpose: Transpose or conjugate transpose of a matrix. *Composed.*
:MatrixInverse: Inverse or pseudo inverse of a matrix. *Composed.*
:Reduce: Sum, product, mean, minimum, maximum, norm, trace or determinant of a matrix. Some of them also by rows or
         columns. *Composed.*

Nonlinear
~~~~~~~~~

:Saturation: Limits the signal between two values.
:DeadZone: Zero output for the inputs between two values. *Composed.*
:Relay: Switches between two values, with hysteresis.
:Quantizer: Rounds the signal to multiples of an interval. *Composed.*
:RateLimiter: Limits the slope of the signal. *Composed.*
:LookupTable: Table with one or two inputs.

Logic
~~~~~

:LogicalOperator: ``AND``, ``OR``, ``XOR``, ``NAND``, ``NOR``, ``XNOR`` and ``NOT``.
:RelationalOperator: Comparison of two signals.
:CompareToConstant: Comparison of a signal with a constant. *Composed.*
:EdgeDetector: True in the sample where the input changes. *Composed.*

Dynamic
~~~~~~~

:Integrator: Continuous integrator of a scalar or a matrix, with optional limits.
:StateSpace: Continuous or discrete linear system given by its ``A``, ``B``, ``C`` and ``D`` matrices.
:TransferFunction: Continuous or discrete linear system given by its coefficients, or its zeros and poles. *Composed.*
:PID: Continuous or discrete PID controller, with optional output limits and anti-windup. *Composed.*
:Derivative: Derivative with a first order filter. *Composed.*
:TransportDelay: Continuous signal delayed some time.
:Delay: Discrete signal delayed some samples.
:Accumulator: Sum of all the samples of the input.
:DiscreteIntegrator: Forward Euler, backward Euler or trapezoidal, with optional limits. *Composed.*

Rate
~~~~

:ContinuousToDiscrete: Samples a continuous signal.
:DiscreteToContinuous: Continuous signal from a discrete one, with a zero or first order hold.

Routing
~~~~~~~

:Switch: Selects one of its inputs with a condition on the control signal, or with the number of the input.
:PackMatrix: Matrix made of one scalar signal for each element.
:UnpackMatrix: One scalar signal for each element of a matrix.
:Concatenate: Puts several matrices together.
:Selector: Some of the rows and columns of a matrix.
:TypeConversion: Changes the type of a signal.

Sinks
~~~~~

:Display: Saves the signal in the output of the simulation.
:StopSimulation: Stops the simulation, or makes it fail with a message, when the input is true.

.. _basic-blocks-continuous-time:

Sample times
------------

The continuous blocks have a ``ContinuousSampleTimeGroup`` property, which is the number of the solver that computes
them. Blocks that are connected must be in the same group.

In the discrete blocks, a ``SampleTime`` of -1 means that it is inherited from the connected blocks.
``DiscreteIntegrator``, and the discrete forms of ``PID``, ``Derivative`` and ``RateLimiter``, have the sample time in
their equations and need its value.

Zero crossings
--------------

The blocks with corners or jumps have a ``ZeroCrossingDetection`` property, active by default. With it, the solver makes
a step exactly at each corner or jump, instead of making a big error on it or many small steps around it. It only has
effect with continuous signals.

Approximations
--------------

* The continuous ``RateLimiter`` follows the input with a first order lag, given by ``TimeConstant``.
* ``TransportDelay`` interpolates linearly between the steps of the solver. When the solver makes long steps the error
  can be large. Set the ``MaximumTimeStep`` of the solver to reduce it, as explained in
  :ref:`continuous-solvers-shared-settings`.

Adding a block
--------------

The library has a folder for each category in ``src``. The folder has a ``.cpp`` file, which registers the blocks for each
data type, and a ``.yaml`` file, with what the editor shows. To add a low level block, write its class and add it to both files.

To add a composed block, write in ``toolkit_composed_blocks_plugin`` a function that builds it with
``BlockComposition``, and add its description to the ``.pslkblp.yaml`` file next to it.
