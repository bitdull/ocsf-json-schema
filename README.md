[![Tests](https://github.com/bitdull/ocsf-json-schema/actions/workflows/publish.yml/badge.svg?branch=main)](https://github.com/bitdull/ocsf-json-schema/actions/workflows/publish.yml)
![Coverage Badge](https://img.shields.io/endpoint?url=https://gist.githubusercontent.com/nsmithuk/824252bf9b4b86bcfc3957470772da20/raw/ocsf-json-schema.json)
[![PyPI Downloads](https://static.pepy.tech/personalized-badge/ocsf-json-schema?period=total&units=INTERNATIONAL_SYSTEM&left_color=GRAY&right_color=GREEN&left_text=downloads)](https://pepy.tech/projects/ocsf-json-schema)

# OCSF JSON Schema

Generate [JSON Schema Draft 2020-12](https://json-schema.org/draft/2020-12)
for the Open Cybersecurity Schema Framework (OCSF) locally in Python.

**[Documentation](https://docs.bitdull.org/ocsf-json-schema/)** ·
[PyPI](https://pypi.org/project/ocsf-json-schema/) ·
[OCSF](https://schema.ocsf.io/)

OCSF JSON Schema requires Python 3.10 or later and has no runtime
dependencies. It includes thirteen OCSF schema exports, from 1.0.0-rc.2
to 1.10.0, and can also load your own export.

## Design

OCSF has many combinations of versions, event classes, objects and profiles.
The library generates JSON Schema for the desired combination without
downloading individual schemas from the OCSF schema server. This is particularly
useful when validating diverse inputs or operating in air-gapped environments.

- **Local generation:** use bundled OCSF exports or provide your own.
- **Class and object lookups:** generate schemas by name or URI; resolve event
  class UIDs to their names, including extension classes.
- **Profile selection:** include the attributes defined by selected OCSF profiles.
- **Self-contained or referenced schemas:** embed all referenced objects in
  a single document using `OcsfJsonSchemaEmbedded`, or generate individual
  schemas with absolute object references using `OcsfJsonSchema`.
- **JSON Schema Draft 2020-12:** explicitly declare the draft version and
  translate supported OCSF types, required attributes, deprecation annotations,
  `at_least_one` and `just_one` constraints.

The library generates schemas rather than validating events. Use a separate
Draft 2020-12-compatible validator for instance validation.

The [documentation](https://docs.bitdull.org/ocsf-json-schema/) covers
installation, a complete generation and validation example, schema sources,
profiles, reference resolution, limitations and the Python API.

## Development

Install Hatch and run the tests from the repository root. Hatch creates the
development environment and installs the dependencies in `pyproject.toml`.

```shell
pip install "hatch>=1.16"
hatch run dev:pytest
```

Build the source distribution and wheel with UV, as used by the release
workflow (Hatchling remains the build backend):

```shell
uv build --no-sources
```

The Test and publish workflow builds the package once, checks its metadata
and tests the built wheel on all supported Python versions. Push a tag equal
to the version in `src/ocsf_json_schema/__about__.py` (without a `v` prefix)
to publish the tested distributions to PyPI using Trusted Publishing. The
release job uses the `pypi` GitHub environment and does not require a PyPI
API token.

The [bundled schema data README](src/ocsf_json_schema/ocsf/README.md) explains
how to update the local OCSF exports and generate optional Pickle files.

## Documentation development

The documentation is maintained in Markdown in `docs/`. Sphinx, MyST and
Furo generate the website; the API reference comes from public Python objects
and docstrings. The Hatch documentation environment uses Python 3.13 and
includes the documentation tools and jsonschema for executable examples. This
does not change the library's Python 3.10 minimum or runtime dependencies.

Build the HTML:

```shell
hatch run docs:sphinx-build -a -W -b html -d docs/_build/doctrees/html docs docs/_build/html
```

Open `docs/_build/html/index.html`. After renaming or removing pages, clean
the generated output before rebuilding:

```shell
hatch run docs:sphinx-build -M clean docs docs/_build
```

Test the executable examples:

```shell
hatch run docs:sphinx-build -W -b doctest -d docs/_build/doctrees/doctest docs docs/_build/doctest
```

The Documentation workflow builds and tests the website on the docs branch
and pull requests to main, and publishes it to GitHub Pages on main.
Configure the repository's Pages source as GitHub Actions; the Bitdull
organisation site provides the custom domain, so no project-specific custom
domain is needed.

No generated HTML should be committed. Update the documentation when changing
the public API or supported behaviour.

## Licence

The library is licensed under the MIT License – see [LICENSE](LICENSE).

The bundled OCSF schema data is licensed under the Apache License, Version 2.0 –
see [LICENSE.txt](src/ocsf_json_schema/ocsf/LICENSE.txt).
