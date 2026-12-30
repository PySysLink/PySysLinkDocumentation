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
    The number of the solver that computes a continuous block. Blocks that are connected must be in the same group.

:ZeroCrossingDetection:
    Active by default in the blocks with corners or jumps. The solver makes a step exactly at each one of them, instead of making a big
    error on it or many small steps around it. It only has effect with continuous signals.

Alphabetical index
------------------

.. include:: blocks/alphabetical.inc

Adding a block
--------------

The basic blocks are in two libraries, that are installed together:

* ``BasicBlocks`` has the low level blocks, written in C++. In a ``.pslk`` file its name is ``core_BasicBlocks``.
* ``composed_blocks`` has high level blocks written in Python. When the model is compiled, each one becomes one or more
  blocks of ``BasicBlocks``, so they need nothing else in the simulation.

The first one has a folder for each category in ``src``. The folder has a ``.cpp`` file, which registers the blocks for each
data type, and a ``.yaml`` file, with what the editor shows. To add a low level block, write its class and add it to both files.

To add a composed block, write in ``toolkit_composed_blocks_plugin`` a function that builds it with
``BlockComposition``, and add its description to the ``.pslkblp.yaml`` file next to it.
