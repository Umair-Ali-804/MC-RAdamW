
import argparse
import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path

from torchvision import datasets


PROJECT_ROOT = Path(__file__).resolve().parents[1]

RAW_DIR = PROJECT_ROOT / "data" / "raw"
MANIFEST_DIR = PROJECT_ROOT / "data" / "manifests"

MANIFEST_FILE = MANIFEST_DIR / "dataset_manifest.json"
HASH_FILE = MANIFEST_DIR / "dataset_hashes.json"


DATASETS = {
    "MNIST": {
        "class": datasets.MNIST,
        "classes": 10,
        "train_samples": 60000,
        "test_samples": 10000,
        "channels": 1,
        "image_size": [28, 28],
        "expected_paths": ["MNIST"],
    },
    "FashionMNIST": {
        "class": datasets.FashionMNIST,
        "classes": 10,
        "train_samples": 60000,
        "test_samples": 10000,
        "channels": 1,
        "image_size": [28, 28],
        "expected_paths": ["FashionMNIST"],
    },
    "CIFAR10": {
        "class": datasets.CIFAR10,
        "classes": 10,
        "train_samples": 50000,
        "test_samples": 10000,
        "channels": 3,
        "image_size": [32, 32],
        "expected_paths": ["cifar-10-batches-py", "cifar-10-python.tar.gz"],
    },
    "CIFAR100": {
        "class": datasets.CIFAR100,
        "classes": 100,
        "train_samples": 50000,
        "test_samples": 10000,
        "channels": 3,
        "image_size": [32, 32],
        "expected_paths": ["cifar-100-python", "cifar-100-python.tar.gz"],
    },
    "SVHN": {
        "class": datasets.SVHN,
        "classes": 10,
        "train_samples": 73257,
        "test_samples": 26032,
        "channels": 3,
        "image_size": [32, 32],
        "expected_paths": ["train_32x32.mat", "test_32x32.mat"],
    },
}


def create_directories():
    RAW_DIR.mkdir(parents=True, exist_ok=True)
    MANIFEST_DIR.mkdir(parents=True, exist_ok=True)
    print("[INFO] Dataset directories ready.")


def download_dataset(name):
    config = DATASETS[name]
    dataset_class = config["class"]

    print("\n" + "=" * 60)
    print(f"Downloading / Verifying: {name}")
    print("=" * 60)

    if name == "SVHN":
        train_data = dataset_class(
            root=str(RAW_DIR),
            split="train",
            download=True,
        )
        test_data = dataset_class(
            root=str(RAW_DIR),
            split="test",
            download=True,
        )
    else:
        train_data = dataset_class(
            root=str(RAW_DIR),
            train=True,
            download=True,
        )
        test_data = dataset_class(
            root=str(RAW_DIR),
            train=False,
            download=True,
        )

    print(f"[SUCCESS] {name} ready.")
    print(f"Training samples: {len(train_data)}")
    print(f"Testing samples:  {len(test_data)}")

    return {
        "name": name,
        "root_path": str(RAW_DIR.relative_to(PROJECT_ROOT)),
        "expected_paths": config["expected_paths"],
        "train_samples": len(train_data),
        "test_samples": len(test_data),
        "classes": config["classes"],
        "channels": config["channels"],
        "image_size": config["image_size"],
        "format": "Original torchvision dataset format",
        "status": "ready",
    }


def calculate_sha256(file_path):
    sha256 = hashlib.sha256()

    with open(file_path, "rb") as file:
        for chunk in iter(lambda: file.read(1024 * 1024), b""):
            sha256.update(chunk)

    return sha256.hexdigest()


def generate_hashes(dataset_names):
    hashes = {}

    for name in dataset_names:
        print(f"\n[HASHING] {name}")
        hashes[name] = {}
        files = []

        for rel_target in DATASETS[name]["expected_paths"]:
            target_path = RAW_DIR / rel_target

            if target_path.is_file():
                files.append(target_path)

            elif target_path.is_dir():
                files.extend(
                    p for p in target_path.rglob("*") if p.is_file()
                )

        files = sorted(set(files))

        if not files:
            raise FileNotFoundError(
                f"No dataset files found for {name} in {RAW_DIR}"
            )

        for file_path in files:
            relative_path = str(
                file_path.relative_to(RAW_DIR)
            ).replace("\\", "/")

            hashes[name][relative_path] = calculate_sha256(file_path)

        print(f"[SUCCESS] Hashed {len(files)} files.")

    return hashes


def save_json(data, path):
    with open(path, "w", encoding="utf-8") as file:
        json.dump(data, file, indent=4, ensure_ascii=False)


def main():
    parser = argparse.ArgumentParser(
        description="MC-RAdamW Dataset Download Manager"
    )

    parser.add_argument(
        "--datasets",
        nargs="+",
        default=["all"],
        help="Dataset names or 'all'",
    )

    parser.add_argument(
        "--skip-hashes",
        action="store_true",
        help="Skip SHA-256 hash generation",
    )

    args = parser.parse_args()
    selected = args.datasets

    if len(selected) == 1 and selected[0].lower() == "all":
        selected = list(DATASETS.keys())

    dataset_lookup = {
        name.lower(): name for name in DATASETS
    }

    selected = [
        dataset_lookup.get(name.lower(), name)
        for name in selected
    ]

    invalid = [
        name for name in selected
        if name not in DATASETS
    ]

    if invalid:
        raise ValueError(
            f"Unknown datasets: {invalid}. "
            f"Available: {list(DATASETS.keys())}"
        )

    create_directories()

    manifest = {
        "project": "MC-RAdamW",
        "created_at": datetime.now(timezone.utc).isoformat(),
        "datasets": {},
    }

    for name in selected:
        information = download_dataset(name)
        manifest["datasets"][name] = information

    save_json(manifest, MANIFEST_FILE)
    print("\n[INFO] Dataset manifest saved.")

    if not args.skip_hashes:
        hashes = generate_hashes(selected)
        save_json(hashes, HASH_FILE)
        print("[INFO] Dataset hashes saved.")

    print("\n" + "=" * 60)
    print("MC-RAdamW DATASET DOWNLOAD COMPLETED")
    print("=" * 60)

    for name, information in manifest["datasets"].items():
        print(
            f"{name}: "
            f"{information['train_samples']} train | "
            f"{information['test_samples']} test"
        )

    print(f"\nRaw data: {RAW_DIR}")
    print(f"Manifest: {MANIFEST_FILE}")
    print(f"Hashes:   {HASH_FILE}")


if __name__ == "__main__":
    main()
