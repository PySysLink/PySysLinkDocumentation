Roadmap
-------

This page is a planning note, not a list of guaranteed features. It should be
reviewed against the current repositories and releases.

Editor 
~~~~~~~

* Improve top controls
* File selection default to relative path
* Visual indicator of unconnected links
* There is a bug where connecting the source of a link to another link generates a dangling link

Toolkit 
~~~~~~~

* Introduce default paths for plugin discovery (both low and high level)
* Evaluate the possibility of default file names for init, sim config and toolkit config
* Introduce submodel support (model on different file)
* What to do with inputs and outputs of top models?

PySysLinkBase
~~~~~~~

* Profile and optimize
* Event based blocks
* Improve simulation environment, entrypoint, arguments, configuration...
* Uninterrupted live simulation, currently programmed but not tested lately
* Study a way to compile without plugins, for single binary 
* Support Windows
* Study the possibility of supporting microcontrollers

Plugins and Block Libraries
~~~~~~~

* Python support: compile against many python versions, select using configuration, support venv-s, improve block interface
* Communication support: support serial interface, mqtt, sockets, maybe ROS or EPICS
* FMU import and export
* Open Modelica
* ngspice
* Julia
* Matlab/Octave/Scilab
* Basic block libraries, take inspiration from Scilab Xcos
* Maybe side project of state machines visual programming

General
~~~~~~~

* Logging is to be addressed, probably with tag based logs
* Study the possibility of code generation
* Create schemas and specs for the different files of PySysLink

