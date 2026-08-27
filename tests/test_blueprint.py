from pathlib import Path
import yaml

class Loader(yaml.SafeLoader):
    pass

Loader.add_constructor("!input", lambda loader, node: loader.construct_scalar(node))

def test_blueprint_shape():
    path = next(Path("blueprints/automation").rglob("*.yaml"))
    data = yaml.load(path.read_text(), Loader=Loader)
    assert data["blueprint"]["domain"] == "automation"
    assert data.get("triggers")
    assert data.get("actions")

def test_no_private_material():
    text = "\n".join(p.read_text() for root in (Path("README.md"), Path("blueprints"), Path("docs")) for p in ([root] if root.is_file() else root.rglob("*")) if p.is_file())
    for forbidden in ("10.0.0.", "eyJhbGciOi", "kakattack", "@gmail.com"):
        assert forbidden not in text
