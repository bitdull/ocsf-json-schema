# OCSF JSON Schema

**Generate JSON Schema for the Open Cybersecurity Schema Framework (OCSF) locally in Python.**

OCSF describes cybersecurity events using a versioned collection of classes,
objects, data types and profiles. This library converts an OCSF schema export
into [JSON Schema Draft 2020-12](https://json-schema.org/draft/2020-12) for a
particular event class or object.

Generate a self-contained schema for offline validation, or generate individual
schemas with references to other OCSF objects. Thirteen OCSF versions are bundled,
including 1.10.0. No runtime dependencies or access to the OCSF schema server
are required for generation.

Start with [Installation](installation.md) and the [Quickstart](quickstart.md).
The guides explain how to select classes and profiles, use your own OCSF schema
export and validate events with a separate JSON Schema validator.

```{toctree}
:maxdepth: 2
:caption: Getting started

installation
quickstart
```

```{toctree}
:maxdepth: 2
:caption: Using the library

generating-schemas
profiles
schema-sources
validation
```

```{toctree}
:maxdepth: 2
:caption: Generated schemas

schema-mapping
limitations
```

```{toctree}
:maxdepth: 2
:caption: API reference

reference/index
```

```{toctree}
:maxdepth: 1
:caption: About the project

GitHub README <https://github.com/bitdull/ocsf-json-schema#readme>
```
