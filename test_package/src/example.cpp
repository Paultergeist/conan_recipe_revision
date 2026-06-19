#include "recipe_revision.h"
#include <vector>
#include <string>

int main() {
    recipe_revision();

    std::vector<std::string> vec;
    vec.push_back("test_package");

    recipe_revision_print_vector(vec);
}
