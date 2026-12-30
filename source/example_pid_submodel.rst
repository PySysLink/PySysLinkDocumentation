Reusable PID as a Submodel
==========================

In this example a PID controller is saved in its own file, and used to control the temperature of two different ovens. A submodel is a
block with its own parameters, that can be used in any number of models.

.. note::
    The full model is available in `pid_submodel <https://github.com/PySysLink/PySysLinkExamples/tree/main/pid_submodel>`_. The library also has a complete
    :block:`PID` block, that is used in :doc:`example_dc_motor`.

System Description
------------------

The temperature of each oven depends on its power with a gain :math:`K` and two time constants:

.. math::

    G(s) = \frac{K}{(T_1 s + 1)(T_2 s + 1)}

The controller has the proportional and integral parts of the error, and the derivative of the measurement with a filter:

.. math::

    U(s) = K_p \left( 1 + \frac{1}{T_i s} \right) E(s) - \frac{K_p T_d s}{1 + s / N} Y(s)

Submodel
--------

Create a Submodel
~~~~~~~~~~~~~~~~~

Add the :block:`submodel` block of the palette to a model, and double click on it. Write the name of the new file, ``pid.spslk``, and click on
**Open submodel**. The file is opened in the same editor, where its content is drawn as in any other model:

.. image:: _static/media/pid_submodel/submodel.png
    :alt: Content of the submodel

The :block:`input_port` and :block:`output_port` blocks are the ports of the submodel, and their names are shown next to the block that uses it.

The **Context** is the block where the submodel is being used. Its variables and the results of its scopes are the ones that are shown
while the submodel is edited.

Define its Parameters
~~~~~~~~~~~~~~~~~~~~~

Click on **Edit mask** to define the parameters of the submodel:

.. image:: _static/media/pid_submodel/mask.png
    :alt: Mask of the submodel
    :width: 70%

The mask has the text of the block and its parameters, in YAML:

.. code-block:: yaml

    blockText: PID
    configurationValues:
      - {name: Kp, type: double, defaultValue: 1.0, label: Proportional gain}
      - {name: Ti, type: double, defaultValue: 10.0, unit: s, label: Integral time}
      - {name: Td, type: double, defaultValue: 1.0, unit: s, label: Derivative time}

The initialization script calculates other variables from them:

.. code-block:: python

    Ki = Kp / Ti
    Kd = Kp * Td

    # The noise of the measurement is filtered ten times faster than the derivative
    N = 10 / Td

The blocks of the submodel use both. For example, the gain of the integral is ``Ki``, and the derivative is a :block:`TransferFunction` whose
numerator is ``[-Kd * N, 0]`` and its denominator ``[1, N]``. **Check mask** shows the errors and the value of the variables.

System Model
------------

After saving the submodel, the blocks that use it have its ports and its parameters. The model has two of them, with the same file:

.. image:: _static/media/pid_submodel/diagram.png
    :alt: Model with two ovens and two controllers

Each one has its own values:

.. image:: _static/media/pid_submodel/pid_properties.png
    :alt: Properties of a block with the submodel
    :width: 70%

They are calculated in the ``init_script.py`` of the model, to cancel the time constants of each oven:

.. code-block:: python

    # Two ovens with different sizes.
    # Their gains are in degrees for each kW, and their time constants in seconds.
    setpoint = 150.0

    small_gain, small_slow, small_fast = 100.0, 60.0, 5.0
    large_gain, large_slow, large_fast = 40.0, 240.0, 20.0


    def tune(gain, slow, fast, response_time):
        """Parameters of the PID that cancel the time constants of the oven,
        for a response of first order"""
        integral_time = slow + fast
        return {
            "Kp": integral_time / (gain * response_time),
            "Ti": integral_time,
            "Td": slow * fast / integral_time,
        }


    small_pid = tune(small_gain, small_slow, small_fast, response_time=30.0)
    large_pid = tune(large_gain, large_slow, large_fast, response_time=90.0)

Results
-------

.. image:: _static/media/pid_submodel/temperatures.png
    :alt: Temperature of the two ovens
    :width: 80%

Both temperatures reach the setpoint of 150 degrees with a response similar to the one of a first order system. The small oven gets to
63 % of the setpoint 34 seconds after the step, and the large one after 104 seconds. They are a bit slower than their
``response_time``, because the derivative only uses the measurement.
