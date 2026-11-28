"""Reproducible Week 1 cleaning workflow for the FAF6 State dataset."""
from pathlib import Path
import pandas as pd


def project_root() -> Path:
    cwd = Path.cwd()
    return cwd.parent if cwd.name in {"src", "notebooks"} else cwd


def main() -> None:
    root = project_root()
    data_dir = root / "Data"
    output_dir = root / "output"
    output_dir.mkdir(parents=True, exist_ok=True)

    source_path = data_dir / "FAF6.0_State.csv"
    if not source_path.exists():
        raise FileNotFoundError(
            f"Dataset not found: {source_path}. Download FAF6.0_State.csv "
            "from the official FAF6 download page and place it in Data/."
        )

    df = pd.read_csv(source_path)
    print(f"Loaded {len(df):,} rows and {len(df.columns)} columns.")
    print("\nMissing values by column:")
    print(df.isna().sum())
    print("\nExact duplicate rows:", int(df.duplicated().sum()))
    print("Negative tons:", int((df["tons_2022"] < 0).sum()))
    print("Negative value:", int((df["value_2022"] < 0).sum()))

    # Foreign-region/mode nulls depend on trade type and are retained as structural nulls.
    df_clean = df.drop_duplicates().copy()
    destination = output_dir / "FAF6_Cleaned.csv"
    df_clean.to_csv(destination, index=False)
    print(f"\nSaved {len(df_clean):,} rows to {destination}")


if __name__ == "__main__":
    main()
