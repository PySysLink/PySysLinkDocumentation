Toolkit Configuration and Palette
=================================

The toolkit configuration says which blocks are available, and how the palette of the editor is organized. It is a YAML file, ``toolkit_config.yaml`` or
the one that is :ref:`selected in the model <model-files>`. Without it, the installed blocks and the default palette are used.

.. code-block:: yaml

    plugin_paths:
      - /usr/lib/pysyslink_plugins
      - ./my_plugins

    block_palette_path: ./my_block_palette.yaml

All the values are optional, and the relative paths are relative to the file:

``plugin_paths``
    Folders with the :doc:`block libraries <creating_blocks>`. The files with the extension ``.pslkblp.yaml`` are searched in them, and in all
    their subfolders. **Default:** ``<installation>/lib/pysyslink_plugins``

``block_palette_path``
    File with the organization of the palette. **Default:** the one of the toolkit

``ngspice_library_path``
    File of the Ngspice library, for the :block:`Ngspice <ngspice_library/Ngspice>` blocks. **Default:** the ``libngspice.so`` of the system

.. warning::
    ``plugin_paths`` replaces the default folder, so add it too if the model uses the installed blocks. It is ``/usr/lib/pysyslink_plugins`` with the
    packages of the releases, and ``/usr/local/lib/pysyslink_plugins`` if the engine was built from its sources. A folder that does not exist is
    ignored, so a model that is used in several computers can have both.

.. _block-palette:

Block Palette
-------------

The palette is organized in categories. To use another organization, copy the
`default file <https://github.com/PySysLink/PySysLinkToolkit/blob/main/src/pysyslink_toolkit/block_palette/default_block_palette.yaml>`_, change it, and
write its path in ``block_palette_path``. This palette only has two categories:

.. code-block:: yaml

    categories:
      - name: Control
        blocks:
          - core_BasicBlocks/Adder
          - composed_blocks/PID
          - scope_library/scope

      - name: Signals
        subcategories:
          - name: Continuous
            blocks:
              - composed_blocks/SignalGenerator
              - composed_blocks/Step
          - name: Discrete
            blocks:
              - core_BasicBlocks/Delay

    hidden:
      - core_BasicBlocks/Display

:categories:
    The sections of the palette, in the same order. Each one has a ``name``, and ``blocks``, ``subcategories`` or both. A subcategory can not have
    other ones inside.

:hidden:
    Blocks that are only shown with the option **Show hidden blocks** of the palette.

The blocks are written as ``library/Block``, with the name that is shown at the top of the page of each block in :doc:`block_library_reference`.
Take into account that:

* a block that is not installed is skipped, and a category without blocks is not shown;
* the installed blocks that are not in any category are in the last section, *Uncategorized*, organized by library;
* a wrong key or a wrong name of a block is an error, that is shown when the palette is loaded.

The palette is only for the editor. A model can use any available block, also the ones that are hidden.
