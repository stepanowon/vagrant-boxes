"""Install the split Ubuntu VMware backup using a local Vagrant catalog."""
import argparse
import hashlib
import json
from pathlib import Path
import subprocess
import tempfile

VERSION = "202606.01.0"
BASE = ("https://github.com/stepanowon/vagrant-boxes/releases/download/"
        f"bento-ubuntu-26.04-{VERSION}/")
SHA256 = {
    "amd64": "b791c8cff7760b0b2df9b5de7a9f28c0944bb78e526c83146323fc7f96caf399",
    "arm64": "a61e69859ff27444c022dd54f487ced19c02082e58e2abd65ddcb260e8bc32c9",
}


def install(arch):
    name = f"bento-ubuntu-26.04-vmware-{arch}.box"
    with tempfile.TemporaryDirectory() as folder:
        box = Path(folder).resolve() / name
        digest = hashlib.sha256()
        with box.open("wb") as output:
            for suffix in (".part1", ".part2"):
                print("Downloading", name + suffix, flush=True)
                with subprocess.Popen(
                    ["curl", "-fsSL", BASE + name + suffix], stdout=subprocess.PIPE
                ) as proc:
                    for chunk in iter(lambda: proc.stdout.read(1024 * 1024), b""):
                        digest.update(chunk)
                        output.write(chunk)
                    if proc.wait():
                        raise SystemExit("Download failed: " + suffix)
        if digest.hexdigest() != SHA256[arch]:
            raise SystemExit("Merged box SHA-256 mismatch")
        provider = dict(name="vmware_desktop", architecture=arch,
                        default_architecture=True, url=box.as_uri(),
                        checksum_type="sha256", checksum=SHA256[arch])
        catalog = box.with_suffix(".json")
        catalog.write_text(json.dumps({
            "name": "stepanowon/ubuntu-26.04-vmware",
            "versions": [{"version": VERSION, "providers": [provider]}]
        }), encoding="utf-8")
        subprocess.run(["vagrant", "box", "add", str(catalog), "--provider",
                        "vmware_desktop", "--architecture", arch], check=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("architecture", choices=SHA256)
    install(parser.parse_args().architecture)
