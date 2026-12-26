# Generated JSON Schema

The generated documents explicitly identify JSON Schema Draft 2020-12 and
have absolute `$id` values derived from OCSF's schema URIs. They aim to align
with the schemas produced by [schema.ocsf.io](https://schema.ocsf.io), not to
be byte-for-byte copies.

## Attribute mapping

| OCSF definition | Generated JSON Schema |
| --- | --- |
| `boolean_t`, `integer_t`, `long_t`, `float_t`, `string_t` | Boolean, integer, number or string as appropriate. |
| `json_t` | Any JSON value, including null. |
| Scalar type derived from a primitive | The corresponding primitive JSON type, with supported constraints. |
| `object_t` | `$ref` to the referenced OCSF object. |
| `is_array` | An array whose `items` describe the element type. |
| `requirement: required` | Attribute listed in `required`. |
| Recommended or optional attribute | May be omitted. |
| `@deprecated` | `deprecated: true` annotation. |

Properties outside the generated list are rejected by
`additionalProperties: false`. If an object has no defined properties,
additional properties are allowed, for example the generic OCSF `object`.

## Constraints

Supported type and attribute constraints are translated as follows:

| OCSF | JSON Schema |
| --- | --- |
| Enumeration with one value | `const` |
| Enumeration with multiple values | `enum` |
| Type `max_len` | `maxLength` |
| Type `range` | Inclusive `minimum` and `maximum` |
| Type `regex` | `pattern` |
| Class/object `at_least_one` | `anyOf` requiring at least one specified attribute or path |
| Class/object `just_one` | `oneOf` requiring exactly one specified attribute or path |

For example, the Authentication class in OCSF 1.4.0 requires either `service`
or `dst_endpoint` in addition to its required fields. The generated class
schema contains:

```json
{
  "anyOf": [
    {"required": ["service"]},
    {"required": ["dst_endpoint"]}
  ]
}
```

This is a fragment of the generated schema. Nested paths, such as
`device.os.version`, are translated into requirements on the parent objects
as well as the final attribute. Boolean enumerations are not supported.

An annotation such as `deprecated` does not itself make an event invalid.
Numeric enumeration keys are converted from strings in the OCSF export to
integers or numbers where appropriate.

## Regular expressions and older versions

The generator uses OCSF's regular expressions rather than mapping scalar
types to JSON Schema's built-in `format` values. The two may have different
semantics.

The library contains targeted corrections to some older exports: it removes
the invalid `path_t` pattern in 1.0.0-rc.2 and substitutes later patterns for
`ip_t` and `datetime_t` in the pre-release and 1.0.0 exports. This is not a
general-purpose repair mechanism for arbitrary schema data.

See [Limitations](limitations.md) for behaviour that is not covered by
structural validation.
