Solvers
=======

The continuous blocks are calculated by a solver, which integrates their states step by step. Its options are in ``SolversConfiguration``, in the
:doc:`simulation options <simulation_options>`:

.. code-block:: yaml

    SolversConfiguration:
      default:
        Type[string]: odeint
        ControlledSolver[string]: rosenbrock4_controller

These are the available solvers. :doc:`simulation` explains how to choose one, and they are compared in :doc:`solvers_example`.

.. list-table::
   :header-rows: 1
   :widths: 22 34 14 14 16

   * - Type
     - ControlledSolver
     - Order
     - Step
     - Method
   * - ``odeint``
     - ``runge_kutta_dopri5`` (default)
     - 5(4)
     - Variable
     - Explicit
   * - ``odeint``
     - ``runge_kutta_cash_karp54``
     - 5(4)
     - Variable
     - Explicit
   * - ``odeint``
     - ``runge_kutta_fehlberg78``
     - 7(8)
     - Variable
     - Explicit
   * - ``odeint``
     - ``rosenbrock4_controller``
     - 4
     - Variable
     - Implicit
   * - ``EulerForward``
     -
     - 1
     - Fixed
     - Explicit
   * - ``EulerBackward``
     -
     - 1
     - Fixed
     - Implicit

.. _continuous-solvers-odeint:

Odeint Solver Family
--------------------

**Type:** ``odeint``

Adaptive solver family based on `Boost.Odeint <https://headmyshoulder.github.io/odeint-v2/>`_ controlled steppers. The solver estimates the
error of each step from the tolerances. If it is too large, the step is repeated with a shorter one, and if it is small the next step is longer.

:runge_kutta_dopri5:
    Dormand-Prince RK 5(4) method. It is appropriate for most of the systems, like ``ode45`` of MATLAB.

:runge_kutta_cash_karp54:
    Embedded Cash-Karp RK 5(4) method. Similar to the previous one.

:runge_kutta_fehlberg78:
    Fehlberg RK 7(8) method. Higher order, for smooth systems with small tolerances.

:rosenbrock4_controller:
    Rosenbrock 4 implicit solver, for stiff systems. Each step needs the Jacobian of the system, which is calculated numerically, so it takes more time
    when there are many states.

``ControlledSolver[string]``
    One of the names of the list above. **Default:** ``runge_kutta_dopri5``

``AbsoluteTolerance[double]``
    Absolute error tolerance. **Default:** ``1e-8``

``RelativeTolerance[double]``
    Relative error tolerance. **Default:** ``1e-8``

.. _continuous-solvers-euler-forward:

Euler Forward Solver
--------------------

**Type:** ``EulerForward``

Simple explicit forward Euler integrator, best suited for simple cases or when low accuracy is acceptable. It has a fixed step, the one of
``FirstTimeStep``, and no other options of its own.

.. _continuous-solvers-euler-backward:

Euler Backward Solver
---------------------

**Type:** ``EulerBackward``

Implicit backward Euler method for stiff problems, where the explicit methods may be unstable. It has a fixed step, the one of ``FirstTimeStep``, and
it solves the equation of each step with the Newton method.

``MaximumIterations[double]``
    Maximum number of iterations of each step. If they are not enough, there is a warning and the simulation continues with the last result.
    **Default:** ``50``

``Tolerance[double]``
    The iterations end when no state changes more than this value. **Default:** ``1e-6``

.. _continuous-solvers-shared-settings:

Shared Settings
---------------

These options are for all the solvers:

``FirstTimeStep[double]``
    First step, in seconds. The solvers with a fixed step use it during all the simulation, so they need a larger one. **Default:** ``1e-6``

``MaximumTimeStep[double]``
    Longest step of the solver. Useful when the solver could go over a short change of a signal, and with :block:`TransportDelay` blocks.
    **Default:** no limit

``ActivateEvents[bool]``
    Find the instants when a block changes suddenly, such as a switch or a saturation, and make a step there. **Default:** ``true``

``EventTolerance[double]``
    Maximum time between an event and the step that is made for it. **Default:** ``1e-6``

In all the solvers, a step is shorter if there is a sample of a connected discrete block, or an instant that is known before, such as the one of
a :block:`Step`, before its end.

Several Solvers
---------------

Each number of ``ContinuousSampleTimeGroup`` is an independent solver. The options with the number of a group are only for that group, and the other ones
use ``default``. The blocks of different groups can not be connected directly, as explained in :ref:`several-solvers`.
