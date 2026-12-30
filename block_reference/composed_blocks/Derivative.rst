Equations
---------

The continuous block has a filter with the time constant :math:`T_f`, that is ``FilterTimeConstant``. The discrete one uses the
previous sample:

.. math::

    H(s) = \frac{s}{T_f s + 1} \qquad y_k = \frac{u_k - u_{k-1}}{T}

If the input is different from ``InitialInput`` when the simulation starts, the output has a peak. To avoid it, set that property to the
first value of the input.
