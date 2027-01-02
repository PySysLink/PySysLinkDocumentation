Code
----

The code is the same as in :block:`JuliaBlockEmbedded`, where it is explained. The file can have any name, and it can include other files with a path that
is relative to its folder, such as ``include("filters.jl")``. Each block loads its own copy of the code, so two blocks with the same file do not
share their memory.

The file can also be used outside of PySysLink, for example to test its functions in the terminal of Julia.
