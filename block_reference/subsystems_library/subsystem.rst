Usage
-----

Double click on the block to open it, and draw its content as in any other model. Each :block:`input_port` and :block:`output_port` block
that is added inside becomes a port of the subsystem.

To move a part of a diagram to a subsystem, select its blocks and press ``Ctrl+G``. The links that cross the border of the selection get
their ports.

A subsystem is only a part of the model that contains it, and it uses the same variables. To use the same blocks in several places, or with
their own parameters, create a :block:`submodel`.
