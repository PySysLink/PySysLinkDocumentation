RLC Circuit with Ngspice
========================

This example simulates an electric circuit with `Ngspice <https://ngspice.sourceforge.io/>`_, that is connected to other blocks of
PySysLink.

.. note::
    The full model is available in `rlc_circuit <https://github.com/PySysLink/PySysLinkExamples/tree/main/rlc_circuit>`_. It needs the Ngspice library, described in the
    :ref:`optional packages <optional-packages>`.

System Description
------------------

The circuit has a resistor, an inductor and a capacitor in series, with a voltage source :math:`v_s`. The current :math:`i` and the
voltage of the capacitor :math:`v_C` are given by:

.. math::

    L \frac{di}{dt} = v_s - R i - v_C, \quad C \frac{dv_C}{dt} = i

It is defined in the netlist ``rlc.cir``, a text file that can be written by hand or exported by a schematic editor:

.. code-block:: text

    Series RLC circuit with a resonance of 1000 rad/s
    Vsource in 0 dc 0 external
    R1 in middle 5
    L1 middle out 10m
    C1 out 0 100u
    .tran 5u 35m 0 5u
    .end

The source ``Vsource`` is ``external``: its value is not in the netlist, because it is an input of the block. The ``.tran`` line has the
time step of the circuit and the duration of its simulation, that has to be longer than the one of the model.

System Model
------------

.. image:: _static/media/rlc_circuit/diagram.png
    :alt: Model with the circuit

Double click on the :block:`Ngspice <ngspice_library/Ngspice>` block to select the netlist and its ports. When the netlist is applied, the window shows its content,
with the sources and the vectors that can be used:

.. image:: _static/media/rlc_circuit/circuit.png
    :alt: Properties of the Ngspice block
    :width: 70%

- ``InputSources``: The external sources, that become the inputs of the block.
- ``OutputVectors``: The results of the circuit that become its outputs. Here, the voltage of the node ``out`` and the current of the inductor.
- ``SampleTime``: The values are exchanged between the circuit and the rest of the model with this period, 0.1 ms. The solver of Ngspice can use
  smaller steps.

The other blocks calculate the power of the resistor, :math:`R i^2`, with a :block:`Product` and a :block:`Gain`.

Results
-------

The source is a sine of 100 Hz and 5 V, with an offset of 1 V:

.. image:: _static/media/rlc_circuit/voltage_and_current.png
    :alt: Voltage of the capacitor and current of the circuit
    :width: 80%

The frequency is close to the resonance of the circuit, :math:`1 / (2 \pi \sqrt{L C}) = 159` Hz, so the amplitude in the capacitor is
larger than the one of the source. The power has the double of the frequency:

.. image:: _static/media/rlc_circuit/power.png
    :alt: Power of the resistor
    :width: 80%

.. note::
    At the end of the simulation, two messages say that Ngspice was interrupted. They are normal, because the circuit had time left
    to simulate.
