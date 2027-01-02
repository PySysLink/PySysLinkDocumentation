Inverted Pendulum in Julia
==========================

This example swings a pendulum up with the movement of a cart, and balances it there. The equations of the system and its controller are
written in Julia.

.. note::
    The full model is available in `inverted_pendulum <https://github.com/PySysLink/PySysLinkExamples/tree/main/inverted_pendulum>`_. The Julia blocks need some of the
    :ref:`optional packages <optional-packages>`.

System Description
------------------

A cart of mass :math:`M` has a pendulum with a mass :math:`m` at a distance :math:`L`. The force :math:`F` pushes the cart. The angle :math:`\theta` is zero when
the pendulum is up, and :math:`p` is the position of the cart:

.. math::

    \ddot{p} = \frac{F + m \sin \theta \, (L \dot{\theta}^2 - g \cos \theta)}{M + m \sin^2 \theta}, \quad
    \ddot{\theta} = \frac{g \sin \theta - \ddot{p} \cos \theta}{L}

The controller only measures the position and the angle, every 0.01 seconds.

System Model
------------

.. image:: _static/media/inverted_pendulum/diagram.png
    :alt: Model with the controller and the cart with the pendulum

The system is continuous and the controller is discrete, so the signals between them go through :block:`ContinuousToDiscrete` and
:block:`DiscreteToContinuous` blocks.

The parameters are in a dictionary of ``init_script.py``. The property ``Parameters`` of the two Julia blocks is ``parameters``, and their code receives the
values as ``p.cart_mass``, ``p.length`` and so on:

.. code-block:: python

    # A cart with a pendulum, that starts almost hanging down. The angle is 0 when the pendulum is up
    initial_angle = 3.0  # rad
    sample_time = 0.01   # s

    # They are received by the Julia code as p.cart_mass, p.length...
    parameters = {
        "cart_mass": 1.0,       # kg
        "pendulum_mass": 0.2,   # kg
        "length": 0.5,          # m
        "gravity": 9.81,        # m/s^2
        "initial_angle": initial_angle,
        "sample_time": sample_time,
    }

Cart and Pendulum
~~~~~~~~~~~~~~~~~

The :block:`JuliaBlockEmbeddedContinuous` block has its code in its properties. ``derivatives`` has the equations of the system, and the solver
integrates them:

.. code-block:: julia

    # x has the states: position and speed of the cart, and angle and angular speed of the pendulum
    function derivatives(x, u, t, p)
        _, speed, angle, angular_speed = x
        M, m, L, g = p.cart_mass, p.pendulum_mass, p.length, p.gravity
        s, c = sincos(angle)
        acceleration = (u[1] + m * s * (L * angular_speed^2 - g * c)) / (M + m * s^2)
        return [speed, acceleration, angular_speed, (g * s - acceleration * c) / L]
    end

    compute_outputs(x, u, t, p) = (x[1], x[3])

.. image:: _static/media/inverted_pendulum/cart.png
    :alt: Properties of the JuliaBlockEmbeddedContinuous block
    :width: 60%

- ``InitialState``: The initial value of each state, in the order of ``x``. They can be expressions, such as ``initial_angle``.
- ``OutputPortTypes``: The block has two outputs, so ``compute_outputs`` returns a tuple with two values.
- ``DirectFeedthrough``: It is disabled, because the outputs only depend on the states and not on the force.

Controller
~~~~~~~~~~

The code of the controller is longer, so it is in the file ``controller.jl``, that is used by a :block:`JuliaFileBlock` block:

.. image:: _static/media/inverted_pendulum/controller.png
    :alt: Properties of the JuliaFileBlock block
    :width: 60%

The function ``init`` is called once, at the start of the simulation. It calculates the gain of an LQR controller from the linear equations near the top,
and creates the object that keeps the memory of the block:

.. code-block:: julia

    mutable struct Controller
        K::Matrix{Float64}   # Gain of the LQR controller
        position::Float64    # Last measurements
        angle::Float64
    end

    function init(p)
        M, m, L, g = p.cart_mass, p.pendulum_mass, p.length, p.gravity
        # The equations of the system near the top, where x is [position, speed, angle, angular speed]
        A = [0.0 1.0 0.0 0.0
             0.0 0.0 -m*g/M 0.0
             0.0 0.0 0.0 1.0
             0.0 0.0 (M+m)*g/(M*L) 0.0]
        B = [0.0; 1/M; 0.0; -1/(M*L);;]
        K = lqr(A, B, Diagonal([1.0, 1.0, 10.0, 1.0]), [0.1;;])
        return Controller(K, 0.0, p.initial_angle)
    end

The function ``lqr`` is also in the file. It solves the Riccati equation with the eigenvectors of a matrix, using the module ``LinearAlgebra`` of Julia.
:doc:`example_riccati_equation` solves the same kind of equation with blocks.

``compute_outputs`` is called at each sample. The speeds are not measured, so they are calculated from the previous measurements, that are fields
of ``self``:

.. code-block:: julia

    function compute_outputs(self, u, t, p)
        position, angle = u
        speed = (position - self.position) / p.sample_time
        angular_speed = (angle - self.angle) / p.sample_time
        self.position, self.angle = position, angle

        angle = rem2pi(angle, RoundNearest)   # Between -pi and pi
        if abs(angle) < 0.5
            return -(self.K * [position, speed, angle, angular_speed])[1]
        end
        return swing_up(position, speed, angle, angular_speed, p)
    end

When the pendulum is far from the top, ``swing_up`` calculates the force that gives to the pendulum the energy that it needs to reach it.

Results
-------

.. image:: _static/media/inverted_pendulum/movement.png
    :alt: Position of the cart and angle of the pendulum
    :width: 80%

The cart moves 1.6 meters to one side, and the pendulum swings backwards first and then goes up. After 1.5 seconds it is at less than 0.5 radians from the top, and
the LQR controller balances it while it returns the cart to the center.

.. image:: _static/media/inverted_pendulum/force.png
    :alt: Force of the controller
    :width: 80%

The jump of the force at 1.5 seconds is the change between the two parts of the controller.

Change ``initial_angle`` to start from another position. With ``3.14159`` the pendulum is almost in equilibrium, and it needs more time to start moving.
