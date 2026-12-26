# Installation

The library requires Python 3.10 or later and has no runtime dependencies.

Install it from [PyPI](https://pypi.org/project/ocsf-json-schema/):

```shell
pip install ocsf-json-schema
```

Or, if you use UV to manage your project:

```shell
uv add ocsf-json-schema
```

Import the supported Python interface from `ocsf_json_schema` (underscores,
rather than the hyphens used in the package name).

The package includes copies of OCSF schema exports. Once installed, it can
generate schemas without connecting to the Internet or downloading individual
event schemas. You can also supply your own export.

## Optional validation

This library generates JSON Schema; it does not validate event instances.
Install a separate validator that supports JSON Schema Draft 2020-12 if you
want to validate events. For the examples in this documentation, install
[jsonschema](https://pypi.org/project/jsonschema/) separately:

```shell
pip install jsonschema
```

**jsonschema is not required to generate schemas.** You can use other
validators or export the generated schema for consumption outside Python.

See [Quickstart](quickstart.md) for the complete generation and validation flow.
