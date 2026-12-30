"""Generates the pages of the block reference from the description of the blocks that the toolkit exports.

- block_reference/blocks.json is written by `pysyslink export-blocks`. Read the Docs does not have the simulation engine
  nor its plugins, so the file is saved in this repository, and updated in each release.
- block_reference/<library>/<Block>.md or .rst is added at the end of the page of its block, if it exists.
- source/_static/media/blocks/<library>/<Block>.png is the image of the block, if it exists.

It also adds the role :block:`PID`, that links to the page of a block. The pages of the examples that use it are listed in the
page of the block.
"""
import ast
import json
import re
import struct
from fnmatch import fnmatch
from pathlib import Path

from docutils import nodes
from sphinx import addnodes
from sphinx.transforms import SphinxTransform
from sphinx.util import logging
from sphinx.util.docutils import ReferenceRole

logger = logging.getLogger(__name__)

GENERATED_FOLDER = "blocks"
LOW_LEVEL_PAGE = "low_level"

# The lists with all of them are long, and there are many
DATA_TYPES = {
    "int", "double", "bool", "complex_double", "string", "matrix<int>", "matrix<double>", "matrix<bool>", "matrix<complex_double>",
}

# Properties of many blocks, for the ones that do not have their own description
COMMON_DESCRIPTIONS = {
    "DataTypeCategory": "With ``Inherited``, the type is the one of the connected signals. See :ref:`blocks-data-types`.",
    "DataType": "Type of the signals.",
    "TimeDomain": "See :ref:`basic-blocks-continuous-time`.",
    "SampleTime": "In seconds. See :ref:`basic-blocks-continuous-time`.",
    "ContinuousSampleTimeGroup": "Number of the solver. See :ref:`basic-blocks-continuous-time`.",
}


# ---------------------------------------------------------------------------------------------------------------------
# Text
# ---------------------------------------------------------------------------------------------------------------------

def literal(value):
    if isinstance(value, bool):
        value = str(value).lower()
    elif not isinstance(value, str):
        value = json.dumps(value, ensure_ascii=False)
    return f"``{value}``"


def join(items, last="or"):
    items = list(items)
    return items[0] if len(items) == 1 else f"{', '.join(items[:-1])} {last} {items[-1]}"


def title(text, character="="):
    return f"{text}\n{character * len(text)}\n"


def indent(text, spaces=4):
    return "\n".join(" " * spaces + line if line else "" for line in text.split("\n"))


def table(header, rows, widths):
    lines = [".. list-table::", "    :header-rows: 1", f"    :widths: {' '.join(map(str, widths))}", ""]
    for row in [header, *rows]:
        for column, cell in enumerate(row):
            first, *rest = cell.split("\n")
            lines.append(f"    {'*' if column == 0 else ' '} - {first}".rstrip())
            lines += [f"        {line}".rstrip() for line in rest]
    return "\n".join(lines) + "\n"


class Catalog:
    def __init__(self, path):
        data = json.loads(path.read_text(encoding="utf-8"))
        self.blocks = data["blocks"]
        self.hidden = data["hidden"]
        self.categories = data["categories"]

    def find(self, name):
        """Key of a block, given as library/Block or only as Block, that prefers the blocks that the palette shows"""
        if name in self.blocks:
            return name
        keys = [key for key in self.blocks if key.partition("/")[2] == name]
        return min(keys, key=lambda key: key in self.hidden, default=None)

    def to_rst(self, text, key=None):
        """The descriptions are plain text, with the names of the properties and other blocks as they are written"""
        properties = {value["name"] for value in self.blocks[key]["properties"]} if key else set()

        def replace(match):
            word = match.group()
            if word.startswith("`"):
                return f"``{word[1:-1]}``"
            if word.startswith(("matrix<", "{")):
                return f"``{word}``"
            is_compound = re.search(r"[a-z][A-Z]|_", word) is not None
            is_first = re.search(r"(^|[.:] )$", text[:match.start()]) is not None
            if word in properties and (is_compound or not is_first):
                return f"``{word}``"
            block = self.find(word) if is_compound else None
            if block and block != key:
                return f":block:`{word}`"
            return re.sub(r"([*`|\\])", r"\\\1", word)

        return re.sub(r"`[^`]+`|\{[^}]*\}|matrix<\w+>|\w+|[*`|\\]", replace, text)

    def get_summary(self, key):
        """The first sentence of the description"""
        return self.to_rst(re.split(r"(?<=\.) ", self.blocks[key]["description"])[0], key)


