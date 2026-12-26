# Limitations

- The library generates schemas from OCSF exports. It does not download
  exports, normalise events, validate event instances or provide a command-line
  interface for generating schemas.
- Generated schemas implement structural constraints represented in the
  supported OCSF export formats, not every semantic rule in OCSF. For example,
  independently allowed `activity_id` and `type_uid` values are not checked
  for a consistent relationship. A validator passing an event is not proof
  of full OCSF conformance.
- Only `at_least_one` and `just_one` class/object constraints are interpreted.
  Boolean enumerations are not implemented. New or custom exports using
  unsupported features may fail generation or contain constraints that are
  not reflected in the generated output.
- Profile selection is explicit. Unknown profile names are not rejected;
  supply the correct names as defined in the selected OCSF version.
- Most attributes are non-nullable unless their types permit null. Recommended
  attributes and deprecated annotations do not impose additional validation
  requirements.
- Regular expression behaviour can vary between validators; OCSF patterns
  are carried into the generated schema with targeted corrections for
  specific older exports.
- Absolute reference URIs are identifiers, not a guarantee that a remote
  server provides matching schemas. URI lookup checks the path structure
  and version, but is not strict validation of scheme, authority or all path
  and query components. Use it with generated references and trusted inputs.
- Only trusted local exports should be used. Generation does not verify the
  authenticity or full correctness of a supplied OCSF export, and Pickle
  files must never be loaded from untrusted sources.
- The package does not maintain a cache of generated schemas for you.
  Reuse generators and cache the results in your application where helpful.

The repository's tests check the generated schemas for all bundled versions
against the Draft 2020-12 meta-schema and exercise selected validation
behaviours. These tests do not establish the validity of every possible
custom export or event.
