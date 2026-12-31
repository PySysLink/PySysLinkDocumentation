Code
----

The code defines a function, whose name is ``EntryPoint``. It has one argument for each input port after the first three, and returns the
value of the output, or a tuple with one value for each output:

.. code-block:: python

    def compute_outputs(sample_time, current_time, is_minor_step, a, b):
        return a + b

The first arguments are the sample time (``None`` in continuous time), the current time, and whether the solver is trying an intermediate
step.

A block with parameters or with a state is a class. This is a discrete PI controller, with ``Controller`` as ``EntryPoint`` and
``{"kp": Kp, "ki": Ki}`` as ``Parameters``, where ``Kp`` and ``Ki`` are variables of the model:

.. code-block:: python

    class Controller:
        def __init__(self, parameters):
            self.kp = parameters["kp"]
            self.ki = parameters["ki"]
            self.integral = 0.0

        def compute_outputs(self, sample_time, current_time, is_minor_step, reference, measurement):
            error = reference - measurement
            self.integral += sample_time * error
            return self.kp * error + self.ki * self.integral

.. note::
    In continuous time the solver also calls the block at intermediate times, that can be later discarded. Use a discrete ``SampleTime`` in
    the blocks that keep a state.

Types
~~~~~

The signals of type ``int``, ``double``, ``bool``, ``string`` and ``complex_double`` are the Python types ``int``, ``float``, ``bool``, ``str``
and ``complex``. The matrices are NumPy arrays with two dimensions, and need NumPy in the selected environment. An output is not converted if
information would be lost: for example, returning ``1.5`` in an ``int`` port is an error.

The values of ``Parameters`` are converted to JSON, so a NumPy array is received as a list of lists. Use ``np.array`` in ``__init__`` to have it
as a matrix again.

Zero crossings
~~~~~~~~~~~~~~

In continuous time, the solver can step over the instant when the block changes its behavior. The function ``zero_crossings``, or a method
with that name in a class, returns one or several values that change their sign at those instants, so that the solver stops there:

.. code-block:: python

    def compute_outputs(sample_time, current_time, is_minor_step, u):
        return min(max(u, -1.0), 1.0)

    def zero_crossings(sample_time, current_time, u):
        return u - 1.0, u + 1.0

It must always return the same number of values, and it must not change the state of the block.

Python version
--------------

The code is executed with Python 3.11 or later, whose shared library must be installed, as explained in :ref:`optional-packages`. By default,
the newest installed version is used. ``PythonVersion`` and ``PythonEnvironment`` select another version or a virtual environment, for example
to use its packages. All the Python blocks of a simulation must use the same ones, so they can also be selected for the whole model in the
simulation options:

.. code-block:: yaml

    PluginConfiguration:
      BasicPythonSupport/pythonVersion[string]: "3.12"
      BasicPythonSupport/pythonEnvironment[string]: /path/to/venv

A version that is not in the list of the block can be selected in these options. The free-threaded builds of Python are not supported.
