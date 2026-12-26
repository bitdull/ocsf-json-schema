# Generating schemas

The input to the generator is the full OCSF schema export, containing the
definitions of classes, objects and data types for a particular OCSF version.
The output of a lookup is a JSON Schema dictionary for one class or object.

## Classes

An OCSF class describes an event, such as Authentication. Use its schema name
or resolve its numeric class UID first. Class UIDs are OCSF class identifiers,
not the event's `type_uid`.

```{testcode} classes
from ocsf_json_schema import OcsfJsonSchemaEmbedded, get_ocsf_schema

ocsf = OcsfJsonSchemaEmbedded(get_ocsf_schema("1.4.0"))

class_name = ocsf.lookup_class_name_from_uid(3002)
schema = ocsf.get_class_schema(class_name)
print(schema["$id"])
```

```{testoutput} classes
https://schema.ocsf.io/schema/1.4.0/classes/authentication
```

If you already know the name, call `ocsf.get_class_schema("authentication")`
directly.

Extension classes use their qualified name, including the extension prefix.
For example, OCSF 1.10.0 includes the Windows Registry Key Query class:

```{testcode} extensions
from ocsf_json_schema import OcsfJsonSchemaEmbedded, get_ocsf_schema

ocsf = OcsfJsonSchemaEmbedded(get_ocsf_schema("1.10.0"))
name = ocsf.lookup_class_name_from_uid(205004)
print(name)
schema = ocsf.get_class_schema(name)
```

```{testoutput} extensions
win/registry_key_query
```

An unknown UID or class name raises `ValueError`. The same UID or name should
be looked up using the relevant OCSF version.

## Objects

Objects describe reusable structures within events, such as metadata,
users and network endpoints. They can also be generated independently.

```{testcode} objects
from ocsf_json_schema import OcsfJsonSchemaEmbedded, get_ocsf_schema

ocsf = OcsfJsonSchemaEmbedded(get_ocsf_schema("1.4.0"))
schema = ocsf.get_object_schema("metadata", profiles=["datetime"])
print(schema["$id"])
```

```{testoutput} objects
https://schema.ocsf.io/schema/1.4.0/objects/metadata?profiles=datetime
```

Use qualified names for objects from extensions. An unknown object name
raises `ValueError`.

## Embedded or non-embedded?

Both generators offer the same class, object, UID and URI lookup methods.
Choose the form that works with your application.

| Generator | References | When to use it |
| --- | --- | --- |
| `OcsfJsonSchemaEmbedded` | Local references into `$defs` | Standalone schemas and offline validation. |
| `OcsfJsonSchema` | Absolute OCSF object URIs | Sharing schemas across classes or resolving objects separately. |

```{testcode} references
from ocsf_json_schema import (
    OcsfJsonSchema,
    OcsfJsonSchemaEmbedded,
    get_ocsf_schema,
)

ocsf = OcsfJsonSchema(get_ocsf_schema("1.4.0"))
separate = ocsf.get_class_schema("authentication")
print(separate["properties"]["metadata"]["$ref"])

# Reuse the loaded generator to embed all referenced objects.
embedded = OcsfJsonSchemaEmbedded(ocsf)
standalone = embedded.get_class_schema("authentication")
print(standalone["properties"]["metadata"]["$ref"])
```

```{testoutput} references
https://schema.ocsf.io/schema/1.4.0/objects/metadata
#/$defs/metadata
```

Embedded schemas recursively collect the referenced objects, including
objects referenced by other objects. References to those definitions remain
references, so repeated or recursive objects do not need to be expanded into
the document at every occurrence. The top-level `$id` is still absolute;
this does not mean the validator needs to fetch it.

Non-embedded schemas can also be used offline, but the validator must resolve
the references using locally generated objects. See [Validation](validation.md).

## Look up a schema by URI

Use `get_schema_from_uri()` with a generated `$id` or absolute object
reference. The URI selects a class or object and, optionally, a comma-separated
list of profiles.

```{testcode} uri
from ocsf_json_schema import OcsfJsonSchemaEmbedded, get_ocsf_schema

ocsf = OcsfJsonSchemaEmbedded(get_ocsf_schema("1.4.0"))
uri = (
    "https://schema.ocsf.io/schema/1.4.0/classes/authentication"
    "?profiles=cloud,datetime"
)
schema = ocsf.get_schema_from_uri(uri)
assert schema == ocsf.get_class_schema(
    "authentication", profiles=["cloud", "datetime"]
)
```

This is a local lookup, not an HTTP request. The URI's version must match the
loaded schema export; the generator will not fetch or switch versions.

## Export a schema

The resulting dictionaries can be serialised with the standard library.

```python
import json
from ocsf_json_schema import OcsfJsonSchemaEmbedded, get_ocsf_schema

ocsf = OcsfJsonSchemaEmbedded(get_ocsf_schema("1.4.0"))
schema = ocsf.get_class_schema("authentication")

with open("authentication.schema.json", "w", encoding="utf-8") as file:
    json.dump(schema, file, indent=2)
```
