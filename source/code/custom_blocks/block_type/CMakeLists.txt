cmake_minimum_required(VERSION 3.15)
project(MyBlockType LANGUAGES CXX)

if(NOT CMAKE_BUILD_TYPE)
    set(CMAKE_BUILD_TYPE Release CACHE STRING "Build type" FORCE)
endif()

find_package(PySysLinkBase REQUIRED)

# Install the library where the simulation engine is
if(CMAKE_INSTALL_PREFIX_INITIALIZED_TO_DEFAULT)
    get_filename_component(ENGINE_PREFIX "${PySysLinkBase_DIR}/../../.." ABSOLUTE)
    set(CMAKE_INSTALL_PREFIX "${ENGINE_PREFIX}" CACHE PATH "Install path" FORCE)
endif()

# The engine only loads the libraries with a name like libBlockTypeSupports....so
add_library(BlockTypeSupportsMyLanguage MODULE Plugin.cpp)
target_compile_features(BlockTypeSupportsMyLanguage PRIVATE cxx_std_17)
target_link_libraries(BlockTypeSupportsMyLanguage PRIVATE PySysLinkBase::PySysLinkBase)
pysyslink_link_logging(BlockTypeSupportsMyLanguage)

install(TARGETS BlockTypeSupportsMyLanguage LIBRARY DESTINATION lib/pysyslink_plugins/block_type_supports/my_language)
install(FILES my_language.pslkblp.yaml DESTINATION lib/pysyslink_plugins/my_language)
