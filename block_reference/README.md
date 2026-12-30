# Block reference

The pages of the block library are generated from these files when the documentation is built, by `extensions/pysyslink_blocks.py`.

- `blocks.json` has the description of all the blocks, from the YAML files of their libraries. Do not edit it. Update it in each release, in a computer with the new version of the simulation engine and of the toolkit:

  ```bash
  pysyslink export-blocks block_reference/blocks.json
  ```

- `<library>/<Block>.md` or `<library>/<Block>.rst` are optional pages with more information about a block, such as equations or examples. They are added at the end of the generated page. Their first level of headings is `##` in Markdown, and the one underlined with `---` in reStructuredText.
- The images of the blocks are in `source/_static/media/blocks`. They are created by `npm run snapshots -- blocks`, in the repository of the editor.

To write a link to the page of a block, use ``:block:`PID` `` in reStructuredText, or ``{block}`PID` `` in Markdown. If the block is not the only one with that name, add its library: ``:block:`ghdl_library/GHDL` ``. The pages of the examples that have a link to a block are listed in the page of that block.
