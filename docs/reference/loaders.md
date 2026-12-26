# Schema sources

The loaders return OCSF export dictionaries, not generated JSON Schema.
Pass the returned data to either generator. See
[OCSF schema sources](../schema-sources.md) for bundled versions, custom
exports and the security considerations of Pickle.

## Bundled data

```{eval-rst}
.. autofunction:: ocsf_json_schema.get_ocsf_schema
```

```{eval-rst}
.. autofunction:: ocsf_json_schema.get_packaged_versions
```

## Local files

```{eval-rst}
.. autofunction:: ocsf_json_schema.load_ocsf_schema_json
```

```{warning}
Only load Pickle files you have generated yourself from trusted data.
Unpickling an untrusted file can execute arbitrary code.
```

```{eval-rst}
.. autofunction:: ocsf_json_schema.load_ocsf_schema_pickle
```

## Creating optional Pickle files

```{eval-rst}
.. autofunction:: ocsf_json_schema.pickle_it
```

Converts the JSON files in the package's schema directory into matching
Pickle files in that directory, reporting success or errors to standard output.
