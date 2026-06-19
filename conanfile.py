import tempfile
from conan import ConanFile
from conan.api.conan_api import ConanAPI
from conan.tools.cmake import CMakeToolchain, CMake, cmake_layout, CMakeDeps


class recipe_revisionRecipe(ConanFile):
    name = "recipe_revision"
    version = "1.0"
    package_type = "library"

    # Optional metadata
    license = "<Put the package license here>"
    author = "<Put your name here> <And your email here>"
    url = "<Package recipe repository url here, for issues about the package>"
    description = "<Description of recipe_revision package here>"
    topics = ("<Put some tag here>", "<here>", "<and here>")

    # Binary configuration
    settings = "os", "compiler", "build_type", "arch"
    options = {"shared": [True, False], "fPIC": [True, False]}
    default_options = {"shared": False, "fPIC": True}

    # Sources are located in the same place as this recipe, copy them to the recipe
    exports_sources = "CMakeLists.txt", "src/*", "include/*"

    def _get_package_ref(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            conan_api = ConanAPI(cache_folder=temp_dir)
            ref, _ = conan_api.export.export(
                path=f"{self.recipe_folder}/conanfile.py",
                name=self.name,
                version=self.version,
                user=self.user,
                channel=self.channel)
            self.output.info(f"Future package reference: {ref}#{ref.revision}")
            return str(ref), ref.revision

    def config_options(self):
        if self.settings.os == "Windows":
            self.options.rm_safe("fPIC")

    def configure(self):
        if self.options.shared:
            self.options.rm_safe("fPIC")

    def layout(self):
        cmake_layout(self)
    
    def generate(self):
        deps = CMakeDeps(self)
        deps.generate()
        tc = CMakeToolchain(self)
        package_ref, package_revision = self._get_package_ref()
        tc.variables["CONAN_PACKAGE_REF"] = package_ref
        tc.variables["CONAN_PACKAGE_REVISION"] = package_revision
        tc.generate()

    def build(self):
        cmake = CMake(self)
        cmake.configure()
        cmake.build()

    def package(self):
        cmake = CMake(self)
        cmake.install()

    def package_info(self):
        self.cpp_info.libs = ["recipe_revision"]

