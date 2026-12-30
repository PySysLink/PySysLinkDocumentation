Digital Signal Filter
=====================

This example samples a continuous signal, filters it with a digital filter, and counts its cycles. It shows how continuous, discrete
and logic blocks work together.

.. note::
    The full model is available in `signal_filter <https://github.com/PySysLink/PySysLinkExamples/tree/main/signal_filter>`_.

System Description
------------------

The filter is a second order Butterworth low pass filter, with a cutoff frequency :math:`f_c` of 2 Hz and a sample time
:math:`T` of 0.05 s. With the bilinear transform, its transfer function is:

.. math::

    H(z) = \frac{k^2 (z^2 + 2 z + 1)}{(1 + \sqrt{2} k + k^2) z^2 + 2 (k^2 - 1) z + 1 - \sqrt{2} k + k^2},
    \quad k = \tan(\pi f_c T)

The coefficients are calculated in ``init_script.py``:

.. code-block:: python

    from math import pi, sqrt, tan

    sample_time = 0.05

    # Butterworth filter of second order, designed with the bilinear transform
    cutoff_frequency = 2.0
    _k = tan(pi * cutoff_frequency * sample_time)
    _a0 = 1 + sqrt(2) * _k + _k**2
    numerator = [_k**2 / _a0, 2 * _k**2 / _a0, _k**2 / _a0]
    denominator = [1, 2 * (_k**2 - 1) / _a0, (1 - sqrt(2) * _k + _k**2) / _a0]

System Model
------------

.. image:: _static/media/signal_filter/diagram.png
    :alt: Model of the digital filter

The input is the sum of two :block:`SignalGenerator` blocks: a sine of 1 Hz, and a square signal that adds sudden changes.

Sampling
~~~~~~~~

The two sources are continuous. The :block:`ContinuousToDiscrete` block takes a sample of its input every ``sample_time`` seconds, and the
blocks after it work at that rate.

Filter
~~~~~~

The filter is a :block:`TransferFunction`. Its ``TimeDomain`` is ``discrete``, and its coefficients are the variables of the script, from the
highest power of :math:`z` to the lowest one:

.. image:: _static/media/signal_filter/filter.png
    :alt: Properties of the TransferFunction block
    :width: 70%

Its output also goes to a :block:`Quantizer`, that rounds it to multiples of 0.1 as a digital converter with few bits would do.

Counter
~~~~~~~

The lower row counts the cycles of the filtered signal:

* :block:`CompareToConstant` is true while the signal is positive;
* :block:`EdgeDetector` is true only in the sample when that value changes from false to true;
* :block:`TypeConversion` converts the ``bool`` signal to a ``double`` one, because an :block:`Accumulator` can not add logic values;
* ``Accumulator`` adds all the values that it has received.

Results
-------

.. image:: _static/media/signal_filter/signals.png
    :alt: Input, filtered and quantized signals
    :width: 80%

The filter keeps the sine of 1 Hz with some delay, and makes the sudden changes smoother. The number of cycles increases once for each
period of the sine:

.. image:: _static/media/signal_filter/cycles.png
    :alt: Number of cycles of the filtered signal
    :width: 80%
