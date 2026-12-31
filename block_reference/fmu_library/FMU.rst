Interface types
---------------

:CoSimulation:
    The FMU has its own solver. The block is discrete, with the period ``SampleTime``, and its inputs are held during each step.

:ModelExchange:
    The FMU only has the equations, and the solver of the simulation integrates its states. The block is continuous, so ``SampleTime`` has to
    be -1. Its solver is the one of ``ContinuousSampleTimeGroup``, that has to be the same as in the continuous blocks that are connected to it.
    The events of the FMU are found exactly when ``ActivateEvents`` is true in the solver, as it is by default.

:Automatic:
    The default value. It is *CoSimulation* if the FMU has it, and *ModelExchange* if not.

Variables
---------

Once the file is selected, choose the variables for the ports in ``FMUInputVariables`` and ``FMUOutputVariables``. The signals are always
``double``. The integer, boolean (0 or 1) and enumeration variables are converted. Strings and the arrays of FMI 3.0 are not supported.

The block also has a property for each parameter of the FMU, with its default value.

Loops
-----

In a feedback, at least one block must not depend on its input at the same instant, as explained in :ref:`algebraic-loops`. For an FMU, this is
what its file declares. If it does not declare anything, the outputs depend on all the inputs in *ModelExchange*, and on none in *CoSimulation*.

Requirements
------------

The package ``fmpy`` is needed in the environment of the toolkit, as explained in :ref:`optional-packages`.
