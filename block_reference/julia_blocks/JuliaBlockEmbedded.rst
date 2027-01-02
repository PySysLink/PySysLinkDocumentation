Code
----

The code defines the function ``compute_outputs``, that returns the value of the output, or a tuple or a vector with one value for each output:

.. code-block:: julia

    function compute_outputs(u, t, p)
        return p.gain * u[1] + sin(t)
    end

- ``u`` has the inputs. It is a ``Vector`` if all of them have the same type, and a ``Tuple`` if not.
- ``t`` is the current time, in seconds.
- ``p`` has the values of ``Parameters``. With ``{"gain": K}``, where ``K`` is a variable of the model, the code uses ``p.gain``. This argument can be
  omitted in all the functions.

A block that keeps some memory also defines ``init``, that creates an object. This object is the first argument of the other functions, like
``self`` in Python, and its fields have the memory of the block. This is a discrete PI controller, with ``{"kp": Kp, "ki": Ki, "period": T}`` as
``Parameters`` and ``T`` as ``SampleTime``:

.. code-block:: julia

    mutable struct Controller
        integral::Float64
    end

    init(p) = Controller(0.0)

    function compute_outputs(self, u, t, p)
        reference, measurement = u
        error = reference - measurement
        self.integral += p.period * error
        return p.kp * error + p.ki * self.integral
    end

.. note::
    ``compute_outputs`` can only change the object if the block has a discrete ``SampleTime`` and ``DirectFeedthrough``. In continuous time the
    solver also calls it at intermediate times, that can be later discarded. In the other cases, use ``update!``.

Update
~~~~~~

The function ``update!`` is optional. It is called once at each sample, or at each step that the solver accepts in continuous time, when the inputs have
their final values. This is a delay of one sample:

.. code-block:: julia

    init() = Ref(0.0)
    compute_outputs(self, u, t) = self[]
    update!(self, u, t) = (self[] = u[1])

The output of this block does not use its input, so ``DirectFeedthrough`` can be disabled, and then the block can be in a feedback without an
:ref:`algebraic loop <algebraic-loops>`. In that case only ``update!`` must use ``u``, because its values can be old in ``compute_outputs``.

Types
~~~~~

The signals of type ``int``, ``double``, ``bool``, ``string`` and ``complex_double`` are the Julia types ``Int``, ``Float64``, ``Bool``, ``String`` and
``ComplexF64``, and the matrices are a ``Matrix`` of them. A vector that is returned in a matrix port is a matrix with one column. An output is not converted if
information would be lost: for example, returning ``1.5`` in an ``int`` port is an error.

Zero crossings
~~~~~~~~~~~~~~

In continuous time, the solver can step over the instant when the block changes its behavior. The function ``zero_crossings``, with the same
arguments as ``compute_outputs``, returns one or several numbers that change their sign at those instants, so that the solver stops there:

.. code-block:: julia

    compute_outputs(u, t) = clamp(u[1], -1.0, 1.0)
    zero_crossings(u, t) = (u[1] - 1.0, u[1] + 1.0)

It must always return the same number of values, and it must not change the object of the block.

Packages
--------

The modules that are installed with Julia, like ``LinearAlgebra``, can always be used. For other packages, write in ``JuliaProject`` a folder with a
``Project.toml``, whose packages have to be installed. Without it, the packages are the ones of the default environment of Julia.

Requirements
------------

Julia, the C++ compiler, CMake and Eigen are needed, as explained in :ref:`optional-packages`. Julia is also needed in the computer where the model
is simulated. The first time that a model with Julia blocks is compiled, a library that runs Julia inside of the engine is built, so it takes longer.

The code is checked when the model is compiled: its syntax, the arguments of its functions and, if it is possible, the number of outputs. The
functions are compiled by Julia at the start of each simulation, which takes some seconds. The folder ``build/julia``, next to the model, can be deleted
at any moment, and it is created again.

Limits
------

- All the Julia blocks of a model must have the same ``JuliaProject`` and ``JuliaExecutable``.
- Julia has a single thread, so ``Threads.@threads`` works, but it is not faster.
- With ``-1`` as ``SampleTime``, the block can not have only constants in its inputs. Write a period.
