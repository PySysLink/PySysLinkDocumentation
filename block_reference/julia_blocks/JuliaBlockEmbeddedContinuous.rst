Code
----

The functions are like the ones of :block:`JuliaBlockEmbedded`, with one more argument, ``x``. It is a ``Vector{Float64}`` with the continuous states, and it is
before ``u``. The function ``derivatives`` returns a vector with their derivatives, that the solver integrates. This is a mass with a spring and a
damper, whose states are the position and the speed:

.. code-block:: julia

    function derivatives(x, u, t, p)
        position, speed = x
        return [speed, (u[1] - p.c * speed - p.k * position) / p.m]
    end

    compute_outputs(x, u, t, p) = x[1]

``InitialState`` has the initial value of each state, so its length is the number of states. The values of ``p`` are in ``Parameters``, in this case
``{"m": 1, "c": 0.5, "k": 2}``.

If ``compute_outputs`` does not use ``u``, as in this example, disable ``DirectFeedthrough``. Then the block can be in a feedback without an
:ref:`algebraic loop <algebraic-loops>`.

Sudden changes
~~~~~~~~~~~~~~

The states only change with their derivatives, except in the optional function ``update!``, that can write other values in ``x``. It can also change the
object that is returned by ``init``. It is called at each step that the solver accepts or, if ``SampleTime`` is not ``-1``, with that period.

This is a ball that bounces. ``zero_crossings`` makes the solver stop when its height is zero:

.. code-block:: julia

    mutable struct Ball
        bounces::Int
    end

    init(p) = Ball(0)
    derivatives(self, x, u, t) = [x[2], -9.81]
    compute_outputs(self, x, u, t) = (x[1], self.bounces)
    zero_crossings(self, x, u, t) = x[1]

    function update!(self, x, u, t, p)
        if x[1] <= 0 && x[2] < 0
            x[1] = 0
            x[2] *= -p.restitution
            self.bounces += 1
        end
    end

The solver stops just after the zero crossing, when the height is a bit less than zero. Without ``x[1] = 0``, the next step could start and end below
zero, and that bounce would be lost.

.. note::
    ``derivatives``, ``compute_outputs`` and ``zero_crossings`` must not change the object of the block, because the solver also calls them in steps that can
    be later discarded.

The packages, the requirements and the limits are the ones of :block:`JuliaBlockEmbedded`.
