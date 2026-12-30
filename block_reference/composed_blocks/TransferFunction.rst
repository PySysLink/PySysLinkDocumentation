Example
-------

The following system can be given in two ways:

.. math::

    H(s) = \frac{2 s + 6}{s^2 + 2 s + 5} = 2 \, \frac{s + 3}{(s + 1 - 2j)(s + 1 + 2j)}

* With the form ``coefficients``, set ``Numerator`` to ``[2, 6]`` and ``Denominator`` to ``[1, 2, 5]``.
* With the form ``zeros and poles``, set ``Zeros`` to ``[-3]``, ``Poles`` to ``[-1+2j, -1-2j]`` and ``Gain`` to ``2``.

When the block is discrete, the coefficients are the ones of the powers of :math:`z`. The system starts with all its states at zero.
