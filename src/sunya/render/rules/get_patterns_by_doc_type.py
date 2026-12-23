import typing as T


# The glob patterns of the spec files of a package, by document type (e.g.
# `scenarios` or `adr_cards`). The document type is also the name of the directory
# that the rendered files are written to. The old `scenario_paths` key is a shorthand
# for `paths: {scenarios: ...}`.
def get_patterns_by_doc_type(package_config: dict) -> T.Dict[str, T.List[str]]:
    result = {
        doc_type: list(patterns or [])
        for doc_type, patterns in (package_config.get("paths") or {}).items()
    }
    if scenario_paths := package_config.get("scenario_paths"):
        result.setdefault("scenarios", [])
        result["scenarios"].extend(scenario_paths)
    return result


def get_all_patterns(package_config: dict) -> T.List[str]:
    return [
        pattern
        for patterns in get_patterns_by_doc_type(package_config).values()
        for pattern in patterns
    ]
