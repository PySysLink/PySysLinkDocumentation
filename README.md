# PySysLinkDocumentation

Sources of the [documentation of PySysLink](https://pysyslink.readthedocs.io/en/latest/), written in reStructuredText and built with Sphinx. Read the Docs publishes the branch `main`.

## Building

The pages of the C++ API are created by Doxygen, from the code of the submodule `PySysLinkBase`:

```sh
git clone --recurse-submodules https://github.com/PySysLink/PySysLinkDocumentation.git
cd PySysLinkDocumentation
pip install -r requirements.txt
doxygen Doxyfile.in
make html
```

The first page is `build/html/index.html`.

## Structure

| Folder | Content |
|---|---|
| `source` | The pages. The index is `index.rst` |
| `source/_static/media` | The images |
| `source/code` | The code of the page *Creating blocks*, copied from the folder `custom_blocks` of [PySysLinkExamples](https://github.com/PySysLink/PySysLinkExamples) |
| `source/api` | The pages of the C++ API. Do not edit them, they are created in each build |
| `block_reference` | The descriptions of the blocks, and the additional text of their pages |
| `extensions` | The extension of Sphinx that creates the pages of the blocks |

## Updating

- **Blocks**: their pages are created from `block_reference/blocks.json`. The [README](block_reference/README.md) of that folder explains how to update it, how to add text to the page of a block, and how to link it.
- **Images of the editor**: they are created with `npm run snapshots`, in the repository of the [editor](https://github.com/PySysLink/PySysLinkEditor), from the models of PySysLinkExamples.
- **Contribution guidelines**: `source/contribution_guidelines.md` is a copy of `CONTRIBUTING.md`, of the repository [.github](https://github.com/PySysLink/.github). Change that one, and copy it here.
- **Links to the packages**: write the new version in `source/installation.rst` after each release of the engine.

## License

[GNU General Public License, version 3](LICENSE) © Pello Usabiaga

The code of the examples comes from [PySysLinkExamples](https://github.com/PySysLink/PySysLinkExamples), where it is available
with the Apache License 2.0.
