Names of the signals
--------------------

The legend shows the name of the link of each input. To give it a name, double click on the link in the diagram. An input without a named
link has the tag of its :block:`from` block, or the name of the block where the signal comes from.

Custom plots
------------

When ``CustomPlot`` is active, the plot is drawn by the Python script of ``PlotScript``, that uses matplotlib. The script has these
variables, besides the ones of the initialization script of the model:

:signals:
    A list with one element for each input. Each one has the arrays ``time`` and ``values``, and the name of the signal in ``label``.

:plt and np:
    The modules ``matplotlib.pyplot`` and ``numpy``.

:plot_theme:
    ``light`` or ``dark``, to choose other colors than the default ones.

For example, this script draws a signal against another one, instead of against time:

.. code-block:: python

    x, y = signals
    plt.plot(x.values, y.values)
    plt.xlabel(x.label)
    plt.ylabel(y.label)
    plt.grid()

Colors
~~~~~~

With ``PlotTheme`` as ``auto``, the plot has the colors of the theme of the editor. The ones that the script chooses are not changed, so a line
with ``color="black"`` can not be seen in a dark plot. Use ``plot_theme`` for them:

.. code-block:: python

    plt.plot(x.time, x.values, color="white" if plot_theme == "dark" else "black")

If the script has its own style, for example with ``plt.style.use("ggplot")``, set ``PlotTheme`` to ``light``.
