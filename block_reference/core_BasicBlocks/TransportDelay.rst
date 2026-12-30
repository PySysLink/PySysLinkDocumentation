Accuracy
--------

The block saves the input at the steps of the solver, and interpolates linearly between them. When the solver makes long steps the error can
be large. Set the ``MaximumTimeStep`` of the solver to reduce it, as explained in :ref:`continuous-solvers-shared-settings`. The solver never
makes a step that is longer than the delay.
