Example
-------

This file has the measurements of two sensors. The lines before the first numbers, and the ones that start with ``#``, are ignored:

.. code-block:: text

    # Test of the 3rd of March
    time, temperature, pressure
    0.0, 20.1, 1.01
    0.5, 20.4, 1.03
    1.0, 21.2, 1.08

With ``TimeColumn`` as ``0`` and ``ValueColumn`` as ``2``, the output is the pressure. The path of the file can be relative to the
folder of the model. The times must be in ascending order.
