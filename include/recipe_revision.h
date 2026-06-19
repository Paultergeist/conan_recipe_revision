#pragma once

#include <vector>
#include <string>


#ifdef _WIN32
  #define RECIPE_REVISION_EXPORT __declspec(dllexport)
#else
  #define RECIPE_REVISION_EXPORT
#endif

RECIPE_REVISION_EXPORT void recipe_revision();
RECIPE_REVISION_EXPORT void recipe_revision_print_vector(const std::vector<std::string> &strings);
