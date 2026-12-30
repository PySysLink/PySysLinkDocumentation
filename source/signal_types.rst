Signal Types
============

Ports declare the signal value type that they accept or produce. The current
example uses both scalar and matrix signals:

* ``double`` for scalar values;
* ``matrix<double>`` for matrix values; and
* inherited port types where a block accepts a type established by a connection.

The Toolkit propagates inherited types and validates links before producing the
runtime YAML. A link is valid only when the source and destination port types
are compatible.

The type declaration and the block property type are separate. For example, a
matrix-valued display declares its input as ``matrix<double>`` while a state
space block uses matrix properties for its ``A``, ``B``, ``C`` and ``D`` matrices
even when its input and output are scalars.

.. note:: TODO: review

   Expand this page with the complete list of supported signal types after the
   public block library reference is finalized.
