Troubleshooting
===============

Plugin discovery
----------------

The Toolkit configuration lists directories containing high-level plugins. The
simulation configuration lists runtime BlockTypeSupport directories and the
library path used by those plugins. Check both when a block cannot be found.

Paths should point to the installation used by the command that starts the
simulation. A configuration copied from a developer checkout may contain paths
that do not exist on another machine.

Shared-library errors
---------------------

An error such as ``GLIBCXX_* not found`` means that a plugin was built against a
newer C++ standard library than the host provides. Use a compatible release
artifact or rebuild the plugin for the target system.

An ``undefined symbol`` error usually indicates an incompatible plugin,
missing dependency, or mixed installation prefixes. Check the runtime and
plugin versions together before changing system libraries.

Model and configuration errors
------------------------------

When compilation fails, check that:

* every referenced companion file exists;
* paths are relative to the ``.pslk`` file or are valid absolute paths;
* block and port types are compatible;
* required block properties are present; and
* plugin directories contain the manifests and shared libraries expected by the
  installed runtime.

.. note:: TODO: review

   Add release-specific commands for inspecting shared-library dependencies and
   the exact diagnostics emitted by the current runtime.
