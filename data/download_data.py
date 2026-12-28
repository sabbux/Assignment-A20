from pathlib import Path
import pandas as pd
from ucimlrepo import fetch_ucirepo


def main() -> None:
    out_dir = Path(__file__).resolve().parent
    out_file = out_dir / "hcvdat0.csv"

    hcv = fetch_ucirepo(id=571)
    df = pd.concat([hcv.data.ids, hcv.data.targets, hcv.data.features], axis=1)

    df.to_csv(out_file, index=False)
    print(f"Dataset salvato in: {out_file}")
    print(f"Dimensioni: {df.shape[0]} righe x {df.shape[1]} colonne")
    print("Colonne:", list(df.columns))


if __name__ == "__main__":
    main()