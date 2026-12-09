"""Download the two external datasets and freeze them under data/ with SHA-256 hashes.

Run once, separately from the analysis:  uv run python fetch_data.py
The analysis (run_all.py) never touches the network.

- Boix-Miller-Rosato democracy data v4.0 (Harvard Dataverse, doi:10.7910/DVN/FENWWR), CC0 1.0:
  committed as data/bmr_democracy_v4.0.tab.
- Andersson and Brambor, Financing the State v1.0 (SND 1148, doi:10.5878/k4sc-by49): openly
  accessible, no licence stated, so the raw file is kept in data/raw/ (gitignored) and only
  aggregates derived from it are committed. The hash below pins the exact file.
"""
import hashlib
import io
import json
import sys
import urllib.request
import zipfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
DATA = HERE / "data"
RAW = DATA / "raw"
UA = {"User-Agent": "research-data-fetch/1.0"}

SOURCES = {
    "bmr": {
        "url": "https://dataverse.harvard.edu/api/access/datafile/5707006",
        "dest": DATA / "bmr_democracy_v4.0.tab",
        "sha256": "d9aee971c354e0299c02689c5941c2b9128b78fafc50ea1ffb8961aec16f2ca3",
    },
    "ab_zip": {
        "url": "https://api.researchdata.se/dataset/snd1148-1/1.0/file/data/SND1148-001-V1.0.zip",
        "dest": RAW / "SND1148-001-V1.0.zip",
        "sha256": "fe99513136895b3a950659bdb40119885e6135ce5a423a5821372af6aa880781",
    },
}


def sha256(b: bytes) -> str:
    return hashlib.sha256(b).hexdigest()


def get(url: str) -> bytes:
    with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=120) as r:
        return r.read()


def main(update_hashes: bool = False) -> None:
    RAW.mkdir(parents=True, exist_ok=True)
    manifest = {}
    for key, s in SOURCES.items():
        b = get(s["url"])
        h = sha256(b)
        if h != s["sha256"] and not update_hashes:
            sys.exit(f"{key}: hash {h} differs from pinned {s['sha256']}")
        s["dest"].write_bytes(b)
        manifest[key] = {"url": s["url"], "file": str(s["dest"].relative_to(HERE)), "sha256": h, "bytes": len(b)}
    with zipfile.ZipFile(io.BytesIO((RAW / "SND1148-001-V1.0.zip").read_bytes())) as z:
        csv = z.read("SND1148-001-V1.0/SND1148-001-V1.0.csv")
    (RAW / "SND1148-001-V1.0.csv").write_bytes(csv)
    manifest["ab_csv"] = {"from": "ab_zip", "file": "data/raw/SND1148-001-V1.0.csv", "sha256": sha256(csv), "bytes": len(csv)}
    (DATA / "data-manifest.json").write_text(json.dumps(manifest, indent=2) + "\n")
    print(json.dumps(manifest, indent=2))


if __name__ == "__main__":
    main(update_hashes="--update-hashes" in sys.argv)
