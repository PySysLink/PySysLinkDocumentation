Modes
-----

:condition:
    The block has three inputs. The output is the ``true`` one when the comparison of the control with ``Threshold`` is met, and the
    ``false`` one when it is not. The control can be ``double`` or ``int``. It can also be ``bool``, and then it is used without any
    comparison.

:index:
    The control is an ``int`` with the number of the selected input, from 0. It is an error if there is not an input with that number.

All the inputs, except the control, have the same type as the output.
