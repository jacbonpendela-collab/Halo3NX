# Halo 3 - initial Nintendo Switch static-recompilation target.
cmake_minimum_required(VERSION 3.25)
project(halo3 LANGUAGES CXX)

set(CMAKE_CXX_STANDARD 23)
set(CMAKE_CXX_STANDARD_REQUIRED ON)

include(generated/rexglue.cmake)

add_executable(halo3
    src/main.cpp
)

# Start with the SDK's stock Xenos GPU plugin. The MW2NX native renderer is
# game-specific and must not be enabled until Halo 3's D3D command behavior
# has been audited.
rexglue_setup_target(halo3 GPU_PLUGINS xenos)

rexglue_switch_add_nro(halo3 NAME "Halo 3 NX" AUTHOR "Halo3NX" VERSION "0.1.0")
