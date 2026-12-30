Equations
---------

The continuous block is an approximation, that follows the input with a first order lag. Its time constant :math:`T_c` is
``TimeConstant``, and its derivative is limited:

.. math::

    \frac{dy}{dt} = \mathrm{sat} \left( \frac{u - y}{T_c} \right)

A smaller ``TimeConstant`` follows the input more closely, but needs shorter steps of the solver. The discrete block is exact: in each
sample, the output changes as much as the limits allow.
