Plugins
=======

PySysLink has separate extension points for the editor/compiler and the
simulation runtime.

Toolkit plugins
---------------

Toolkit plugins provide high-level block metadata and compilation behavior.
They describe how a block appears in the editor and how its properties become
one or more runtime blocks and links.

Runtime plugins
---------------

Runtime plugins are loaded by PySysLinkBase. A BlockTypeSupport plugin adapts a
block interface to the runtime and loads concrete block libraries. The runtime
model refers to the resulting block type and class names.

The separation is useful when a visual block is a convenient abstraction over
several lower-level blocks. It also keeps the simulation engine independent of
editor layout data.

Installation layout
-------------------

The exact directory layout is supplied by the Base bundle release. In general,
keep Toolkit plugin paths in the Toolkit configuration and BlockTypeSupport and
library paths in the simulation configuration.

.. note:: TODO: review

   Document the released manifest names, directory layout, and plugin discovery
   commands after the release artifacts are checked.
