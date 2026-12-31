Project
-------

The project builds a shared library, whose target is ``TargetName``. It can have any number of files and use other libraries:

.. code-block:: cmake

    cmake_minimum_required(VERSION 3.16)
    project(MyBlock LANGUAGES CXX)

    set(CMAKE_CXX_STANDARD 17)
    set(CMAKE_CXX_STANDARD_REQUIRED ON)

    find_package(PySysLinkBase REQUIRED)
    find_package(BlockTypeSupportsSharedLibrarySupport REQUIRED)

    add_library(pysyslink_block SHARED block.cpp)
    target_include_directories(pysyslink_block PRIVATE
        ${PySysLinkBase_INCLUDE_DIRS}
        ${BLOCK_TYPE_SUPPORTS_SHARED_LIBRARY_SUPPORT_INCLUDE_DIRS})
    target_link_libraries(pysyslink_block PRIVATE PySysLinkBase::PySysLinkBase)

The library exports the function of ``ComputeFunctionName``. ``InvokeTypedFunction`` calls from it a function with the types of the ports,
that is like the one of :block:`CppBlockEmbedded`:

.. code-block:: cpp

    #include <memory>
    #include <tuple>
    #include <vector>

    #include <BlockTypeSupports/SharedLibrarySupport/SharedLibraryBlockApi.h>

    using namespace BlockTypeSupports::SharedLibrarySupport;

    std::tuple<double> compute(
        std::shared_ptr<PySysLinkBase::SampleTime> sampleTime,
        double currentTime,
        bool isMinorStep,
        double input)
    {
        return {2 * input};
    }

    extern "C" void computeBlock(
        const std::shared_ptr<PySysLinkBase::SampleTime>& sampleTime,
        double currentTime,
        bool isMinorStep,
        const std::vector<SignalValue>& inputs,
        std::vector<SignalValue>& outputs)
    {
        InvokeTypedFunction<&compute>(sampleTime, currentTime, isMinorStep, inputs, outputs);
    }

``CMakeConfigureArguments`` has more options for CMake, such as ``-DMY_OPTION=ON``.

Zero crossings
--------------

If the block changes its behavior suddenly in continuous time, export a second function and write its name in ``ZeroCrossingsFunctionName``. The
solver stops at the instants when one of its values changes its sign:

.. code-block:: cpp

    std::vector<double> crossings(std::shared_ptr<PySysLinkBase::SampleTime> sampleTime, double currentTime, double input)
    {
        return {input - 1.0, input + 1.0};
    }

    extern "C" void zeroCrossingsOfBlock(
        const std::shared_ptr<PySysLinkBase::SampleTime>& sampleTime,
        double currentTime,
        const std::vector<SignalValue>& inputs,
        std::vector<double>& values)
    {
        InvokeTypedZeroCrossings<&crossings>(sampleTime, currentTime, inputs, values);
    }

It must always return the same number of values, and it must not change the state of the block.

Requirements
------------

The compiler, CMake and Eigen are needed, as explained in :ref:`optional-packages`. The folder of the project can be relative to the one of
the model.
