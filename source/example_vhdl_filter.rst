Digital Filter in VHDL
======================

This example simulates a moving average filter written in VHDL, using `GHDL <https://ghdl.github.io/ghdl/>`_. In this way a digital
design can be tested with the signals of a model.

.. note::
    The full model is available in `vhdl_filter <https://github.com/PySysLink/PySysLinkExamples/tree/main/vhdl_filter>`_. It needs GHDL, described in the
    :ref:`optional packages <optional-packages>`.

System Description
------------------

The filter keeps the last :math:`N` samples, and its output is their average:

.. math::

    y_k = \frac{1}{N} \sum_{j=1}^{N} u_{k-j}

The entity in ``moving_average.vhd`` works with integers of 12 bits, and only accepts a new sample if ``enable`` is active:

.. code-block:: vhdl

    entity moving_average is
        generic (LENGTH_BITS : positive := 2);
        port (
            clk     : in  std_logic;
            rst_n   : in  std_logic;
            enable  : in  std_logic;
            sample  : in  signed(11 downto 0);
            average : out signed(11 downto 0)
        );
    end entity;

System Model
------------

.. image:: _static/media/vhdl_filter/diagram.png
    :alt: Model with the VHDL filter

When the file is applied in the properties of the :block:`GHDL <ghdl_library/GHDL>` block, its ports are read from the entity. The window shows the signal type of
each one:

.. image:: _static/media/vhdl_filter/filter.png
    :alt: Properties of the GHDL block
    :width: 70%

- ``VhdlFiles``: The files of the design, in order of compilation.
- ``Generics``: Values for the generics of the entity. With ``LENGTH_BITS=3``, the filter has 8 samples.
- ``ClockPort`` and ``ResetPort``: These ports are not inputs of the block, because it generates them. The reset is active for ``ResetCycles`` cycles at the start
  of the simulation, and here its active level is 0.
- ``SampleTime``: The period of the clock.

The ``enable`` port is a ``std_logic``, that needs a ``bool`` signal. A :block:`CompareToConstant` block gets it from a square signal.

Results
-------

.. image:: _static/media/vhdl_filter/signals.png
    :alt: Input and output of the filter
    :width: 80%

The output follows the input with the delay of the filter. When ``enable`` is not active, from 0.76 to 1 seconds, the samples are not
accepted and the output keeps its last value.
