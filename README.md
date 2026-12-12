# MC-RAdamW

## Project Setup Guide

This repository contains the **MC-RAdamW** project.

Follow the instructions below to clone the repository, create a Python virtual environment, install the required dependencies, and prepare the project for execution.

### 1. Clone the Repository

Open PowerShell or Git Bash and run:

```bash
git clone https://github.com/Umair-Ali-804/MC-RAdamW.git
```

Navigate to the project directory:

```bash
cd MC-RAdamW
```

### 2. Create a Virtual Environment

Create a Python virtual environment named `mc-radamw`:

```bash
python -m venv mc-radamw
```

This creates an isolated Python environment for the project so its dependencies do not interfere with other Python projects.

### 3. Activate the Virtual Environment

**For Windows PowerShell:**

```powershell
.\mc-radamw\Scripts\Activate.ps1
```

**For Windows Git Bash:**

```bash
source mc-radamw/Scripts/activate
```

After activation, you should see `(mc-radamw)` at the beginning of your terminal prompt.

If PowerShell blocks activation, run:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
```

Then activate the environment again.

### 4. Upgrade pip

Upgrade pip to the latest version:

```bash
python -m pip install --upgrade pip
```

### 5. Install Dependencies

Install all required Python packages from `requirements.txt`:

```bash
pip install -r requirements.txt
```

This command automatically installs the dependencies specified in the requirements file.

### 6. Verify Installation

Check the installed packages:

```bash
pip list
```

Check your Python version:

```bash
python --version
```



## Project Structure

```
MC-RAdamW/
│
├── README.md
├── LICENSE
├── CITATION.cff
├── pyproject.toml
├── requirements.txt
├── .gitignore
│
├── configs/
│   ├── optimizer/
│   │   ├── mcradamw_default.yaml
│   │   └── adamw_baseline.yaml
│   │
│   ├── datasets/
│   │   ├── mnist.yaml
│   │   ├── fashion_mnist.yaml
│   │   ├── cifar10.yaml
│   │   ├── cifar100.yaml
│   │   ├── svhn.yaml
│   │   └── tiny_imagenet.yaml
│   │
│   ├── models/
│   │   ├── mlp.yaml
│   │   ├── cnn.yaml
│   │   ├── tiny_vit.yaml
│   │   └── lora_transformer.yaml
│   │
│   └── experiments/
│       ├── stage1_mlp.yaml
│       ├── stage2_cnn.yaml
│       ├── stage3_tiny_vit.yaml
│       ├── stage4_lora.yaml
│       ├── stage5_independent_validation.yaml
│       └── stage6_unlearning_benchmarks.yaml
│
├── data/
│   ├── raw/
│   ├── processed/
│   ├── splits/
│   └── manifests/
│       ├── dataset_manifest.json
│       └── dataset_hashes.json
│
├── src/
│   ├── mcradamw/
│   │   ├── __init__.py
│   │   ├── optimizer.py
│   │   ├── state.py
│   │   ├── arithmetic.py
│   │   ├── parity.py
│   │   ├── transitions.py
│   │   ├── state_hash.py
│   │   └── metadata.py
│   │
│   ├── models/
│   │   ├── mlp/
│   │   │   ├── mlp.py
│   │   │   └── factory.py
│   │   ├── cnn/
│   │   │   ├── cnn.py
│   │   │   └── factory.py
│   │   ├── vit/
│   │   │   ├── tiny_vit.py
│   │   │   ├── attention.py
│   │   │   └── transformer_block.py
│   │   └── lora/
│   │       ├── lora_model.py
│   │       ├── adapter.py
│   │       ├── target_modules.py
│   │       └── model_loader.py
│   │
│   ├── oracles/
│   │   ├── gradient_oracle.py
│   │   ├── deterministic_oracle.py
│   │   ├── rng_manager.py
│   │   └── determinism_checks.py
│   │
│   ├── unlearning/
│   │   ├── deletion_manager.py
│   │   ├── exposure_tracker.py
│   │   ├── schedule_manager.py
│   │   ├── rewind.py
│   │   ├── purge.py
│   │   ├── replay.py
│   │   └── verification.py
│   │
│   ├── baselines/
│   │   ├── independent_reference.py
│   │   ├── fixed_point_reference.py
│   │   ├── adamw.py
│   │   ├── retrain_from_scratch.py
│   │   ├── sparse_checkpointing.py
│   │   └── sisa.py
│   │
│   ├── training/
│   │   ├── trainer.py
│   │   ├── evaluator.py
│   │   └── checkpoint_manager.py
│   │
│   ├── metrics/
│   │   ├── reversibility.py
│   │   ├── parity_metrics.py
│   │   ├── unlearning_metrics.py
│   │   ├── storage_metrics.py
│   │   └── runtime_metrics.py
│   │
│   └── utils/
│       ├── seed.py
│       ├── config.py
│       ├── logging.py
│       └── device.py
│
├── tests/
│   ├── unit/
│   ├── integration/
│   ├── architecture/
│   ├── stress/
│   └── regression/
│
├── experiments/
│   ├── stage1_mlp/
│   ├── stage2_cnn/
│   ├── stage3_tiny_vit/
│   ├── stage4_lora/
│   ├── stage5_validation/
│   └── stage6_unlearning/
│
├── results/
│   ├── mlp/
│   ├── cnn/
│   ├── tiny_vit/
│   ├── lora/
│   ├── unlearning/
│   └── summary/
│
├── notebooks/
│   ├── 01_mlp.ipynb
│   ├── 02_cnn.ipynb
│   ├── 03_tiny_vit.ipynb
│   ├── 04_lora.ipynb
│   └── 05_analysis.ipynb
│
├── scripts/
│   ├── download_datasets.py
│   ├── prepare_datasets.py
│   ├── run_experiment.py
│   └── aggregate_results.py
│
└── docs/
    ├── mathematical_specification.md
    ├── optimizer_design.md
    ├── parity_encoding.md
    ├── deterministic_oracle.md
    ├── unlearning_protocol.md
    ├── baseline_definitions.md
    ├── experimental_protocol.md
    └── limitations.md
```
