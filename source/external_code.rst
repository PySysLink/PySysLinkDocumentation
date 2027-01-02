External Code and Co-Simulation
===============================

A model can have blocks that execute code written by the user, or a system that is simulated by another program. They are used as any other block,
and any number of them can be combined in the same model.

.. list-table::
    :header-rows: 1
    :widths: 20 38 22 20

    * - To use
      - When
      - Blocks
      - Example
    * - Python
      - Calculations or controllers that are not easy to draw, and prototypes
      - :block:`PythonBlockEmbedded`, :block:`PythonFileBlock`
      - :doc:`example_embedded_code`
    * - C++
      - Code that is executed in all the steps of the solver, or that already exists
      - :block:`CppBlockEmbedded`, :block:`CMakeBlock`, :block:`CppBlockEmbeddedContinuous`, :block:`CMakeBlockContinuous`
      - :doc:`example_embedded_code`
    * - Julia
      - Numerical algorithms, and systems that are easier to write as differential equations
      - :block:`JuliaBlockEmbedded`, :block:`JuliaFileBlock`, :block:`JuliaBlockEmbeddedContinuous`, :block:`JuliaFileBlockContinuous`
      - :doc:`example_inverted_pendulum`
    * - FMU
      - Models exported from other simulation tools
      - :block:`FMU <fmu_library/FMU>`
      - :doc:`example_bouncing_ball`
    * - Ngspice
      - Electronic circuits
      - :block:`Ngspice <ngspice_library/Ngspice>`
      - :doc:`example_rlc_circuit`
    * - GHDL
      - Digital designs in VHDL
      - :block:`GHDL <ghdl_library/GHDL>`
      - :doc:`example_vhdl_filter`
    * - OPC UA
      - Exchange of variables with other programs, such as a PLC or a SCADA
      - :block:`OPCUAServer`, :block:`ReadValue`, :block:`WriteValue`
      - In the page of the block

The page of each block describes its code or its files, and its limits. Most of them need the :ref:`optional packages <optional-packages>`.

Using an External Block
-----------------------

1. Add the block, from the category *External* of the palette.
2. Double click on it and write its code, or select its file. The paths are relative to the folder of the model.
3. Click on **Apply**. The window shows the information of the file, such as the variables of an FMU, the sources of a netlist or the ports of
   a VHDL entity.
4. Choose the ports and the sample time, and apply the changes. The parameters of an FMU are also added to its properties.

The files are read again each time that the model is compiled. After editing one of them, run the simulation again.

Sample Time
-----------

Each tool advances its own simulation, and exchanges its values with the model at certain instants:

.. list-table::
    :header-rows: 1
    :widths: 40 60

    * - Block
      - Sample time
    * - Python, C++ and Julia
      - Discrete, or continuous if ``SampleTime`` is ``-1`` and the connected blocks are continuous
    * - C++ and Julia with continuous states
      - Continuous. Their derivatives are integrated by the solver of the simulation
    * - FMU of the type *ModelExchange*
      - Continuous. Its equations are solved by the solver of the simulation
    * - FMU of the type *CoSimulation*
      - Discrete. The FMU has its own solver
    * - Ngspice
      - Discrete. Between two samples, Ngspice uses its own steps
    * - GHDL
      - Discrete. Each sample is a clock cycle
    * - OPC UA
      - The one of the connected blocks, which has to be discrete

In the discrete ones, the inputs are constant between two samples, and the changes of an output are only seen in the next sample. So the period has to be
short compared to the dynamics of the system. To check it, divide it by two and compare the results.

.. warning::
    In continuous time, the solver calls the block several times in each step, and it can discard a step and repeat it with a shorter duration.
    The code must depend only on its inputs and the time. If it keeps a state, use a discrete sample time, or one of the blocks with continuous states.

If the code changes suddenly with its inputs, for example with an ``if``, a continuous block can also define the function of its zero crossings, so
that the solver makes a step at the change. It is described in :block:`PythonBlockEmbedded`, :block:`CppBlockEmbedded` and
:block:`JuliaBlockEmbedded`.

Parameters
----------

The code can not use the variables of the initialization script directly. They are given in the properties of the block:

:Python:
    The property ``Parameters`` is a dictionary, such as ``{"kp": Kp}``, that is received by the class of the block.

:Julia:
    The property ``Parameters`` is a dictionary, such as ``{"kp": Kp}``, and the code uses ``p.kp``.

:C++:
    Add an input to the block, and connect a :block:`Constant` with the variable.

:FMU:
    Each parameter of the FMU is a property of the block.

:GHDL:
    The list ``Generics``, such as ``LENGTH=${n}``.

:Ngspice:
    Add an external source to the netlist, and connect a :block:`Constant` to it. The component values are fixed in the netlist.

.. warning::
    These blocks execute code with the permissions of the user. Before simulating a model of someone else, read its code and its initialization
    script, which is also executed when the model is opened in the editor.
