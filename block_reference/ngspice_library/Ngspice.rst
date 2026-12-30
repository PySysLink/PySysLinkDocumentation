Netlist
-------

The sources that are driven by the inputs are written with the word ``external``. The netlist also needs a ``.tran`` analysis that covers the
whole simulation, and starts at 0:

.. code-block:: text

    Transient RC circuit
    Vdrive in 0 dc 0 external
    R1 in out 1k
    C1 out 0 1u
    .tran 1u 10m
    .end

In this circuit, with ``InputSources`` as ``[Vdrive]`` and ``OutputVectors`` as ``[v(out), i(Vdrive)]``, the block has one input and two
outputs. The window of the block lists the sources and the vectors of its netlist. It can not have a ``.control`` section, because the block
controls the simulation.

Timing
------

* The block is discrete. Between two samples, the inputs are held and ngspice chooses its own steps.
* The simulation starts at the operating point with all the external sources at 0. To start from the initial conditions of the components, add
  ``uic`` to the ``.tran`` line.
* An input only changes the circuit after its sample. In a circuit without dynamics, like a voltage divider, the output has a delay of one
  sample.

The library of ngspice must be installed, as explained in :ref:`optional-packages`. To use one that is in another folder, add its path to the
``toolkit_config.yaml`` file of the model:

.. code-block:: yaml

    ngspice_library_path: /path/to/libngspice.so
