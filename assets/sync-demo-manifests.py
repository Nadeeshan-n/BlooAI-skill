"""Synchronize demo manifest image IDs with the editorial card catalog."""

import argparse
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
STANDALONE = {
    "demo-video": {"VIDEO-01", "VIDEO-02", "VIDEO-03"},
    "demo-hardware": {"HARDWARE-01", "HARDWARE-02", "HARDWARE-03"},
}


def unique_index(ids, scope):
    index = {}
    for identifier in ids:
        key = identifier.casefold()
        if key in index:
            raise ValueError(f"{scope}: duplicate IDs {index[key]!r} and {identifier!r}")
        index[key] = identifier
    return index


def card_catalog(root):
    packages = [
        package
        for file in sorted((root / "templates/art-director").glob("demo-*.json"))
        for package in json.loads(file.read_text(encoding="utf-8"))["packages"]
    ]
    unique_index([package["id"] for package in packages], "post packages")
    return {
        package["id"]: unique_index(
            [card["id"] for card in package["cards"]], package["id"]
        )
        for package in packages
    }


def validate(manifest, catalog, directory, repair=False):
    """Check exact joins and repair only unambiguous card casing when requested."""
    assets = manifest["assets"]
    unique_index([asset["assetId"] for asset in assets], directory.name)
    scope_index = unique_index([*catalog, *STANDALONE], "content scopes")
    joined = standalone = changed = 0

    for asset in assets:
        context = f"{directory.name}/{asset['assetId']}"
        content = asset["contentId"]
        known_content = scope_index.get(content.casefold())
        if known_content is None:
            raise ValueError(f"{context}: orphaned content ID {content!r}")
        if content != known_content:
            raise ValueError(f"{context}: content case mismatch {content!r}, expected {known_content!r}")

        references = asset["imageIds"]
        unique_index(references, context)
        for number, image in enumerate(references):
            if content in catalog:
                canonical = catalog[content].get(image.casefold())
                if canonical is None:
                    raise ValueError(f"{context}: orphaned card {image!r} in {content!r}")
                if image != canonical:
                    if not repair:
                        raise ValueError(f"{context}: card case mismatch {image!r}, expected {canonical!r}")
                    references[number] = canonical
                    changed += 1
                joined += 1
            else:
                if image not in STANDALONE[content]:
                    raise ValueError(f"{context}: unknown standalone image ID {image!r}")
                standalone += 1

        paths = [item["path"] for item in asset["exports"]]
        if asset.get("editableSource"):
            paths.append(asset["editableSource"])
        for path in paths:
            if not (directory / path).is_file():
                raise ValueError(f"{context}: missing asset file {path!r}")

    return joined, standalone, changed


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write", action="store_true", help="Regenerate manifest reference casing from the card catalog")
    args = parser.parse_args()
    catalog = card_catalog(ROOT)
    results = []
    for dimension in (2, 3):
        path = ROOT / "assets" / f"{dimension}d-demonstrations" / "manifest.json"
        manifest = json.loads(path.read_text(encoding="utf-8"))
        counts = validate(manifest, catalog, path.parent, repair=args.write)
        results.append((path, manifest, counts))

    for path, manifest, (joined, standalone, changed) in results:
        if changed:
            path.write_text(json.dumps(manifest, indent=2, ensure_ascii=False) + "\n", encoding="utf-8", newline="\n")
        print(f"{path.parent.name}: {joined} exact card joins, {standalone} standalone references, {changed} regenerated")


if __name__ == "__main__":
    try:
        main()
    except ValueError as error:
        raise SystemExit(str(error)) from error
