import pytest
import json
import uuid
from ocsf_json_schema import OcsfJsonSchema, get_ocsf_schema, get_packaged_versions
from ocsf_json_schema.embedded import OcsfJsonSchemaEmbedded
from jsonschema import Draft202012Validator, exceptions


# The difference between these two tests is one uses `OcsfJsonSchema`, and the other `OcsfJsonSchemaEmbedded`.

@pytest.mark.parametrize("version", [
    "1.0.0-rc.2",
    "1.0.0-rc.3",
    "1.0.0",
    "1.1.0",
    "1.2.0",
    "1.3.0",
    "1.4.0",
    "1.5.0",
    "1.6.0",
    "1.7.0",
    "1.8.0",
    "1.9.0",
    "1.10.0",
])
def test_object_name_from_uri(version):
    data = get_ocsf_schema(version)

    ocsf_schema = OcsfJsonSchema(data)

    # Check all classed 'compile' into valid JSON Schema.
    for name, cls in data['classes'].items():
        try:
            json_schema = None
            json_schema = ocsf_schema.get_class_schema(name, cls.get('profiles', []))

            # This will raise an error if the schema is not valid.
            Draft202012Validator.check_schema(json_schema)
        except exceptions.SchemaError as e:
            if json_schema:
                filename = f"error-{uuid.uuid4()}.json"
                with open(filename, 'w', encoding='utf-8') as f:
                    json.dump(json_schema, f, indent=4, ensure_ascii=False)
                print(f"Error output to: {filename}")
            raise e

    # Check all Objects 'compile' into valid JSON Schema.
    for name, obj in data['objects'].items():
        try:
            json_schema = None
            json_schema = ocsf_schema.get_object_schema(name, obj.get('profiles', []))

            # This will raise an error if the schema is not valid.
            Draft202012Validator.check_schema(json_schema)
        except exceptions.SchemaError as e:
            if json_schema:
                filename = f"error-{uuid.uuid4()}.json"
                with open(filename, 'w', encoding='utf-8') as f:
                    json.dump(json_schema, f, indent=4, ensure_ascii=False)
                print(f"Error output to: {filename}")
            raise e


@pytest.mark.parametrize("version", [
    "1.0.0-rc.2",
    "1.0.0-rc.3",
    "1.0.0",
    "1.1.0",
    "1.2.0",
    "1.3.0",
    "1.4.0",
    "1.5.0",
    "1.6.0",
    "1.7.0",
    "1.8.0",
    "1.9.0",
    "1.10.0",
])
def test_object_name_from_uri_embedded(version):
    data = get_ocsf_schema(version)
    ocsf_schema = OcsfJsonSchemaEmbedded(data)

    # Check all classed 'compile' into valid JSON Schema.
    for name, cls in data['classes'].items():
        try:
            json_schema = None
            json_schema = ocsf_schema.get_class_schema(name, cls.get('profiles', []))

            # This will raise an error if the schema is not valid.
            Draft202012Validator.check_schema(json_schema)
        except exceptions.SchemaError as e:
            if json_schema:
                filename = f"error-{uuid.uuid4()}.json"
                with open(filename, 'w', encoding='utf-8') as f:
                    json.dump(json_schema, f, indent=4, ensure_ascii=False)
                print(f"Error output to: {filename}")
            raise e

    # Check all Objects 'compile' into valid JSON Schema.
    for name, obj in data['objects'].items():
        try:
            json_schema = None
            json_schema = ocsf_schema.get_object_schema(name, obj.get('profiles', []))

            # This will raise an error if the schema is not valid.
            Draft202012Validator.check_schema(json_schema)
        except exceptions.SchemaError as e:
            if json_schema:
                filename = f"error-{uuid.uuid4()}.json"
                with open(filename, 'w', encoding='utf-8') as f:
                    json.dump(json_schema, f, indent=4, ensure_ascii=False)
                print(f"Error output to: {filename}")
            raise e


@pytest.mark.parametrize("version", sorted(get_packaged_versions()))
@pytest.mark.parametrize("class_name, valid_device, invalid_device", [
    ("patch_state", {"hostname": "host-1", "os": {"version": "14.1"}}, {"hostname": "host-1", "os": {}}),
    ("evidence_info", {"hostname": "host-1"}, {"uid": "abc"}),
])
def test_nested_constraints(version, class_name, valid_device, invalid_device):
    """Constraints on nested attributes (e.g. device.os.version) must be satisfiable, and enforced."""
    data = get_ocsf_schema(version)

    # Not every version has these classes, or defines nested constraints on them.
    constraints = data["classes"].get(class_name, {}).get("constraints") or {}
    if not any("." in path for path in constraints.get("at_least_one", [])):
        pytest.skip(f"{class_name} has no nested constraints in {version}")

    json_schema = OcsfJsonSchemaEmbedded(data).get_class_schema(class_name)
    validator = Draft202012Validator(json_schema)

    # Events are partial, so we only look at errors about the constraint, or about attributes not being allowed.
    def failures(event):
        return [e.validator for e in validator.iter_errors(event) if e.validator in {"anyOf", "additionalProperties"}]

    assert failures({"device": valid_device}) == []
    assert failures({"device": invalid_device}) == ["anyOf"]
    assert failures({}) == ["anyOf"]


@pytest.mark.parametrize("version", sorted(get_packaged_versions()))
def test_lookup_every_class_by_uid(version):
    """The name returned for a uid must be usable to fetch the class, including for extensions."""
    data = get_ocsf_schema(version)
    ocsf_schema = OcsfJsonSchema(data)

    for name, cls in data["classes"].items():
        assert ocsf_schema.lookup_class_name_from_uid(cls["uid"]) == name


@pytest.mark.parametrize("version", sorted(get_packaged_versions()))
def test_generated_uris_resolve(version):
    """Every $id and $ref we generate must be accepted by get_schema_from_uri, including for extensions."""
    data = get_ocsf_schema(version)
    ocsf_schema = OcsfJsonSchema(data)

    json_schemas = [ocsf_schema.get_class_schema(name, cls.get("profiles") or []) for name, cls in data["classes"].items()]
    json_schemas += [ocsf_schema.get_object_schema(name, obj.get("profiles") or []) for name, obj in data["objects"].items()]

    refs = set()
    for json_schema in json_schemas:
        assert ocsf_schema.get_schema_from_uri(json_schema["$id"]) == json_schema
        for attribute in json_schema["properties"].values():
            refs.add(attribute.get("$ref") or attribute.get("items", {}).get("$ref"))

    for ref in refs - {None}:
        assert ocsf_schema.get_schema_from_uri(ref)["$id"] == ref


@pytest.mark.parametrize("version", sorted(get_packaged_versions()))
def test_datetime_t(version):
    """Valid RFC 3339 datetimes must be accepted, in every version."""
    ocsf_schema = OcsfJsonSchema(get_ocsf_schema(version))
    validator = Draft202012Validator(ocsf_schema._generate_attribute({"type": "datetime_t"}, "%s"))

    for value in ["2024-01-01T12:34:56Z", "2024-01-01T12:34:56.789Z", "2024-01-01T12:34:56+01:00", "2024-01-01T12:34:56"]:
        assert validator.is_valid(value), value

    for value in ["2024-01-01", "12:34:56", "not a datetime"]:
        assert not validator.is_valid(value), value
