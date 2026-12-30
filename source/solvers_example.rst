Solver Implementation and Testing
=================================

This tutorial demonstrates how to configure and test different continuous solvers in PySysLink using a simple feedback system example. We'll explore :ref:`continuous-solvers-euler-forward` and :ref:`continuous-solvers-euler-backward` solvers, examining their stability properties and implementation differences.

See :doc:`continuous_solvers` for the complete list of supported solvers and their configuration parameters.

.. note::
    The full code for this example is available in `solvers <https://github.com/PySysLink/PySysLinkExamples/tree/main/solvers>`_.

System Description
------------------

We'll test solvers using a simple first-order feedback system based on the state equation:

.. math::

    \frac{dx}{dt} = Ax, \quad x(0) = 1

where :math:`A` is a scalar gain parameter. This system has the exact solution :math:`x(t) = e^{At}`.

For stable systems, :math:`A < 0`. We'll test with :math:`A = -20` to demonstrate how different solvers handle varying dynamics.

System Model
~~~~~~~~~~~~

The system is built using integrator and gain blocks in a feedback configuration:

.. image:: _static/media/solvers_example/system_diagram.png
    :alt: Feedback system with integrator and gain
    :align: center


The model topology consists of:

- **Integrator block**: Integrates :math:`\frac{dx}{dt}` to produce :math:`x`
- **Gain block**: Produces feedback signal :math:`\frac{dx}{dt} = A \cdot x`
- **Initial condition**: :math:`x(t=0) = 1`

.. note:: 

    Configure the initial condition on the integrator blocks properties.

Configuration
-------------

Simulation Options
~~~~~~~~~~~~~~~~~~

Solvers are configured through the ``SolversConfiguration`` section in the ``simulation_options.yaml`` file. Only the options that are different from their default values are needed. Each continuous sample-time group gets its own solver configuration. Let's create a configuration that tests both Euler Forward and Euler Backward on different sample-time groups:

.. code-block:: yaml

    StopTime: 2

    SolversConfiguration:
        1:
            Type[string]: EulerForward
            FirstTimeStep[double]: 0.1
            ActivateEvents[bool]: false
        2:
            Type[string]: EulerBackward
            FirstTimeStep[double]: 0.1
            ActivateEvents[bool]: false

.. note::
    
    The ``default:`` sample time group is used when no specific solver is configured for a given continuous sample-time group. If no ``default:`` solver is given, it is ``odeint``, with the ``runge_kutta_dopri5`` stepper.

Configuration Parameters Explained
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

:Type:
    Specifies which solver to use. Supported types: ``EulerForward``, ``EulerBackward``, ``odeint``.

:FirstTimeStep:
    Initial integration step size (:math:`h`). This is crucial for stability and accuracy. For solvers with fixed step size (such as ``EulerForward`` and ``EulerBackward``), it defines the overall integration step time.

:ActivateEvents:
    Enables event detection during integration (set to ``false`` for this example).

For additional parameters specific to each solver type, refer to :doc:`continuous_solvers`.

Testing Euler Forward with Stable Configuration
-----------------------------------------------

Stability Analysis
~~~~~~~~~~~~~~~~~~

For the system :math:`\frac{dx}{dt} = Ax`, the Euler Forward method approximates:

.. math::

    x_{k+1} = x_k + h \cdot A x_k = (1 + hA) x_k

The discrete system is stable when :math:`|1 + hA| < 1`.

For :math:`A < 0`, this requires:

.. math::

    -1 < 1 + hA < 1 \quad \Rightarrow \quad h < -\frac{2}{A}

**Example**: With :math:`A = -0.5`:

- Stability bound: :math:`h < 4`
- Safe step size: :math:`h = 0.1`

**Example**: With :math:`A = -20`:

- Stability bound: :math:`h < 0.1`
- Safe step size: :math:`h = 0.01`
- Unsafe step size: :math:`h = 0.15` (the oscillations grow and the solution diverges)

Simulation Configuration
~~~~~~~~~~~~~~~~~~~~~~~~

Create a model with:

- Integrator block in continuous sample-time group 1 (uses Euler Forward)
- Gain value: ``-20``
- Time step: ``0.01``

Behavior with :math:`A = -20` and :math:`h = 0.01`:

.. image:: _static/media/solvers_example/euler_forward_stable.png
    :alt: Euler Forward stable solution
    :align: center
    :width: 80%

The ``Reference`` is almost the exact solution, calculated with a much smaller step. The ``Euler Forward`` approximation is below it, and the ``Euler Backward`` one, with the same step, is above. Reducing the step size gives a lower error on the approximation.

Testing Euler Backward
----------------------

The Euler Backward (implicit) method approximates:

.. math::

    x_{k+1} = x_k + h \cdot A x_{k+1} \quad \Rightarrow \quad x_{k+1} = \frac{x_k}{1 - hA}

This is unconditionally stable for :math:`A < 0` (always stable regardless of step size).

Configuration
~~~~~~~~~~~~~

Create a second simulation with:

- Integrator block in continuous sample-time group 2 (uses Euler Backward)
- Gain value: ``-20``
- Time step: ``0.15``

.. image:: _static/media/solvers_example/euler_backward_stable.png
    :alt: Euler Backward stable solution
    :align: center
    :width: 80%

With such a large step size, the result of ``Euler Backward`` is not very good, but stable nevertheless. ``Euler Forward`` keeps the step of ``0.01`` in this plot.

Comparison: Forward vs. Backward
--------------------------------

By assigning different integrators to different sample-time groups, we can run both solvers in parallel on the same system and compare. The group is the ``ContinuousSampleTimeGroup`` property of each integrator. The third system is the reference, with a step of 0.001:

.. image:: _static/media/solvers_example/comparison_setup.png
    :alt: Euler Forward vs Backward comparison setup
    :align: center

With :math:`A = -20` and :math:`h = 0.08` (near stability boundary for ``Euler Forward``):

.. image:: _static/media/solvers_example/euler_comparison.png
    :alt: Euler Forward vs Backward comparison
    :align: center
    :width: 80%


Key observations:

- **Accuracy**: Both methods are first-order, but Backward tends to be slightly more accurate for this system.
- **Stability**: Backward is more forgiving for larger step sizes.
- **Computational cost**: Forward is faster (explicit), Backward requires iterative solve (implicit).

Testing Stability Limits
------------------------

Edge Case: Maximum Step Size for Euler Forward
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

With :math:`A = -20` and :math:`h = 0.1` (at stability boundary for ``Euler Forward``):

.. image:: _static/media/solvers_example/euler_forward_edge.png
    :alt: Euler Forward at stability boundary
    :align: center
    :width: 80%

The ``Euler Forward`` solver is in critical stability, with a sustained oscillation. The ``Euler Backward`` keeps being stable.

Unstable Case: Euler Forward Exceeds Stability Bound
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

With :math:`A = -20` and :math:`h = 0.102` (exceeding boundary for ``Euler Forward``):

.. image:: _static/media/solvers_example/euler_forward_unstable.png
    :alt: Euler Forward unstable divergence
    :align: center
    :width: 80%

``Euler Forward`` becomes unstable, growing exponentially.


Conclusions
-----------

This example demonstrates how PySysLink is capable of using different explicit or implicit solvers for numeric integration. It has the advantage of being able to use different solvers for different parts of a model,
allowing different optimizations on stability, accuracy or compute time, and also allowing comparisons such as the ones above.

See :doc:`continuous_solvers` for the complete reference and additional solver options.


.. note::

    This example is based on a lecture of Dr. I. Arredondo of EHU. Many thanks to him.