# ---------------------------------------------------------------------------------------------------------------------
# Ports and properties
# ---------------------------------------------------------------------------------------------------------------------

def get_lengths(node):
    """The lists of an expression like length(A) + length(B), or None"""
    if isinstance(node, ast.BinOp) and isinstance(node.op, ast.Add):
        left, right = get_lengths(node.left), get_lengths(node.right)
        return left + right if left and right else None
    if isinstance(node, ast.Call) and node.func.id in ("length", "len") and isinstance(node.args[0], ast.Name):
        return [node.args[0].id]
    return None


def describe_port_number(number):
    if isinstance(number, int):
        return str(number)
    lengths = get_lengths(ast.parse(number, mode="eval").body)
    if lengths:
        return f"One for each element of {join(map(literal, lengths), 'and')}"
    return literal(number)


def get_results(node):
    """The values that a conditional expression can have"""
    if isinstance(node, ast.IfExp):
        return get_results(node.body) + get_results(node.orelse)
    return [node.value if isinstance(node, ast.Constant) else ast.unparse(node)]


def describe_port_type(port_type):
    category = port_type["port_category"]
    supported = port_type.get("supported_port_types_for_inheritance", [])
    if "configuration_value" in port_type:
        return f"Given by {literal(port_type['configuration_value'])}"
    if category == "Inherited":
        types = [literal(other["signal_value_type"]) for other in supported if isinstance(other, dict)]
        return f"{join(types)}, as the connected signal" if types else "The one of the connected signal"
    if "signal_value_type_expression" in port_type:
        results = get_results(ast.parse(port_type["signal_value_type_expression"], mode="eval").body)
        return f"{join(map(literal, dict.fromkeys(results)))}, given by the properties"
    text = literal(port_type["signal_value_type"]) if "signal_value_type" in port_type else ""
    if category == "DataTypeCategory":
        text += ", or the one of the connected signals"
    return text


def describe_port_types(types):
    if len(types) == 2 and set(types) == {"all", "0"}:
        return f"First port: {describe_port_type(types['0'])}.\n\nThe others: {describe_port_type(types['all'])}."
    return join(dict.fromkeys(describe_port_type(port_type) for port_type in types.values())) if types else ""


def get_ports(block):
    rows = []
    for name in ("inputs", "outputs"):
        ports = block[name]
        if ports["number"] == 0:
            continue
        number = describe_port_number(ports["number"])
        labels = [label for label in ports.get("labels", {}).get("labels", []) if label]
        if labels:
            number += f": {join(map(literal, labels), 'and')}"
        rows.append([name.capitalize(), number, describe_port_types(ports.get("types", {}))])
    if not rows:
        return ""
    return title("Ports", "-") + "\n" + table(["Ports", "Number", "Type"], rows, [15, 40, 45])


def is_long(value):
    return isinstance(value, str) and "\n" in value


def describe_default(value):
    if value is None or value == "":
        return "Empty"
    return "The one below" if is_long(value) else literal(value)


def describe_property(catalog, key, value):
    sentences = []
    if value.get("description"):
        sentences.append(catalog.to_rst(value["description"], key).rstrip(".") + ".")
    elif value["name"] in COMMON_DESCRIPTIONS:
        sentences.append(COMMON_DESCRIPTIONS[value["name"]])
    if DATA_TYPES == set(value.get("options", [])):
        sentences.append("Options: all the :ref:`data types <blocks-data-types>`.")
    elif value.get("options"):
        sentences.append(f"Options: {join(map(literal, value['options']))}.")
    if "min" in value and "max" in value:
        sentences.append(f"From {value['min']} to {value['max']}.")
    elif "min" in value:
        sentences.append(f"At least {value['min']}.")
    elif "max" in value:
        sentences.append(f"At most {value['max']}.")
    if value.get("unit"):
        sentences.append(f"Unit: {value['unit']}.")
    if value.get("visibleWhen"):
        conditions = (f"{literal(name)} is {join(map(literal, expected if isinstance(expected, list) else [expected]))}"
                      for name, expected in value["visibleWhen"].items())
        sentences.append(f"*Only if* {join(conditions, 'and')}.")
    return " ".join(sentences)


