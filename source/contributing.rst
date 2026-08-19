Contributing
============

Source builds and plugin development are separate from the normal user
installation. The repositories under the PySysLink organization contain the
runtime, block interfaces, block libraries, Toolkit, editor, and documentation.

Typical development areas
-------------------------

* PySysLinkBase and its bundle use CMake.
* Toolkit development uses an editable Python installation and pytest.
* Editor development uses npm scripts for compilation, linting, and tests.
* Documentation uses Sphinx and Doxygen.

.. code-block:: bash

    python -m pip install -e ".[test]"
    pytest

.. code-block:: bash

    npm install
    npm run compile
    npm run lint
    npm test

.. code-block:: bash

    python -m pip install -r requirements.txt
    doxygen Doxyfile.in
    make html

.. note:: TODO: verify

   Replace these commands with repository-specific checkout and build steps,
   including the required CMake options and supported Python/Node versions.
