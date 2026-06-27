cmake_minimum_required(VERSION 3.8)
project(cleaningbot)

if(CMAKE_COMPILER_IS_GNUCXX OR CMAKE_CXX_COMPILER_ID MATCHES "Clang")
  add_compile_options(-Wall -Wextra -Wpedantic)
endif()

find_package(ament_cmake REQUIRED)

# Install directories so they map to 'package://cleaningbot/...' syntax paths
install(
  DIRECTORY
    launch
    urdf
    meshes
    config
    maps
    rviz
    scripts
  DESTINATION
    share/${PROJECT_NAME}
)
install(
 PROGRAMS
  scripts/coverage_cleaner.py
  DESTINATION lib/${PROJECT_NAME}
)
ament_package()
