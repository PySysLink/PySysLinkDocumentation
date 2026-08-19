# PySysLink – Open Source Block-Based Simulation Framework

**PySysLink** is a modular, open source simulation framework inspired by tools like Simulink. Designed for scientific computing, control engineering, and dynamic system modeling, PySysLink lets you define and simulate complex systems using a flexible architecture powered by **C++**, **Python**, and **VSCode**.

📘 **Documentation**: [https://pysyslink.readthedocs.io/en/latest/](https://pysyslink.readthedocs.io/en/latest/)
**Github Organization**: [https://github.com/PySysLink](https://github.com/PySysLink)

## 🧩 What is PySysLink?

PySysLink is an open and extensible alternative to proprietary simulation tools. It allows users to:

- ⚙️ **Define simulation models** using a visual block editor.
- 🔄 **Run dynamic system simulations**, model physical systems, control loops, and cyber-physical architectures in a unified simulation engine.
- 🧱 **Create and load plug-ins** for defining new blocks with greate flexibility.
- 🐍 **Control simulations from Python**, using high-performance bindings to the C++ core.

## 🚀 Key Features

- **Modular Architecture:** Core simulation logic is decoupled from block implementations.
- **Plug‑In Support:** Easily add new block libraries without modifying the core engine.
- **C++ Core, Python Integration:** Use a high-performance C++ backend with Python interfaces for parameter initialization, execution, and full simulation control
- **Text-Based Model Definitions:** Easily write and share simulation models using human-readable config files.
- **Open and Community‑Driven:** An open source alternative to proprietary simulation tools, built using widely adopted programming standards.

## PySysLink Structure

### Simulation Workflow

Below is the end‑to‑end flow of a typical PySysLink simulation:

![structure](./_static/media/compilation_and_simulation.drawio.png "PySysLink Structure")

1. **Visual Modeling**  
   - You design your system in **PySysLinkEditor** (a VS Code extension) using a drag‑and‑drop block interface.  
   - The editor saves your model as a JSON document with **high‑level blocks**, visual coordinates, and parameter expressions.

2. **Compilation**  
   - When you launch a simulation, the **PySysLinkToolkit** (Python library) transforms the high‑level JSON into a **low‑level YAML** representation.  
   - The YAML model contains only elemental, simulable blocks, without UI metadata or nested subsystems.

3. **Simulation Execution**  
   - **PySysLinkBase** (C++ core engine) loads the YAML file, instantiates each block, and runs the simulation loop.  
   - Outputs are written to JSON or HDF5 files for further analysis.

4. **Result Visualization**  
   - Back in VS Code, **PySysLinkEditor** reads the simulation outputs and renders plots or display blocks inline, giving you immediate feedback on your model’s behavior.

---

### Plugin Architecture

PySysLink’s power comes from its flexible plug‑in model, allowing you to extend both high and low‑level functionality without touching the core code:

![structure](./_static/media/pysyslink_general_structure.drawio.png "PySysLink Structure")


#### 1. Low‑Level Plug‑Ins (PySysLinkBase)

- **BlockTypeSupport Modules**  
# PySysLink in one page

PySysLink is a block-based simulation framework. A model is edited as a
``.pslk`` document, compiled into a runtime model, and then executed by the
PySysLinkBase simulation engine.

The normal user path is:

1. Build or open a model in the VS Code editor.
2. Compile the model with PySysLinkToolkit.
3. Run the generated model with PySysLinkBase.
4. Inspect display signals and saved output in the editor or another tool.

The editor model contains visual information, block properties, typed ports,
links, and references to configuration files. The Toolkit resolves those
references, validates connections, and produces low-level YAML. The runtime
loads the required plugins, creates the blocks, advances the simulation, and
writes output such as JSON or HDF5.

This separation lets the editor and compiler evolve without putting visual
metadata into the runtime model. It also means that a ``.pslk`` file is not
usually a self-contained runtime input: its referenced configuration and plugin
paths must be available when it is compiled and run.

For the detailed lifecycle and plugin boundaries, see :doc:`architecture`.
