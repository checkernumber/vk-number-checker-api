"""Historical examples must not advertise a current API."""
import json
from pathlib import Path
import yaml
from openapi_spec_validator import validate_spec

root = Path(__file__).resolve().parents[1]
manifest = json.loads((root / "product.json").read_text())
spec = yaml.safe_load((root / "openapi.yaml").read_text())
validate_spec(spec)
assert manifest["status"] == "historical"
assert manifest["endpoints"] == {} and spec["paths"] == {}
assert manifest["canonical_docs"] is None
assert manifest["products"]
for product in manifest["products"]:
    assert product["status"] == "historical" and not product.get("available")
for filename in ("README.md", "llms.txt"):
    assert "historical examples" in (root / filename).read_text().lower()
print("Historical documentation checks passed.")
