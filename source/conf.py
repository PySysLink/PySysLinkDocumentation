# Configuration file for the Sphinx documentation builder.
#
# For the full list of built-in configuration values, see the documentation:
# https://www.sphinx-doc.org/en/master/usage/configuration.html

# -- Project information -----------------------------------------------------
# https://www.sphinx-doc.org/en/master/usage/configuration.html#project-information

project = 'PySysLink'
copyright = '2025, Pello Usabiaga'
author = 'Pello Usabiaga'
release = '0.4.0'

# -- General configuration ---------------------------------------------------
# https://www.sphinx-doc.org/en/master/usage/configuration.html#general-configuration

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent / "extensions"))

extensions = ["pysyslink_blocks",
              "breathe",
              "exhale",
              "myst_parser",
              "sphinx_copybutton",
              "sphinx.ext.mathjax"]

mathjax_path = "https://cdn.jsdelivr.net/npm/mathjax@3/es5/tex-mml-chtml.js"

source_suffix = {
    ".rst": "restructuredtext",
    ".md": "markdown",
}

# The page of each block in the reference has links to the ones of these pages that use it
pysyslink_example_pages = ["getting_started", "continuous_systems", "solvers_example", "example_*"]

myst_enable_extensions = ["dollarmath"]
# The Markdown pages of the blocks are a part of other pages, so they start with headings of the second level
suppress_warnings = ["myst.header"]

templates_path = ['_templates']
# Drafts that are not finished yet. Remove each one from here when it is added to the index.
exclude_patterns = [
    "architecture.rst",
    "contributing.rst",
    "model_format.rst",
    "plugins.rst",
    "quickstart_editor.rst",
    "quickstart_toolkit.rst",
    "signal_types.rst",
    "simulation_configuration.rst",
    "troubleshooting.rst",
]



# -- Options for HTML output -------------------------------------------------
# https://www.sphinx-doc.org/en/master/usage/configuration.html#options-for-html-output

html_theme = "sphinx_rtd_theme"
html_static_path = ['_static']
html_css_files = ["custom.css"]

# -- Options for breathe extension ------------------------------------------

breathe_projects = {
    "PySysLinkBase": "../doc_out/xml"
}

breathe_default_project = "PySysLinkBase"

breathe_projects_source = {
    "PySysLinkBase" : ( "../PySysLinkBase/src", ["ISimulationBlock.h", "SimulationModel.h"] )
}


# -- Options for exhale extension -------------------------------------------

exhale_args = {
    # These arguments are required
    "containmentFolder":     "./api",
    "rootFileName":          "library_root.rst",
    "doxygenStripFromPath":  "..",
    # Heavily encouraged optional argument (see docs)
    "rootFileTitle":         "Library API",
    # Suggested optional arguments
    "createTreeView":        True,
    # TIP: if using the sphinx-bootstrap-theme, you need
    # "treeViewIsBootstrap": True,
    "exhaleExecutesDoxygen": True,
    "exhaleDoxygenStdin":    "INPUT = ../PySysLinkBase/src"
}


# Tell sphinx what the primary language being documented is.
primary_domain = 'cpp'

# Tell sphinx what the pygments highlight language should be.
highlight_language = 'cpp'
