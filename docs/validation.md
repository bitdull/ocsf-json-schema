# Validation

The library produces JSON Schema Draft 2020-12 dictionaries. It does not
contain a validator or depend on a particular one.

The examples on this page use Python's [jsonschema](https://python-jsonschema.readthedocs.io/)
library. Install it separately:

```shell
pip install jsonschema
```

## Validate a file

Use an embedded schema for self-contained validation. The following example
assumes `authentication.log.json` contains a single OCSF 1.4.0 Authentication
event with no additional profiles.

```python
import json
from jsonschema import Draft202012Validator
from ocsf_json_schema import OcsfJsonSchemaEmbedded, get_ocsf_schema

ocsf = OcsfJsonSchemaEmbedded(get_ocsf_schema("1.4.0"))
schema = ocsf.get_class_schema("authentication")

# Check the generated schema once and reuse the validator for matching events.
Draft202012Validator.check_schema(schema)
validator = Draft202012Validator(schema)

with open("authentication.log.json", "r", encoding="utf-8") as file:
    event = json.load(file)

# Raises jsonschema.exceptions.ValidationError if the event is invalid.
validator.validate(event)
```

A `SchemaError` from `check_schema()` indicates that the generated schema is
not a valid JSON Schema. A `ValidationError` from `validate()` indicates that
the event does not satisfy the schema. File, loading and generation errors
are separate from validation errors.

## Inspect validation errors

Use `iter_errors()` to report multiple errors rather than stopping at the
first one. Here's a deliberately invalid metadata object:

```{testcode} errors
from jsonschema import Draft202012Validator
from ocsf_json_schema import OcsfJsonSchemaEmbedded, get_ocsf_schema

ocsf = OcsfJsonSchemaEmbedded(get_ocsf_schema("1.4.0"))
schema = ocsf.get_object_schema("metadata")
validator = Draft202012Validator(schema)

metadata = {"version": "1.4.0", "product": {"name": 123}}
for error in validator.iter_errors(metadata):
    print(error.json_path, error.message)
```

```{testoutput} errors
$.product.name 123 is not of type 'string'
```

An empty error iterator means that validation found no violations.
For nested or compound constraints, an error's `context` can contain
more detailed failures.

## Resolve non-embedded schemas locally

If you use `OcsfJsonSchema` instead, the generated references point to
absolute OCSF object URIs. The validator needs a way to resolve them. Do
not assume that it will retrieve them automatically or that the remote
schema server produces identical JSON Schema.

With recent versions of jsonschema, use a `referencing.Registry` with a
local retrieval function. The `referencing` library is a dependency of
jsonschema, not of ocsf-json-schema.

```{testcode} resolver
from jsonschema import Draft202012Validator
from ocsf_json_schema import OcsfJsonSchema, get_ocsf_schema
from referencing import Registry, Resource

ocsf = OcsfJsonSchema(get_ocsf_schema("1.4.0"))

def retrieve(uri):
    # Generate the referenced object from the same local OCSF export.
    schema = ocsf.get_schema_from_uri(uri)
    return Resource.from_contents(schema)

registry = Registry(retrieve=retrieve)
schema = ocsf.get_object_schema("metadata")
validator = Draft202012Validator(schema, registry=registry)

validator.validate({
    "version": "1.4.0",
    "product": {"name": "Example product"},
})
print("Metadata is valid")
```

```{testoutput} resolver
Metadata is valid
```

This callback does not fetch anything from the Internet. It is suitable for
schemas generated from trusted local OCSF exports. If you handle arbitrary
schemas, restrict which references your application accepts; the generator's
URI lookup is not a URL trust or authorisation check.

For most applications, embedded schemas are simpler because there is no need
to configure a resolver.

## Practical considerations

- Use the actual event's OCSF version, class and profile combination when
  selecting a schema. Cache validators by that combination if processing
  repeated event types; bound the cache if selections vary significantly.
- Optional attributes normally need to be omitted when unavailable, not set
  to `null`. An attribute of type `json_t` explicitly permits `null`.
- Convert Parquet-derived data back into appropriate JSON-compatible values.
  For example, an object represented as a list of key/value tuples is not a
  JSON object. The `unmapped` field may exhibit this behaviour after conversion.
- JSON Schema validation is structural. Passing it does not imply that a log
  is authentic or that it satisfies all OCSF semantics or business rules.
