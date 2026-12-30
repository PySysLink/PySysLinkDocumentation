Equations
---------

.. math::

    y(t) = y_0 + \int_{t_0}^{t} u(\tau) \, d\tau

where :math:`y_0` is ``InitialValue``. The output does not depend directly on the current input, so the integrator can be used to close a
loop. A system of higher order has one integrator for each state, as shown on :doc:`/continuous_systems`.

When the ``DataType`` is ``matrix<double>``, each element is integrated. ``InitialValue`` is then a matrix with the size of the input, like
``[[0], [0]]`` for a column of two signals.
