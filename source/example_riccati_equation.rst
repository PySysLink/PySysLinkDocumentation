Riccati Equation
================

This example solves the differential Riccati equation of a linear quadratic regulator (LQR). The signals and the state of the model
are matrices, and the equation is built with matrix operations.

.. note::
    The full model is available in `riccati_equation <https://github.com/PySysLink/PySysLinkExamples/tree/main/riccati_equation>`_.

System Description
------------------

For the system :math:`\dot{x} = A x + B u`, the regulator :math:`u = -K x` that minimizes the cost
:math:`\int (x^T Q x + u^T R u) \, dt` is given by the solution :math:`P` of:

.. math::

    \frac{dP}{dt} = A^T P + P A - P S P + Q, \quad S = B R^{-1} B^T, \quad K = R^{-1} B^T P

When the time increases, :math:`P` goes to a constant matrix, that is the solution of the algebraic Riccati equation.

The matrices are ``numpy`` arrays, defined in ``init_script.py``:

.. code-block:: python

    # The differential Riccati equation P' = A' P + P A - P S P + Q,
    # whose solution goes to the one of the LQR controller
    import numpy as np

    A = np.array([[0.0, 1.0], [2.0, -0.5]])
    B = np.array([[0.0], [1.0]])
    Q = np.array([[2.0, 0.0], [0.0, 1.0]])
    R = 0.5
    S = B @ B.T / R

System Model
------------

.. image:: _static/media/riccati_equation/diagram.png
    :alt: Model of the Riccati equation

All the blocks have ``matrix<double>`` as their ``DataType``. Each term of the equation is an input of the :block:`Adder`:

* the :block:`Gain` blocks calculate :math:`P A` and :math:`P S`. The product of matrices depends on the order, so their
  ``Multiplication`` is ``input * gain``;
* :math:`A^T P` is the :block:`Transpose` of :math:`P A`, because :math:`P` is symmetric;
* a :block:`Product`, whose ``Multiplication`` is ``matrix``, calculates :math:`P S P`.

The ``InitialValue`` of the :block:`Integrator` is ``np.eye(2)``, that gives the size of the state. The gain of the regulator is another
``Gain``, this time with ``gain * input``.

Results
-------

A scope does not know which elements of a matrix it has to draw. To choose them, ``Custom plot`` is active in the properties of the
scopes, and its plot is drawn by a Python script:

.. code-block:: python

    P = signals[0]
    # The matrix is symmetric
    for row, column in ((0, 0), (0, 1), (1, 1)):
        plt.plot(P.time, P.values[:, row, column], label=f"P{row + 1}{column + 1}")
    plt.legend()

.. image:: _static/media/riccati_equation/solution.png
    :alt: Elements of the solution of the Riccati equation
    :width: 80%

After about 3 seconds the solution is constant. The last value of the gain is the one of the regulator:

.. image:: _static/media/riccati_equation/gain.png
    :alt: Elements of the gain of the regulator
    :width: 80%

The result can be compared with the solution of the algebraic equation given by SciPy:

.. code-block:: python

    from scipy.linalg import solve_continuous_are

    P = solve_continuous_are(A, B, Q, np.array([[R]]))
    K = B.T @ P / R
