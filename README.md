[![Tests](https://github.com/bitdull/ocsf-json-schema/actions/workflows/main.yml/badge.svg?branch=main)](https://github.com/bitdull/ocsf-json-schema/actions/workflows/main.yml)
![Coverage Badge](https://img.shields.io/endpoint?url=https://gist.githubusercontent.com/nsmithuk/824252bf9b4b86bcfc3957470772da20/raw/ocsf-json-schema.json)
[![PyPI Downloads](https://static.pepy.tech/personalized-badge/ocsf-json-schema?period=total&units=INTERNATIONAL_SYSTEM&left_color=GRAY&right_color=GREEN&left_text=downloads)](https://pepy.tech/projects/ocsf-json-schema)

# OCSF JSON Schema

## Overview

This project provides a tool for generating [JSON Schema](https://json-schema.org/draft/2020-12) files that can
be used for validating instances of events that follow the Open Cybersecurity Schema Framework.

## Project Goal

The goal of this project is to generate OCSF JSON Schema files locally using Python, eliminating the need to download them from [schema.ocsf.io](https://schema.ocsf.io). Given the large number of possible variations across OCSF versions, classes, objects, and profiles, this approach provides a more efficient way to validate events—especially when dealing with diverse inputs. It is particularly useful in air-gapped environments, where schemas must be generated and events validated without access to external servers.

OCSF JSON Schemas are complex, consisting of numerous interrelated classes and objects spanning multiple schema versions. Additionally, the structure must adapt based on the selected OCSF profiles. This tool generates schemas that closely align with those from [schema.ocsf.io](https://schema.ocsf.io) but introduces key differences:

- **Explicit JSON Schema Draft Version**: We explicitly define [JSON Schema Draft 2020-12](https://json-schema.org/draft/2020-12) and validate our outputs against it. The schemas from `schema.ocsf.io` do not specify a draft version.  
- **Extended Features**: We add support for the `deprecated` flag, as well as the `at_least_one` and `just_one` constraints.  
- **Absolute `$id` References**: Classes and objects are assigned absolute `$id` values corresponding to their canonical URIs on `schema.ocsf.io`, ensuring consistency.  

## OCSF Versions

The following OCSF versions are packaged for convenience in [src/ocsf_json_schema/ocsf/](src/ocsf_json_schema/ocsf/).

- 1.0.0
- 1.0.0-rc.2
- 1.0.0-rc.3
- 1.1.0
- 1.2.0
- 1.3.0
- 1.4.0
- 1.5.0
- 1.6.0
- 1.7.0
- 1.8.0
- 1.9.0
- 1.10.0

You can list the locally available versions programmatically:

```python
from ocsf_json_schema import get_packaged_versions

print(sorted(get_packaged_versions()))
```

You can also [bring your own schema](#bring-your-own-schema) if required or desired.

The [schema files README](src/ocsf_json_schema/ocsf/README.md) describes how to generate optional Pickle files for a slight performance boost.

> [!WARNING]
> If a matching Pickle file exists, `get_ocsf_schema()` loads it in preference to JSON. Unpickling an untrusted file can execute arbitrary code. Only use Pickle files you have generated yourself from trusted schema data, and keep the schema directory trusted. Use trusted version identifiers, rather than passing unvalidated input to `get_ocsf_schema()`.

## Installation

Requires Python 3.10 or above. There are no runtime dependencies.

```shell
pip install ocsf-json-schema
```

## Usage

### Lookup class schemas

This will generate the JSON schema for:
- OCSF Schema 1.4.0
- The 'authentication' class (3002)
- With the 'cloud' and 'datetime' profiles
- Including the schema of all referenced OCSF objects embedded.

```python
import json
from ocsf_json_schema import get_ocsf_schema, OcsfJsonSchemaEmbedded

# Loads the packaged 1.4.0 version of the OCSF Schema
ocsf_schema = OcsfJsonSchemaEmbedded(get_ocsf_schema(version='1.4.0'))

# If you only have the class_uid, you can look up the class_name.
class_name = ocsf_schema.lookup_class_name_from_uid(class_uid=3002)

# Returns the JSON schema for the 'authentication' class, 
# with the 'cloud' and 'datetime' profiles applied.
json_schema = ocsf_schema.get_class_schema(
    class_name=class_name, profiles=['cloud', 'datetime']
)

# See what was generated.
print(json.dumps(json_schema, indent=2))
```

If you don't want objects embedded, i.e. you want the schema only for the class itself, you can
use `OcsfJsonSchema` rather than `OcsfJsonSchemaEmbedded`. Non-embedded schemas contain references to other OCSF objects;
an offline validator must resolve those references locally. Use `OcsfJsonSchemaEmbedded` to include the referenced
objects within a single schema for offline validation.

### Lookup extension classes

Extension class names include the extension prefix. For example, OCSF 1.10.0 includes the Windows registry key query class:

```python
from ocsf_json_schema import get_ocsf_schema, OcsfJsonSchemaEmbedded

ocsf_schema = OcsfJsonSchemaEmbedded(get_ocsf_schema(version='1.10.0'))

class_name = ocsf_schema.lookup_class_name_from_uid(class_uid=205004)
assert class_name == 'win/registry_key_query'

json_schema = ocsf_schema.get_class_schema(class_name=class_name)
```

### Lookup object schemas

This will generate the JSON schema for:
- OCSF Schema 1.4.0
- The 'metadata' object
- With the 'cloud' and 'datetime' profiles
- Including the schema of all referenced OCSF objects embedded.

```python
import json
from ocsf_json_schema import get_ocsf_schema, OcsfJsonSchemaEmbedded

# Loads the packaged 1.4.0 version of the OCSF Schema
ocsf_schema = OcsfJsonSchemaEmbedded(get_ocsf_schema(version='1.4.0'))

# Returns the JSON schema for the 'metadata' object, 
# with the 'cloud' and 'datetime' profiles applied.
json_schema = ocsf_schema.get_object_schema(
    object_name='metadata', profiles=['cloud', 'datetime']
)

# See what was generated.
print(json.dumps(json_schema, indent=2))
```

If you don't want other objects embedded, i.e. you want the schema only for the object itself, you can 
use the `OcsfJsonSchema` rather than `OcsfJsonSchemaEmbedded`.

### Lookup class or object schemas by their URI

Absolute OCSF schema URIs can be used to look up schemas locally; this method does not make network requests. For example:
- https://schema.ocsf.io/schema/1.4.0/classes/authentication?profiles=cloud,datetime
- https://schema.ocsf.io/schema/1.4.0/objects/metadata?profiles=cloud,datetime

This will generate the JSON schema for:
- OCSF Schema 1.4.0
- The 'authentication' class (3002)
- With the 'cloud' and 'datetime' profiles
- Including the schema of all referenced OCSF objects embedded.

```python
import json
from ocsf_json_schema import get_ocsf_schema, OcsfJsonSchemaEmbedded

# Loads the packaged 1.4.0 version of the OCSF Schema
ocsf_schema = OcsfJsonSchemaEmbedded(get_ocsf_schema(version='1.4.0'))

# Returns the JSON schema for the 'authentication' class, 
# with the 'cloud' and 'datetime' profiles applied.
json_schema = ocsf_schema.get_schema_from_uri(
    uri="https://schema.ocsf.io/schema/1.4.0/classes/authentication?profiles=cloud,datetime"
)

# See what was generated.
print(json.dumps(json_schema, indent=2))
```

## Bring your own schema

If you want to use a version of the OCSF schema that's not packaged (`-dev` instances, for example), then you can
bring your own schema.

For example, download the dev schema:
```shell
curl -o 1.11.0-dev.json https://schema.ocsf.io/1.11.0-dev/export/v2/schema
```
Then load the downloaded schema locally:

```python
import json
from ocsf_json_schema import OcsfJsonSchemaEmbedded

with open("1.11.0-dev.json", 'r', encoding='utf-8') as file:
    schema_from_file = json.load(file)

# Loads the version of the OCSF Schema from the above file.
ocsf_schema = OcsfJsonSchemaEmbedded(schema_from_file)

# If you only have the class_uid, you can lookup the class_name.
class_name = ocsf_schema.lookup_class_name_from_uid(class_uid=3002)

# Returns the JSON schema for the 'authentication' class, 
# with the 'cloud' and 'datetime' profiles applied.
json_schema = ocsf_schema.get_class_schema(
    class_name=class_name, profiles=['cloud', 'datetime']
)

# See what was generated.
print(json.dumps(json_schema, indent=2))
```

## Validate an OCSF log against the schema

> [!NOTE]
> The validation process itself is outside the scope of this project, but here's an example of how you _could_ do it.
> `jsonschema` isn't a dependency of `ocsf-json-schema`, so you'll need to install it yourself if you wish to use it.

The generated JSON Schema files can be used with any JSON validator that supports Draft 2020-12, such as Python's `jsonschema`:

```shell
pip install jsonschema
```

Assuming you have an instance of a OCSF event in the file `authentication.log.json`:
```python
import json
from jsonschema import validate, exceptions
from ocsf_json_schema import get_ocsf_schema, OcsfJsonSchemaEmbedded

# Loads the packaged 1.4.0 version of the OCSF Schema
ocsf_schema = OcsfJsonSchemaEmbedded(get_ocsf_schema(version='1.4.0'))

# Returns the JSON schema for the 'authentication' class, 
# with the 'cloud' and 'datetime' profiles applied.
json_schema = ocsf_schema.get_class_schema(
    class_name='authentication', profiles=['cloud', 'datetime']
)

with open("authentication.log.json", 'r', encoding='utf-8') as file:
    log_file = json.load(file)

try:
    validate(instance=log_file, schema=json_schema)
    print("Log is valid.")
except exceptions.ValidationError as e:
    print(f"Log is invalid: {e.message}")
except exceptions.SchemaError as e:
    print(f"JSON Schema is invalid: {e.message}")
```

### Notes on validation

- Most OCSF attribute types do not permit `null`, although `json_t` explicitly supports it. Omit optional attributes when no value is available rather than setting them to `null`, unless the schema permits it. Required attributes still need valid values.
- If you are validating a file that was previously parquet, be careful of fields that should be a dictionary, but may have been converted to a list of tuples. The validator will expect these fields to be a dictionary. This will most likely occur for fields of type `object`. For example, `unmapped`.

## Development

Install Hatch and run the tests from the repository root. Hatch creates the development environment and installs the dependencies defined in `pyproject.toml`.

```shell
pip install hatch
hatch run dev:pytest
```

## Build

Build the source distribution and wheel with Hatch, as used by the release workflow:

```shell
hatch build
```

## Licence

The library is licensed under the MIT License - see [LICENSE](LICENSE).

The bundled OCSF schema data is licensed under the Apache License, Version 2.0 - see [LICENSE.txt](src/ocsf_json_schema/ocsf/LICENSE.txt).
