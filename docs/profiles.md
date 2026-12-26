# Profiles

OCSF profiles introduce attributes relevant to particular contexts, such
as cloud infrastructure or additional datetime representations. Select
profiles when generating a schema to match the producer's event structure.

By default, schemas contain attributes that are not restricted to a
profile. To include profile-specific attributes, pass a list of profile
names to `get_class_schema()` or `get_object_schema()`.

```{testcode} profiles
from ocsf_json_schema import OcsfJsonSchemaEmbedded, get_ocsf_schema

ocsf = OcsfJsonSchemaEmbedded(get_ocsf_schema("1.4.0"))

base = ocsf.get_class_schema("authentication")
with_profiles = ocsf.get_class_schema(
    "authentication", profiles=["cloud", "datetime"]
)

print("cloud" in base["properties"])
print("cloud" in with_profiles["properties"])
print("cloud" in with_profiles["required"])
print("time_dt" in with_profiles["properties"])
```

```{testoutput} profiles
False
True
True
True
```

In OCSF 1.4.0, Authentication's `cloud` attribute is required when the
cloud profile is selected. Selecting a profile can therefore make a
previously valid event invalid, or permit fields that the base schema
would reject.

The same selected profiles apply to referenced objects, whether they are
embedded or fetched separately. In the v1 OCSF export, an attribute's
`profile` indicates its restriction; in the v2 export, an attribute with
multiple profiles is included if any of them is selected.

## Profile names and schema identifiers

Use the exact lower-case names defined in the OCSF export, including an
extension prefix where relevant. For a consistent identifier, the generator
deduplicates and sorts the supplied profile names in the URI query string.

For example:

```{testcode} identifiers
from ocsf_json_schema import OcsfJsonSchema, get_ocsf_schema

ocsf = OcsfJsonSchema(get_ocsf_schema("1.4.0"))
schema = ocsf.get_class_schema(
    "authentication", profiles=["datetime", "cloud", "datetime"]
)
print(schema["$id"])
```

```{testoutput} identifiers
https://schema.ocsf.io/schema/1.4.0/classes/authentication?profiles=cloud,datetime
```

The generator does not check that supplied profile names exist or are
appropriate for the class. Use known profile names for your chosen version
rather than blindly passing through event metadata. The profile list is part
of the schema selection, not something that the validator infers from an event.

When validating events with different profiles, maintain a separate schema
or validator for each distinct version, class and profile combination.
