Project
-------

The ``CMakeLists.txt`` is the same as in :block:`CMakeBlock`. The library exports a function for the outputs and another one for the derivatives of the continuous
states, whose names are in ``ComputeFunctionName`` and ``DerivativesFunctionName``. They call functions like the ones of
:block:`CppBlockEmbeddedContinuous`, where the continuous states are explained:

.. code-block:: cpp

    #include <memory>
    #include <tuple>
    #include <vector>

    #include <BlockTypeSupports/SharedLibrarySupport/SharedLibraryBlockApi.h>

    using namespace BlockTypeSupports::SharedLibrarySupport;
    using Time = std::shared_ptr<PySysLinkBase::SampleTime>;
    using States = std::vector<double>;

    // A ball that falls. The states are the height and the speed, and the input is the gravity
    States derivatives(Time sampleTime, double currentTime, const States& states, double gravity)
    {
        return {states[1], -gravity};
    }

    std::tuple<double> compute(Time sampleTime, double currentTime, bool isMinorStep, const States& states, double gravity)
    {
        return {states[0]};
    }

    extern "C" void computeBlock(
        const Time& sampleTime,
        double currentTime,
        bool isMinorStep,
        const States& states,
        const std::vector<SignalValue>& inputs,
        std::vector<SignalValue>& outputs)
    {
        InvokeTypedContinuousFunction<&compute>(sampleTime, currentTime, isMinorStep, states, inputs, outputs);
    }

    extern "C" void computeDerivatives(
        const Time& sampleTime,
        double currentTime,
        const States& states,
        const std::vector<SignalValue>& inputs,
        std::vector<double>& values)
    {
        InvokeTypedDerivatives<&derivatives>(sampleTime, currentTime, states, inputs, values);
    }

Sudden changes
--------------

To make the ball bounce, export two more functions and write their names in ``ZeroCrossingsFunctionName`` and ``UpdateFunctionName``. The first one makes the
solver stop when the height is zero, and the second one changes the states:

.. code-block:: cpp

    double crossings(Time sampleTime, double currentTime, const States& states, double gravity)
    {
        return states[0];
    }

    void update(Time sampleTime, double currentTime, States& states, double gravity)
    {
        if (states[0] <= 0 && states[1] < 0)
        {
            states[0] = 0;
            states[1] *= -0.5;
        }
    }

    extern "C" void zeroCrossingsOfBlock(
        const Time& sampleTime,
        double currentTime,
        const States& states,
        const std::vector<SignalValue>& inputs,
        std::vector<double>& values)
    {
        InvokeTypedContinuousZeroCrossings<&crossings>(sampleTime, currentTime, states, inputs, values);
    }

    extern "C" void updateBlock(
        const Time& sampleTime,
        double currentTime,
        States& states,
        const std::vector<SignalValue>& inputs)
    {
        InvokeTypedContinuousUpdate<&update>(sampleTime, currentTime, states, inputs);
    }

The function of ``UpdateFunctionName`` is called at each step that the solver accepts or, if ``SampleTime`` is not ``-1``, with that period. It is the only one
that can change the memory of the block.

Requirements
------------

The compiler, CMake and Eigen are needed, as explained in :ref:`optional-packages`. The folder of the project can be relative to the one of
the model.
