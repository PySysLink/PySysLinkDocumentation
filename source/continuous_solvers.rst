Supported Continuous Solvers
==============================

This is the set of continuous solvers currently recognized by the factory logic in ``SolverFactory.cpp`` and the simulation setup in ``SimulationManager.cpp``.

.. _continuous-solvers-odeint:

Odeint Solver Family
--------------------

**Type:** ``"odeint"``

Adaptive solver family based on `Boost.Odeint <https://headmyshoulder.github.io/odeint-v2/>`_ controlled steppers.

Supported Controllers
~~~~~~~~~~~~~~~~~~~~~

:runge_kutta_cash_karp54:
    Embedded Cash-Karp RK 5(4) method. Good general-purpose adaptive explicit ODE solver.

:runge_kutta_dopri5:
    Dormand-Prince RK 5(4) method. Common high-accuracy adaptive explicit solver.

:runge_kutta_fehlberg78:
    Fehlberg RK 7(8) method. Higher-order adaptive explicit solver.

:rosenbrock4_controller:
    Rosenbrock 4 implicit solver. Good choice for stiff systems.

Configuration Parameters
~~~~~~~~~~~~~~~~~~~~~~~~

:Type:
    Must be ``"odeint"``.

:ControlledSolver:
    One of the controller names listed above.

:AbsoluteTolerance:
    Absolute error tolerance. **Default:** ``1e-8``

:RelativeTolerance:
    Relative error tolerance. **Default:** ``1e-8``

.. _continuous-solvers-euler-forward:

Euler Forward Solver
--------------------

**Type:** ``"EulerForward"``

Simple explicit forward Euler integrator.

Description
~~~~~~~~~~~

- First-order explicit integrator
- Best suited for simple cases or when low accuracy is acceptable
- No additional configuration parameters required beyond the common shared settings

.. _continuous-solvers-euler-backward:

Euler Backward Solver
---------------------

**Type:** ``"EulerBackward"``

Implicit backward Euler method for stiff problems.

Description
~~~~~~~~~~~

- First-order implicit solver
- Useful for stiff problems where explicit methods may be unstable
- Uses fixed-point / Newton-like iterative solve for each step

Configuration Parameters
~~~~~~~~~~~~~~~~~~~~~~~~

:Type:
    Must be ``"EulerBackward"``.

:MaximumIterations:
    Maximum number of iterations for the implicit solve per step. **Default:** ``50``

:Tolerance:
    Convergence tolerance for the implicit iterative solve. **Default:** ``1e-6``

.. _continuous-solvers-shared-settings:

Shared Continuous-Solver Settings
----------------------------------

The following parameters are read by the simulation manager for each continuous sample-time group before creating the solver. These settings apply to all solver types.

:FirstTimeStep:
    Initial integration step size. **Default:** ``1e-6``

:ActivateEvents:
    Enables event detection during integration. **Default:** ``true``

:EventTolerance:
    Maximum time between an event and the time hit made for it. **Default:** ``1e-6``

:MaximumTimeStep:
    Longest step of the solver. Useful when the solver could go over a short change of a signal, and with
    ``TransportDelay`` blocks. **Default:** no limit

Supported Controllers Summary
-----------------------------

.. list-table::
   :header-rows: 1
   :widths: 25 75

   * - Solver Family
     - Supported Controllers
   * - ``odeint``
     - ``runge_kutta_cash_karp54``, ``runge_kutta_dopri5``, ``runge_kutta_fehlberg78``, ``rosenbrock4_controller``
   * - ``EulerForward``
     - None (no solver-specific configuration required)
   * - ``EulerBackward``
     - None (no solver-specific controllers, but see configuration parameters above)
