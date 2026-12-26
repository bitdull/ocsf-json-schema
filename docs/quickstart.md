# Quickstart

Suppose you receive OCSF Authentication events (class UID 3002) and want to
validate them against OCSF 1.4.0 without contacting the OCSF schema server.

Install the generator:

```shell
pip install ocsf-json-schema
```

To run the validation portion of the example, also install:

```shell
pip install jsonschema
```

The following script loads the bundled data, generates the schema for the
Authentication class, and validates an example event. No server is needed.

```{testcode} quickstart
from ocsf_json_schema import OcsfJsonSchemaEmbedded, get_ocsf_schema
from jsonschema import Draft202012Validator

# 1. Load the bundled OCSF 1.4.0 schema export.
ocsf = OcsfJsonSchemaEmbedded(get_ocsf_schema("1.4.0"))

# 2. Resolve the event's numeric class UID to its OCSF class name.
class_name = ocsf.lookup_class_name_from_uid(3002)

# 3. Generate a self-contained JSON Schema for the class.
schema = ocsf.get_class_schema(class_name)

# 4. Create an example OCSF Authentication event.
event = {
    "activity_id": 1,
    "category_uid": 3,
    "class_uid": 3002,
    "type_uid": 300201,
    "severity_id": 1,
    "time": 1735689600000,
    "metadata": {
        "version": "1.4.0",
        "product": {"name": "Example product"},
    },
    "user": {"name": "alice"},
    "service": {"name": "Example service"},
}

# 5. Check the generated schema and validate the event.
Draft202012Validator.check_schema(schema)
validator = Draft202012Validator(schema)
validator.validate(event)
print("Event is valid")
```

```{testoutput} quickstart
Event is valid
```

The resulting `schema` is a Python dictionary. Save it as JSON with
`json.dump()` if necessary; it contains the referenced OCSF objects in
`$defs`, so a compatible validator can resolve its references locally.

In a real application, choose the OCSF version, class and profiles that your
event producer uses. Reuse the loaded generator and generated schema (or
validator) for events sharing that combination instead of loading and
generating them for every event.

## Next steps

- [Generating schemas](generating-schemas.md) covers class and object lookups,
  extension names, URIs and the choice between embedded and non-embedded output.
- [Profiles](profiles.md) explains how optional OCSF profiles affect the schema.
- [Validation](validation.md) covers error handling and local reference resolution.
