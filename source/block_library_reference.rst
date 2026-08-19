Basic Block Library
===================

This is a first-pass list of blocks observed in the current Basic C++ library
and editor examples. The available set depends on the installed plugin bundle.

Observed blocks
---------------

* ``Accumulator``
* ``Adder``
* ``Constant``
* ``ContinuousToDiscrete``
* ``ContinuousStateSpaceSISO``
* ``ContinuousStateSpaceMIMO``
* ``Display``
* ``Gain``
* ``Integrator``
* ``PackMatrix``
* ``UnpackMatrix``

The editor exposes block properties and supported port types through Toolkit
metadata. Common properties include values, gains, sample times, continuous
sample-time groups, state-space matrices, and initial states.

Example properties
------------------

The debug model uses:

* ``Constant.Value`` for a scalar source;
* ``ContinuousStateSpaceSISO.A``, ``B``, ``C``, and ``D`` for system matrices;
* ``ContinuousStateSpaceSISO.InitialState`` for the initial state; and
* ``Display.DataType`` to select a scalar or matrix display.

.. note:: TODO: verify

   Confirm the complete block list, property names, and release availability
   before turning this page into a normative reference.
