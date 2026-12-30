Embedded Python and C++ Code
============================

This example controls the speed of a vehicle with a digital controller written in Python. The drag of the vehicle is a block written in
C++.

.. note::
    The full model is available in `embedded_code <https://github.com/PySysLink/PySysLinkExamples/tree/main/embedded_code>`_. The Python and C++ blocks need some of the
    :ref:`optional packages <optional-packages>`.

System Description
------------------

The speed :math:`v` of the vehicle depends on the control :math:`u` and on the drag, which is proportional to the square of the speed:

.. math::

    \frac{dv}{dt} = u - c \, v \, |v|

The controller is a discrete PI, that is executed every :math:`T` = 0.2 seconds with the error :math:`e` of the speed:

.. math::

    u_k = K_p e_k + K_i \sum_{j=0}^{k} T e_j

System Model
------------

.. image:: _static/media/embedded_code/diagram.png
    :alt: Model with the controller and the vehicle

The controller is discrete and the vehicle is continuous. The :block:`ContinuousToDiscrete` block samples the speed, and the
:block:`DiscreteToContinuous` one keeps the control constant until the next sample.

Controller in Python
~~~~~~~~~~~~~~~~~~~~

The :block:`PythonBlockEmbedded` block has its code in its properties:

.. image:: _static/media/embedded_code/controller.png
    :alt: Properties of the PythonBlockEmbedded block
    :width: 70%

The complete code is:

.. code-block:: python

    class Controller:
        """A PI controller, that keeps the integral of the error between the samples"""

        def __init__(self, parameters):
            self.kp = parameters["kp"]
            self.ki = parameters["ki"]
            self.integral = 0.0

        def compute_outputs(self, sample_time, current_time, is_minor_step, reference, measurement):
            error = reference - measurement
            self.integral += sample_time * error
            return self.kp * error + self.ki * self.integral

- ``EntryPoint``: The name of the class or function to use. A class can keep values between the samples, such as the integral.
- ``InputPortTypes`` and ``OutputPortTypes``: The number of ports of the block, and the type of each one. The inputs are the last arguments of ``compute_outputs``.
- ``Parameters``: A Python expression, that is received when the object is created. It can use the variables of the initialization script.
- ``SampleTime``: The code is executed with this period, in seconds.

Drag in C++
~~~~~~~~~~~

The :block:`CppBlockEmbedded` block is similar, but its code is compiled when the simulation starts. It returns a tuple with an element for
each output:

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

Its ``SampleTime`` is ``-1``, which means that it is inherited from the block that is connected to its input. Since the speed is
continuous, the solver calls this code in all its steps, and the speed of C++ is an advantage.

.. note::
    The compiled code is saved in the ``build`` folder, next to the model. It is only compiled again if it changes.

Results
-------

.. image:: _static/media/embedded_code/speed.png
    :alt: Speed of the vehicle
    :width: 80%

The reference changes from 0 to 2 at 1 second. The proportional part gives a fast response, and the integral removes the rest of
the error slowly. The control is only calculated every 0.2 seconds:

.. image:: _static/media/embedded_code/control.png
    :alt: Output of the controller
    :width: 80%

In steady state the control has to compensate the drag, so it goes to :math:`0.8 \cdot 2^2 = 3.2`.
