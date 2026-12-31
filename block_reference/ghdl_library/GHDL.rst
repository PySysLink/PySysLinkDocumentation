Ports
-----

The ports of the block are the ones of the entity, in the same order. The clock and the reset are not shown, since the block controls them.

.. list-table::
    :header-rows: 1
    :widths: 55 45

    * - VHDL type
      - Type of the signal
    * - ``boolean``, ``bit``, ``std_logic``
      - ``bool``
    * - ``bit_vector``, ``std_logic_vector``
      - ``matrix<bool>`` with one row
    * - ``unsigned``, ``signed``, ``integer``, ``natural``, ``positive``
      - ``double``

The numeric inputs are rounded to the nearest integer. A value that does not fit in its port is an error, so use a :block:`Saturation` block
before it if this can happen. They can have up to 53 bits, as the signals are of type ``double``.

The ports of type ``inout``, ``real`` and records are not supported. For a design that has them, write another entity that contains it and
converts its ports.

Timing
------

Each sample is a clock cycle. The inputs of a sample are applied before the rising edge of the clock, and the outputs of the next sample are
the ones after that edge. So all the outputs have a delay of one sample, also the ones that do not have a register.

An output with bits that are not 0 or 1 is an error, except in the first sample. To avoid it, use a reset or give initial values to the
registers. The messages of ``report`` and ``assert`` are shown in the log of the simulation, and an assertion with the severity ``failure``
stops it.

GHDL must be installed, as explained in :ref:`optional-packages`. The design is compiled in the folder ``build/ghdl``, next to the model.
