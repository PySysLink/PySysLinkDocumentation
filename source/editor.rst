The Editor
==========

The files with the extensions ``.pslk``, for the models, and ``.spslk``, for the :ref:`submodels <submodels>`, are opened in VS Code with the
PySysLink editor. This page describes how to draw a diagram and how to change the properties of its blocks. The tutorial
:doc:`getting_started` uses the most common actions step by step.

.. image:: _static/media/first_model/variables.png
    :alt: The editor with a model

The window has these parts:

* The **canvas**, with the diagram. Its size is not limited.
* The **block palette**, on the right, with the blocks that can be added. It can be resized or hidden, with the button on the top right.
* The **top controls**, with the files that the model uses, described in :ref:`model-files`, and the option **Grid Snapping**, which aligns the
  blocks and the links to a grid.

The run button is on the title bar of VS Code. The changes can be undone with ``Ctrl+Z``, and saved with ``Ctrl+S``, as in any other file. In
macOS, use ``Cmd`` instead of ``Ctrl``.

Moving Around the Diagram
-------------------------

* Turn the wheel of the mouse to zoom in or out, around the position of the pointer.
* Drag with the middle button of the mouse to move the view.
* The buttons on the top right of the canvas zoom to an area, which is selected by dragging, and show all the diagram.

Adding Blocks
-------------

There are three ways of adding a block:

* Drag it from the palette.
* Double click on an empty place of the canvas, and write a part of its name. ``Enter`` adds the best match, which is highlighted, and a
  click adds any other one.
* Copy one of the diagram.

.. image:: _static/media/user_guide/search.png
    :alt: Search of a block on the canvas

A block that is dropped on a link is inserted in it, if it has at least one input and one output.

The palette also has a refresh button, which loads the libraries again, and the option **Show hidden blocks**. The hidden ones are low level
versions of other blocks, which are not usually needed. All the blocks are described in :doc:`block_library_reference`.

Links
-----

Drag from a port to another one to connect them. The other features of the links are:

:Free ends:
    A link can end in an empty place, to connect it later. Drag its end to a port to connect it, or away from it to disconnect it. An
    input can only have one link.

:Branches:
    An output can be connected to several inputs. Keep ``Ctrl`` pressed and drag from any point of a link to start a branch.

:Shape:
    Drag a segment or a corner of a link to move it. The links follow their blocks when they are moved or rotated.

:Suggestions:
    When two free ports face each other, an arrow appears between them. Click on it to connect them. If the shape of a link can be
    simplified after moving a block, the new one is previewed, and applied when the block is no longer selected.

:Name:
    Double click on a link to write the name of its signal, which the scopes show in their legends. See :ref:`signal-names`.

Selecting and Changing
----------------------

A click selects a block or a part of a link, and ``Shift`` with a click adds or removes it from the selection. To select everything inside of a
rectangle, drag from an empty place. ``Shift`` with a double click selects a whole link.

The right click opens a menu with the actions for the selection, or for the canvas if there is nothing under the pointer:

.. image:: _static/media/user_guide/menu.png
    :alt: Menu of a block

.. list-table::
    :header-rows: 1
    :widths: 35 65

    * - Keys
      - Action
    * - ``Ctrl+C``, ``Ctrl+X``, ``Ctrl+V``
      - Copy, cut and paste, also between different models
    * - ``Ctrl+D``, or ``Ctrl`` and drag
      - Duplicate the selection
    * - ``Ctrl+A``
      - Select everything
    * - ``Ctrl+R``, ``Ctrl+Shift+R``
      - Rotate clockwise and counterclockwise
    * - ``Ctrl+G``
      - Create a :ref:`subsystem <subsystems>` from the selection
    * - Arrows
      - Move the selection one step of the grid, or one pixel without **Grid Snapping**
    * - ``Delete``
      - Delete the selection
    * - ``Escape``
      - Cancel a drag, or remove the selection

A selected block can be resized from its border. To change its name, double click on it.

.. _properties-window:

Properties of a Block
---------------------

Double click on a block to open its properties. The window has, from top to bottom:

1. The information of the block, if it has any. It is the plot of a scope, or for example the list of variables of an FMU file.
2. Its library, its type, its identifier and its name.
3. Its properties. Place the pointer over the name of a property to see its description. Some of them are only shown depending on the value of
   other ones.

**Apply** saves the changes in the model, and **Apply & Close**, or ``Enter``, also closes the window. The information of the block is updated
while the properties are edited, and any error is shown in its place.

The numbers can be written as expressions, as described in :ref:`expressions`. The lists and matrices are edited item by item, or as a single
expression with **Edit as expression**. The options and the check boxes can also be expressions.

Notes
-----

The :block:`note` block, from the category *Annotations*, is a text on the diagram. It does not change the simulation. Double click on it to edit
its text, where the equations are written in LaTeX between ``$``.
