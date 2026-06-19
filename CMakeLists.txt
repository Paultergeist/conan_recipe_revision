cmake_minimum_required(VERSION 3.15)
project(recipe_revision CXX)

message(STATUS "CONAN_PACKAGE_REF: ${CONAN_PACKAGE_REF}")
message(STATUS "CONAN_PACKAGE_REVISION: ${CONAN_PACKAGE_REVISION}")


add_library(recipe_revision src/recipe_revision.cpp)
target_include_directories(recipe_revision PUBLIC include)



set_target_properties(recipe_revision PROPERTIES PUBLIC_HEADER "include/recipe_revision.h")
install(TARGETS recipe_revision)
