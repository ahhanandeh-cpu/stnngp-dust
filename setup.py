"""Builds the C core (src/stnngp_dust/stnngp_core.c) as a shared library inside the package."""
import sys

from setuptools import Extension, setup

extra = [] if sys.platform == "win32" else ["-O3"]
setup(ext_modules=[Extension("stnngp_dust._core",
                             sources=["src/stnngp_dust/_coremodule.c", "src/stnngp_dust/stnngp_core.c"],
                             extra_compile_args=extra,
                             libraries=[] if sys.platform == "win32" else ["m"])])
