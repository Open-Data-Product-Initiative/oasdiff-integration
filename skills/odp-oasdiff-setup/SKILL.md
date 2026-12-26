---
name: odp-oasdiff-setup
description: Check whether the installed ODPI oasdiff integration is discoverable by the Open Data Products SDK.
---

Run `odp-oasdiff setup --json` with the Python environment selected for the SDK.
Read `ok`, `sdk_version`, and `capabilities`. A missing command usually means the
integration is installed in another environment. Install the pinned SDK revision
and the plugin together using the repository's README. Report only the capabilities
the installed version declares.
