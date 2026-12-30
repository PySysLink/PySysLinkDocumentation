# Introduction

**PySysLink** is a modular, open source simulation framework inspired by tools like Simulink. Designed for scientific computing, control engineering, and dynamic system modeling, PySysLink lets you define and simulate complex systems using a flexible architecture powered by **C++**, **Python**, and **VS Code**.

The source code is available in the [GitHub organization](https://github.com/PySysLink).

## What is PySysLink?

PySysLink is an open and extensible alternative to proprietary simulation tools. It allows users to:

- **Define simulation models** using a visual block editor.
- **Run dynamic system simulations**, model physical systems, control loops, and cyber-physical architectures in a unified simulation engine.
- **Combine different kinds of models** in the same simulation, such as C++ and Python code, FMU files, SPICE circuits and VHDL designs.
- **Create and load plugins** for defining new blocks with great flexibility.

## Simulation Workflow

Below is the end‑to‑end flow of a typical PySysLink simulation:

![Workflow of a simulation](./_static/media/compilation_and_simulation.drawio.png "Simulation workflow")

1. **Visual Modeling**  
   - You design your system in **PySysLinkEditor** (a VS Code extension) using a drag‑and‑drop block interface.  
   - The editor saves your model as a JSON document with **high‑level blocks**, visual coordinates, and parameter expressions.

2. **Compilation**  
   - When you launch a simulation, the **PySysLinkToolkit** (Python library) transforms the high‑level JSON into a **low‑level YAML** representation. The parameter expressions are evaluated with the variables of the initialization script.  
   - The YAML model contains only elemental, simulable blocks, without UI metadata or nested subsystems.

3. **Simulation Execution**  
   - The toolkit starts **PySysLinkBase** (C++ core engine), which loads the YAML file, instantiates each block, and runs the simulation loop.  
   - Outputs are written to JSON or HDF5 files for further analysis.

4. **Result Visualization**  
   - Back in VS Code, **PySysLinkEditor** shows the results in the scope and display blocks of the model, giving you immediate feedback on its behavior.

## General Structure

PySysLink is divided in layers. Each one only knows the format of the data that it exchanges with the next one, so a model can be edited, compiled or simulated independently:

![General structure of PySysLink](./_static/media/pysyslink_general_structure.drawio.png "General structure")

PySysLink’s power comes from its flexible plugin model, allowing you to extend both high and low‑level functionality without touching the core code:

- **High level plugins** are used by the toolkit. They define how the blocks look in the editor, their properties, and how they are compiled. For example, a subsystem is replaced by its content, and a PID by the elemental blocks that calculate it.
- **BlockTypeSupport plugins** are used by the engine. Each one teaches the engine to execute a type of block, for example the ones written in Python or the ones of an FMU file.
- **Block libraries** contain the low level blocks. The basic blocks are a C++ library that is installed with the engine.
