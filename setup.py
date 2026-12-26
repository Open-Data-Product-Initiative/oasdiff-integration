"""Use the shared reference builder for opt-in native builds."""

import os

if os.environ.get("ODPI_REFERENCE_BUILD") == "1":
    from maysano_plugin_build import setup_plugin

    setup_plugin()
else:
    from setuptools import setup

    setup()
