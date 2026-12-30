Example
-------

This is a pulse of one second that is repeated every three seconds:

:Times: ``[0, 1, 1, 3]``
:Values: ``[1, 1, 0, 0]``
:AfterEnd: ``repeat``

The time ``1`` is repeated, so the signal jumps from 1 to 0 at that time. The period is the time between the first and last ``Times``,
unless a longer one is set in ``Period``.