def get_properties(catalog, key):
    properties = catalog.blocks[key]["properties"]
    if not properties:
        return ""
    rows = [
        [literal(value["name"]), literal(value["type"]), describe_default(value["defaultValue"]), describe_property(catalog, key, value)]
        for value in properties
    ]
    text = title("Properties", "-") + "\n" + table(["Name", "Type", "Default", "Description"], rows, [28, 12, 16, 44])
    for value in properties:
        if is_long(value["defaultValue"]):
            language = value.get("language", "text")
            text += f"\nDefault value of {literal(value['name'])}:\n\n.. code-block:: {language}\n\n{indent(value['defaultValue'].rstrip())}\n"
    return text


# ---------------------------------------------------------------------------------------------------------------------
# Pages
# ---------------------------------------------------------------------------------------------------------------------

def get_slug(name):
    return re.sub(r"\W+", "_", name.lower())


class Pages:
    def __init__(self, app):
        self.source = Path(app.srcdir)
        self.reference = self.source.parent / "block_reference"
        self.catalog = Catalog(self.reference / "blocks.json")
        self.examples = self._find_examples(app.config.pysyslink_example_pages)
        self.files = {}

    def _find_examples(self, patterns):
        """Pages of the examples that mention each block"""
        examples = {}
        for path in sorted(self.source.iterdir()):
            if path.suffix in (".rst", ".md") and any(fnmatch(path.stem, pattern) for pattern in patterns):
                for name in re.findall(r"[:{]block[:}]`(?:[^`<]*<)?([^`>]+)>?`", path.read_text(encoding="utf-8")):
                    pages = examples.setdefault(self.catalog.find(name), [])
                    if path.stem not in pages:
                        pages.append(path.stem)
        return examples

    def _get_image(self, key, maximum_width=float("inf"), maximum_height=float("inf")):
        path = f"_static/media/blocks/{key}.png"
        if not (self.source / path).exists():
            return ""
        with open(self.source / path, "rb") as file:
            width, height = struct.unpack(">II", file.read(24)[16:])
        # They have twice the resolution of the page
        scale = min(1 / 2, maximum_width / width, maximum_height / height)
        return f".. image:: /{path}\n    :alt: {key.partition('/')[2]} block\n    :width: {round(width * scale)}px\n"

    def _get_extra_page(self, key):
        for suffix in (".rst", ".md"):
            path = self.reference / f"{key}{suffix}"
            if path.exists():
                include = f".. include:: /../block_reference/{key}{suffix}\n"
                if suffix == ".rst":
                    return include
                return f".. container:: block-extra-page\n\n{indent(include)}        :parser: myst_parser.sphinx_\n"
        return ""

    def add_block(self, key, category):
        library, _, name = key.partition("/")
        description = self.catalog.blocks[key]["description"]
        if not description:
            logger.warning("The block %s does not have a description", key, type="pysyslink", subtype="blocks")
        fields = [f":Library: ``{library}``", f":Category: :doc:`/{GENERATED_FOLDER}/{category}`"]
        if key in self.examples:
            fields.append(f":Examples: {', '.join(f':doc:`/{page}`' for page in self.examples[key])}")
        self.files[f"{key}.rst"] = "\n".join(filter(None, [
            title(name), self._get_image(key), self.catalog.to_rst(description, key) + "\n", "\n".join(fields) + "\n",
            get_ports(self.catalog.blocks[key]), get_properties(self.catalog, key), self._get_extra_page(key),
        ]))

    def add_category(self, name, slug, keys, text=""):
        rows = [[self._get_image(key, 150, 60) or " ", f":block:`{key.partition('/')[2]} <{key}>`", self.catalog.get_summary(key)] for key in keys]
        toctree = ".. toctree::\n    :hidden:\n\n" + "".join(f"    {key}\n" for key in keys)
        self.files[f"{slug}.rst"] = "\n".join(filter(None, [
            title(name), text, table([" ", "Block", "Description"], rows, [24, 24, 52]), toctree,
        ]))
        for key in keys:
            self.add_block(key, slug)

    def add_all(self):
        catalog = self.catalog
        groups, rows = [], {}
        for category in catalog.categories:
            slugs = []
            for part in ([category] if category["blocks"] else []) + category["subcategories"]:
                keys = [key for key in part["blocks"] if key not in catalog.hidden]
                if keys:
                    slugs.append(get_slug(part["name"]))
                    self.add_category(part["name"], slugs[-1], keys)
                    rows.update((key, part["name"]) for key in keys)
            if slugs:
                groups.append((category["name"], slugs))
        if catalog.hidden:
            self.add_category(
                "Low Level", LOW_LEVEL_PAGE, sorted(catalog.hidden, key=lambda key: key.partition("/")[2].lower()),
                "These blocks are executed by the simulation engine, and other blocks that are easier to use are compiled to them. They "
                "are only shown in the palette when *Show hidden blocks* is checked.\n")
            groups.append(("Advanced", [LOW_LEVEL_PAGE]))

        self.files["categories.inc"] = "\n".join(
            f"{name}:\n\n.. toctree::\n    :maxdepth: 1\n\n" + "".join(f"    {GENERATED_FOLDER}/{slug}\n" for slug in slugs)
            for name, slugs in groups)
        self.files["alphabetical.inc"] = table(["Block", "Category", "Description"], [
            [f":block:`{key.partition('/')[2]} <{key}>`", f":doc:`/{GENERATED_FOLDER}/{get_slug(category)}`", catalog.get_summary(key)]
            for key, category in sorted(rows.items(), key=lambda item: item[0].partition("/")[2].lower())
        ], [24, 18, 58])

    def write(self):
        """Only the files that changed, so that the others are not built again"""
        folder = self.source / GENERATED_FOLDER
        for name, text in self.files.items():
            path = folder / name
            if not path.exists() or path.read_text(encoding="utf-8") != text:
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_text(text, encoding="utf-8")
        for path in folder.rglob("*.*"):
            if path.is_file() and path.relative_to(folder).as_posix() not in self.files:
                path.unlink()

        for path in self.reference.glob("*/*"):
            if path.suffix in (".md", ".rst") and path.relative_to(self.reference).with_suffix("").as_posix() not in self.catalog.blocks:
                logger.warning("%s is not the page of any block", path, type="pysyslink", subtype="blocks")


