Pendulum
========

This example simulates a pendulum that is launched with enough speed to make some full turns. It is a nonlinear system with few blocks, and its
scope has a custom plot.

.. note::
    The full model is available in `pendulum <https://github.com/PySysLink/PySysLinkExamples/tree/main/pendulum>`_.

System Description
------------------

The angle :math:`\theta` is zero when the pendulum hangs down. Its acceleration depends on the gravity :math:`g`, the length :math:`L` and the friction
coefficient :math:`b`:

.. math::

    \ddot{\theta} = -\frac{g}{L} \sin \theta - b \, \dot{\theta}

System Model
------------

.. image:: _static/media/pendulum/diagram.png
    :alt: Model of the pendulum

The model is drawn from the equation. Two :block:`Integrator` blocks calculate the speed and the angle from the acceleration, and the
:block:`Adder` calculates the acceleration from them, with two negative gains. The sine is a :block:`Trigonometry` block, and the text with the equation is
a :block:`note`.

The parameters are defined in ``init_script.py``. The ``InitialValue`` of the integrator of the speed is ``initial_speed``:

.. code-block:: python

    # A damped pendulum, that starts hanging down with enough speed to make some full turns
    gravity = 9.81      # m/s^2
    length = 1.0        # m
    friction = 0.3      # 1/s
    initial_speed = 10.0  # rad/s

Results
-------

The property ``CustomPlot`` of the :block:`scope` is active, so its plot is drawn by a script. It shows the speed against the angle, instead of both signals
against the time:

.. image:: _static/media/pendulum/phase_portrait.png
    :alt: Speed of the pendulum against its angle
    :width: 80%

Without friction, the pendulum would follow one of the gray lines, where the energy is constant. The closed ones are oscillations, and the open ones are
full turns. To reach the top from the lowest point, it needs a speed of :math:`2 \sqrt{g / L} = 6.3` rad/s. It starts with 10 rad/s, and it loses energy in
each turn. After two turns it can not reach the top again, and it oscillates until it stops.

Change ``initial_speed`` and ``friction`` in ``init_script.py`` to get a different number of turns.
