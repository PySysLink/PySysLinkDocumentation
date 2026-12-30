Bouncing Ball with an FMU
=========================

This example imports a model from an FMU, a file of the `Functional Mock-up Interface <https://fmi-standard.org/>`_ standard. Many
simulation tools can export their models with this format.

.. note::
    The full model is available in `bouncing_ball <https://github.com/PySysLink/PySysLinkExamples/tree/main/bouncing_ball>`_. The FMU and Python blocks need some of the
    :ref:`optional packages <optional-packages>`.

System Description
------------------

The ball falls from a height :math:`h` of 1 meter. Each time that it touches the ground, its speed :math:`v` changes its direction and is
multiplied by the coefficient of restitution :math:`e`:

.. math::

    \dot{h} = v, \quad \dot{v} = -g, \quad v^+ = -e \, v^- \text{ when } h = 0

The file ``BouncingBall.fmu`` is one of the `Reference FMUs <https://github.com/modelica/Reference-FMUs>`_ of the Modelica
Association.

System Model
------------

.. image:: _static/media/bouncing_ball/diagram.png
    :alt: Model with the FMU

When a file is applied in the properties of the :block:`FMU` block, the window shows its variables, and its parameters are added to the
properties:

.. image:: _static/media/bouncing_ball/ball.png
    :alt: Properties of the FMU block
    :width: 70%

- ``InterfaceType``: With ``ModelExchange``, the equations of the FMU are solved by the solver of PySysLink, that also finds the instants of the
  bounces. With ``CoSimulation``, the FMU has its own solver, and it is called with a fixed period.
- ``FMUOutputVariables``: The variables that are outputs of the block, the height and the speed.
- ``FMUParameter_e`` and ``FMUParameter_g``: The parameters of this FMU. As the other properties, they can be expressions.

The parameters are defined in ``init_script.py``. The energy after each bounce is multiplied by :math:`e^2`, so with this value half of it
is lost:

.. code-block:: python

    from math import sqrt

    restitution = sqrt(0.5)
    gravity = 1.62  # The one of the Moon

The energy for each unit of mass is calculated by a :block:`PythonBlockEmbedded` block with a function:

.. code-block:: python

    def compute_outputs(sample_time, current_time, is_minor_step, height, speed, gravity):
        return gravity * height + speed**2 / 2

Results
-------

.. image:: _static/media/bouncing_ball/height_and_speed.png
    :alt: Height and speed of the ball
    :width: 80%

The first bounce is at :math:`\sqrt{2 h / g} = 1.11` seconds, as expected. The energy is constant between the bounces, and each one of
them halves it:

.. image:: _static/media/bouncing_ball/energy.png
    :alt: Energy of the ball
    :width: 80%
