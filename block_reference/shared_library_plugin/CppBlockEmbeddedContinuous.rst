Code
----

The functions are like the ones of :block:`CppBlockEmbedded`, with one more argument, ``states``, that has the continuous states and is before the
inputs. The function ``derivatives`` returns a vector with their derivatives, that the solver integrates. This is a mass of 1 kg with a spring and a damper,
whose states are the position and the speed:

.. code-block:: cpp

    std::vector<double> derivatives(
        std::shared_ptr<PySysLinkBase::SampleTime> sampleTime,
        double currentTime,
        const std::vector<double>& states,
        double force)
    {
        return {states[1], force - 0.5 * states[1] - 2.0 * states[0]};
    }

    std::tuple<double> computeOutputs(
        std::shared_ptr<PySysLinkBase::SampleTime> sampleTime,
        double currentTime,
        bool isMinorStep,
        const std::vector<double>& states,
        double force)
    {
        return {states[0]};
    }

``InitialState`` has the initial value of each state, so its length is the number of states. Its values can use the variables of the model. The code can
not use them, so the parameters are more inputs, connected to a :block:`Constant`.

All the functions have the same inputs, also if they do not use them. If ``computeOutputs`` does not use any, as in this example, disable
``DirectFeedthrough``. Then the block can be in a feedback without an :ref:`algebraic loop <algebraic-loops>`.

Sudden changes
~~~~~~~~~~~~~~

The states only change with their derivatives, except in the optional function ``updateStates``, that receives them without ``const`` and can write other values.
It is called at each step that the solver accepts or, if ``SampleTime`` is not ``-1``, with that period.

The function ``zeroCrossings``, also optional, returns one or several values. The solver stops when one of them changes its sign. This is a ball that
bounces, whose states are the height and the speed. Its input is the gravity, and its outputs are the height and the number of bounces:

.. code-block:: cpp

    using Time = std::shared_ptr<PySysLinkBase::SampleTime>;
    using States = std::vector<double>;

    static int bounces = 0;

    States derivatives(Time sampleTime, double currentTime, const States& states, double gravity)
    {
        return {states[1], -gravity};
    }

    std::tuple<double, int> computeOutputs(
        Time sampleTime, double currentTime, bool isMinorStep, const States& states, double gravity)
    {
        return {states[0], bounces};
    }

    double zeroCrossings(Time sampleTime, double currentTime, const States& states, double gravity)
    {
        return states[0];
    }

    void updateStates(Time sampleTime, double currentTime, States& states, double gravity)
    {
        if (states[0] <= 0 && states[1] < 0)
        {
            states[0] = 0;
            states[1] *= -0.5;
            bounces += 1;
        }
    }

The solver stops just after the zero crossing, when the height is a bit less than zero. Without ``states[0] = 0``, the next step could start and end below
zero, and that bounce would be lost.

The memory of the block that is not a continuous state is in ``static`` variables, such as ``bounces``. Each block has its own library, so two blocks with the
same code do not share them.

.. note::
    Only ``updateStates`` can change the ``static`` variables, because the solver also calls the other functions in steps that can be later discarded.

The compiler, CMake and Eigen are needed, as explained in :ref:`optional-packages`. The compiled code is saved in the folder
``build/shared_library``, next to the model.
