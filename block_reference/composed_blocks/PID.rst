Equations
---------

The continuous controller is, with the setpoint :math:`r` and the measurement :math:`y`:

.. math::

    u = K_p (b \, r - y) + \frac{K_i}{s} (r - y) + K_d \frac{N s}{s + N} (c \, r - y)

where :math:`N` is the ``FilterCoefficient``, :math:`b` the ``ProportionalSetpointWeight`` and :math:`c` the
``DerivativeSetpointWeight``. When the input is the error, both weights are 1.

In the discrete controller, with the sample time :math:`T`, the integral is calculated with the forward Euler method, and the
derivative with the backward Euler method:

.. math::

    u = K_p (b \, r - y) + \frac{K_i T}{z - 1} (r - y) + K_d \frac{N (z - 1)}{(1 + N T) z - 1} (c \, r - y)

Anti-windup
-----------

When the output is limited, the error can be integrated for a long time without any effect in the output. The integral grows too much,
and the controller takes a long time to react when the error changes its sign. ``AntiWindup`` selects how to avoid it:

:none:
    The integral is always calculated in the same way.

:back calculation:
    The difference between the limited output and the calculated one, multiplied by ``BackCalculationGain``, is added to the input of
    the integral.

:limit integral:
    The integral term is kept between the limits of the output.
