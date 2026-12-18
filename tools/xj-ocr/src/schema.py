import json

s = {"type": "string", "minLength": 1, "maxLength": 1024}
p = dict.fromkeys(
    "source_id title edition holding_institution catalog_url source_locator".split(), s
)
p.update(
    schema_version={"const": 1},
    job_id={"type": "string", "pattern": "^[A-Za-z0-9][A-Za-z0-9_-]{0,79}$"},
    source_type={"enum": ["local_file", "direct_url", "github_release", "iiif"]},
    expected_sha256={
        "anyOf": [{"enum": [None, ""]}, {"type": "string", "pattern": "^[a-f0-9]{64}$"}]
    },
    page_scope={
        "anyOf": [
            {"const": "all"},
            {
                "type": "array",
                "items": {"type": "integer", "minimum": 1},
                "minItems": 2,
                "maxItems": 2,
            },
        ]
    },
    priority={"type": "integer"},
    rights_status={"enum": ["restricted", "public_domain", "authorized"]},
    task_profile={
        "enum": ["vertical-v1", "verified-layer", "paddle-v1", "paddle-spread-v1"]
    },
)
d = {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "type": "object",
    "required": list(p),
    "properties": p,
    "additionalProperties": False,
}
p["original_start"] = {"type": "integer", "minimum": 1}
print(json.dumps(d, indent=2))
