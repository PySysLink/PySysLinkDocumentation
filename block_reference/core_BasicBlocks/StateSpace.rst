Equations
---------

.. math::

    \text{Continuous:} \quad
    \begin{aligned} \dot{x} &= A x + B u \\ y &= C x + D u \end{aligned}
    \qquad \qquad
    \text{Discrete:} \quad
    \begin{aligned} x_{k+1} &= A x_k + B u_k \\ y_k &= C x_k + D u_k \end{aligned}

For a system with several inputs or outputs, set ``DataType`` to ``matrix<double>``. The input and the output are then columns with all the
signals, that can be built with :block:`PackMatrix` and separated with :block:`UnpackMatrix`. There is an example on
:doc:`/continuous_systems`, that also shows how to get the matrices from the ``python-control`` package.
