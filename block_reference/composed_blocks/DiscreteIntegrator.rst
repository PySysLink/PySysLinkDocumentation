Equations
---------

With the sample time :math:`T`, the output is:

:forward Euler: :math:`y_k = y_{k-1} + T u_{k-1}`
:backward Euler: :math:`y_k = y_{k-1} + T u_k`
:trapezoidal: :math:`y_k = y_{k-1} + \frac{T}{2} (u_{k-1} + u_k)`

With the forward Euler method the output does not depend on the current input, so it can be used to close a loop. With the other two,
a loop needs another block that breaks it, like a :block:`Delay`.
