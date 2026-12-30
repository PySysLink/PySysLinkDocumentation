Code
----

The code defines the function ``computeOutputs``. It has one argument for each input port after the first three, and returns a tuple with one
value for each output port. The types must be the ones of ``InputPortTypes`` and ``OutputPortTypes``:

.. code-block:: cpp

    #include <cmath>
    #include <memory>
    #include <tuple>

    std::tuple<double> computeOutputs(
        std::shared_ptr<PySysLinkBase::SampleTime> sampleTime,
        double currentTime,
        bool isMinorStep,
        double speed)
    {
        return {speed * std::abs(speed)};
    }

The compiler, CMake and Eigen are needed, as explained in :ref:`optional-packages`. The compiled code is saved in the folder
``build/shared_library``, next to the model.

Zero crossings
~~~~~~~~~~~~~~

In continuous time, the solver can step over the instant when the block changes its behavior. If the code also defines the function
``zeroCrossings``, with the same arguments except ``isMinorStep``, the solver stops when the value that it returns changes its sign. To
return several ones, use a ``std::vector<double>``:

.. code-block:: cpp

    double zeroCrossings(
        std::shared_ptr<PySysLinkBase::SampleTime> sampleTime,
        double currentTime,
        double speed)
    {
        return speed;
    }

It must always return the same number of values, and it must not change the state of the block.
