# Schema generators

Both generators accept a local OCSF export (a Python dictionary) and return
JSON Schema dictionaries for classes and objects. Use the embedded generator
for self-contained output; use the non-embedded generator to resolve
referenced objects separately.

See [Generating schemas](../generating-schemas.md) and
[Profiles](../profiles.md) for usage and examples.

## Non-embedded schemas

```{eval-rst}
.. autoclass:: ocsf_json_schema.OcsfJsonSchema
   :members: lookup_class_name_from_uid, get_class_schema, get_object_schema, get_schema_from_uri
   :undoc-members:
```

## Embedded schemas

```{eval-rst}
.. autoclass:: ocsf_json_schema.OcsfJsonSchemaEmbedded
   :members: lookup_class_name_from_uid, get_class_schema, get_object_schema, get_schema_from_uri
   :undoc-members:
```

The embedded generator also accepts an existing `OcsfJsonSchema` instance.
