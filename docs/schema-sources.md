# OCSF schema sources

## Bundled versions

The library includes local copies of the following OCSF exports:

- 1.0.0-rc.2, 1.0.0-rc.3
- 1.0.0, 1.1.0, 1.2.0, 1.3.0, 1.4.0, 1.5.0, 1.6.0, 1.7.0
- 1.8.0, 1.9.0, 1.10.0

The OCSF version is distinct from the version of this Python package.
Select the OCSF version used by your producer; the library does not choose a
version automatically.

```{testcode} versions
from ocsf_json_schema import get_ocsf_schema, get_packaged_versions

versions = get_packaged_versions()
assert "1.4.0" in versions

data = get_ocsf_schema("1.4.0")
print(data["version"])
```

```{testoutput} versions
1.4.0
```

`get_packaged_versions()` returns the set of versions available in the
installed package's schema directory. An unknown version normally results
in `FileNotFoundError` when loading the data.

```{warning}
Use trusted version identifiers with `get_ocsf_schema()`. For example,
confirm an event's version is in `get_packaged_versions()` before using it to
load a schema. The version argument is used to construct a local file path
and is not itself validated by the library.
```

Both the original v1 export and the newer v2 export format are supported;
v2 is detected by the presence of the top-level `dictionary` key. The
bundled OCSF 1.8.0 and later exports use v2.

## Bring your own schema

To use an export that is not bundled, obtain the full OCSF schema from a
trusted source, such as your own OCSF schema server. The generator requires
the OCSF export, not an already generated JSON Schema for an individual
class.

For example, download the v2 export of OCSF 1.10.0 (this version is also
available locally in the package):

```shell
curl --fail --location \
  -o 1.10.0.json https://schema.ocsf.io/1.10.0/export/v2/schema
```

Copy the file into your environment and load it locally:

```python
from ocsf_json_schema import OcsfJsonSchemaEmbedded, load_ocsf_schema_json

data = load_ocsf_schema_json("1.10.0.json")
ocsf = OcsfJsonSchemaEmbedded(data)

schema = ocsf.get_class_schema("authentication")
```

For earlier OCSF versions, the original full export endpoint is
`/<version>/export/schema`. The library does not perform the download
itself. Developers can similarly supply a compatible export as a Python
dictionary, for example from `json.load()`.

Newer or customised schema exports may use features not yet supported by
the generator. See [Limitations](limitations.md).

## Optional Pickle files

The bundled data is distributed as JSON. If a matching `.pkl` file exists
in the package schema directory, `get_ocsf_schema()` prefers it to the JSON
file. A Pickle file may improve loading time but is not required for
generation.

To load your own trusted Pickle file from a specified location, use
`load_ocsf_schema_pickle(path)`. To generate optional Pickle copies of all
JSON files in the package's schema directory, the library exports
`pickle_it()`. See the
[bundled schema data README](https://github.com/bitdull/ocsf-json-schema/tree/main/src/ocsf_json_schema/ocsf)
for the repository-based regeneration instructions.

```{warning}
Unpickling can execute arbitrary code. Never load a Pickle file obtained
from an untrusted source. Keep the schema directory trusted and only use
Pickle files you have generated yourself from trusted data. The bundled
JSON files are sufficient for normal use.
```
