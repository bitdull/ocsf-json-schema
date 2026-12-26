import json
import pickle
from pathlib import Path


def load_ocsf_schema_json(path: str) -> dict:
    """Load a full OCSF schema export from a local JSON file.

    Returns the decoded dictionary; does not generate or validate a JSON Schema.
    File and JSON decoding errors propagate to the caller.
    """
    with open(path, "r", encoding="utf-8") as file:
        return json.load(file)


def load_ocsf_schema_pickle(path: str) -> dict:
    """Load a trusted, local Pickle file containing an OCSF schema export.

    Never unpickle untrusted data; loading a Pickle file can execute code.
    """
    with open(path, 'rb') as file:
        return pickle.load(file)


def get_ocsf_schema(version: str) -> dict:
    """Load a version of the OCSF schema from the package's local schema directory.

    Prefers a matching Pickle file if available, otherwise loads JSON.
    Supply only trusted version identifiers. No download is performed;
    a missing version normally raises FileNotFoundError.
    """
    script_dir = Path(__file__).parent  # Get directory of this script
    path_prefix = f"{script_dir}/ocsf/{version}"  # Build path to schema files

    if Path(f"{path_prefix}.pkl").exists():  # Check if Pickle file exists
        return load_ocsf_schema_pickle(f"{path_prefix}.pkl")

    return load_ocsf_schema_json(f"{path_prefix}.json")  # Fallback to JSON


def get_packaged_versions() -> set:
    """Return the set of version names available in the local schema directory.

    Includes the filename stems of both JSON and Pickle files.
    """
    script_dir = Path(__file__).parent
    path_prefix = f"{script_dir}/ocsf/"
    return set(
        [file.stem for file in Path(path_prefix).glob("*.json")] +
        [file.stem for file in Path(path_prefix).glob("*.pkl")]
    )