class BlockRole(ReferenceRole):
    def run(self):
        key = self.env.app.pysyslink_catalog.find(self.target)
        if key is None:
            logger.warning("Unknown block: %s", self.target, location=self.get_location(), type="pysyslink", subtype="blocks")
            return [nodes.literal(self.rawtext, self.title)], []
        reference = addnodes.pending_xref(
            self.rawtext, nodes.inline(self.rawtext, self.title, classes=["doc"]), refdomain="std", reftype="doc",
            refdoc=self.env.docname, reftarget=f"/{GENERATED_FOLDER}/{key}", refexplicit=True, refwarn=True)
        self.set_source_info(reference)
        return [reference], []


class MoveExtraSections(SphinxTransform):
    """The sections of an included Markdown page are inside of the last section of the page, move them to its level"""
    default_priority = 100

    def apply(self, **kwargs):
        for container in list(self.document.findall(nodes.container)):
            if "block-extra-page" in container["classes"]:
                section = container.parent
                section.remove(container)
                target = section.parent if isinstance(section.parent, nodes.section) else section
                target.extend(container.children)


def generate(app):
    pages = Pages(app)
    app.pysyslink_catalog = pages.catalog
    pages.add_all()
    pages.write()


def setup(app):
    app.add_config_value("pysyslink_example_pages", [], "env")
    app.add_role("block", BlockRole())
    app.add_transform(MoveExtraSections)
    app.connect("builder-inited", generate)
    return {"version": "1.0", "parallel_read_safe": True, "parallel_write_safe": True}
