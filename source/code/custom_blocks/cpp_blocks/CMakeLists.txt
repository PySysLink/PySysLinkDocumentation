cmake_minimum_required(VERSION 3.15)
project(MyCppBlocks LANGUAGES CXX)

if(NOT CMAKE_BUILD_TYPE)
    set(CMAKE_BUILD_TYPE Release CACHE STRING "Build type" FORCE)
endif()

find_package(BlockTypeSupportsBasicCppSupport REQUIRED)
find_package(Eigen3 REQUIRED NO_MODULE)

# Install the library where the simulation engine is
if(CMAKE_INSTALL_PREFIX_INITIALIZED_TO_DEFAULT)
    get_filename_component(ENGINE_PREFIX "${BlockTypeSupportsBasicCppSupport_DIR}/../../.." ABSOLUTE)
    set(CMAKE_INSTALL_PREFIX "${ENGINE_PREFIX}" CACHE PATH "Install path" FORCE)
endif()

# The engine only loads the libraries with a name like libBlockLibraries...BasicCpp.so
add_library(BlockLibrariesMyBlocksBasicCpp MODULE RegisterBlocks.cpp)
target_compile_features(BlockLibrariesMyBlocksBasicCpp PRIVATE cxx_std_17)
target_link_libraries(BlockLibrariesMyBlocksBasicCpp PRIVATE
    BlockTypeSupports::BasicCppSupport::BlockTypeSupportsBasicCppSupport
    Eigen3::Eigen
)
pysyslink_link_logging(BlockLibrariesMyBlocksBasicCpp)

install(TARGETS BlockLibrariesMyBlocksBasicCpp LIBRARY DESTINATION lib/pysyslink_plugins/my_cpp_blocks)
install(FILES my_cpp_blocks.pslkblp.yaml DESTINATION lib/pysyslink_plugins/my_cpp_blocks)
