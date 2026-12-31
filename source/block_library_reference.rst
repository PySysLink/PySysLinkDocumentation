Block Library
=============

These are the blocks that are installed with PySysLink, in the same categories as the palette of the editor. Each block has a page with its
description, its ports and its properties, that are also shown in the properties window of the editor.

.. include:: blocks/categories.inc

.. _blocks-data-types:

Data types
----------

Many blocks have a ``DataType`` property with the type of their signals, that are described in :doc:`signals_and_ports`. Some blocks only
support a part of the types of the list, and the simulation shows an error with the other ones.

.. _basic-blocks-continuous-time:

Sample times
------------

These properties are described in :doc:`time`:

:SampleTime:
    The period of a discrete block, in seconds. With -1, it is inherited from the connected blocks. :block:`DiscreteIntegrator`, and the
    discrete forms of :block:`PID`, :block:`Derivative` and :block:`RateLimiter`, have the sample time in their equations and need its value.

:ContinuousSampleTimeGroup:
    The number of the solver that computes a continuous block. Two blocks that are connected must be in the same
    group, as explained in :ref:`several-solvers`.

:ZeroCrossingDetection:
    Active by default in the blocks with corners or jumps. The solver makes a step exactly at each one of them, instead of making a big
    error on it or many small steps around it. It only has effect with continuous signals.

Alphabetical index
------------------

.. include:: blocks/alphabetical.inc

Adding a block
--------------

:doc:`creating_blocks` explains how to add your own blocks, and :doc:`contributing` how to add one to these libraries.
