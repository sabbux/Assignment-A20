from pathlib import Path
import numpy as np
import pandas as pd

BIOMARKERS = ["ALT", "AST", "GGT"]
AGE_BINS = [-np.inf, 40, 56, np.inf]  # <40, 40-55 (inclusi), >55
AGE_LABELS = ["<40", "40-55", ">55"]
MIN_STRATIFIED_N = 5


def assign_age_group(age_series: pd.Series) -> pd.Categorical:
    """Assegna le fasce di età definite a priori (<40, 40-55, >55)."""
    return pd.cut(
        age_series,
        bins=AGE_BINS,
        labels=AGE_LABELS,
        right=False,  # [a, b): <40, [40, 56) cioè 40-55, >=56 cioè >55
    )


def summarize_biomarkers_by_category(df: pd.DataFrame) -> pd.DataFrame:
    """Calcola statistiche robuste e conteggio outlier (senza rimuoverli) per categoria."""
    rows = []
    categories = sorted(df["Category"].dropna().unique())

    for marker in BIOMARKERS:
        for cat in categories:
            sub = df.loc[df["Category"] == cat, marker]
            n_total = len(sub)
            n_missing = int(sub.isna().sum())
            valid = sub.dropna()
            n_valid = len(valid)

            if n_valid == 0:
                continue

            q1 = valid.quantile(0.25)
            med = valid.quantile(0.50)
            q3 = valid.quantile(0.75)
            iqr = q3 - q1
            p5 = valid.quantile(0.05)
            p95 = valid.quantile(0.95)
            upper_tukey = q3 + 1.5 * iqr
            upper_extreme = q3 + 3.0 * iqr

            rows.append(
                {
                    "Biomarker": marker,
                    "Category": cat,
                    "n_total": n_total,
                    "n_valid": n_valid,
                    "n_missing": n_missing,
                    "median": round(med, 2),
                    "Q1": round(q1, 2),
                    "Q3": round(q3, 2),
                    "IQR": round(iqr, 2),
                    "p5": round(p5, 2),
                    "p95": round(p95, 2),
                    "min": round(valid.min(), 2),
                    "max": round(valid.max(), 2),
                    "n_gt_Q3_1.5IQR": int((valid > upper_tukey).sum()),
                    "n_gt_Q3_3IQR": int((valid > upper_extreme).sum()),
                }
            )

    return pd.DataFrame(rows)


def main() -> None:
    root = Path(__file__).resolve().parents[1]
    data_path = root / "data" / "hcvdat0.csv"
    results_dir = root / "results"
    results_dir.mkdir(parents=True, exist_ok=True)

    df = pd.read_csv(data_path)

    if "CGT" in df.columns and "GGT" not in df.columns:
        df = df.rename(columns={"CGT": "GGT"})
        print("[INFO] Colonna grezza 'CGT' rinominata in 'GGT' (refuso noto nel dataset UCI 571).")

    print("=== 1. DIMENSIONI E COLONNE ===")
    print(f"Righe: {df.shape[0]} | Colonne: {df.shape[1]}")
    print("Colonne:", list(df.columns))
    print("\nTipi di dato:")
    print(df.dtypes)

    print("\n=== 2. DUPLICATI ===")
    print(f"Righe interamente duplicate: {df.duplicated().sum()}")
    if "ID" in df.columns:
        print(f"ID duplicati: {df['ID'].duplicated().sum()}")
        feature_cols = [c for c in df.columns if c != "ID"]
        print(
            f"Righe duplicate ignorando ID: {df.duplicated(subset=feature_cols).sum()}"
        )

    print("\n=== 3. VALORI MANCANTI (TUTTO IL DATASET) ===")
    missing_summary = pd.DataFrame(
        {
            "n_missing": df.isna().sum(),
            "pct_missing": (df.isna().mean() * 100).round(2),
        }
    )
    print(missing_summary[missing_summary["n_missing"] > 0])
    missing_summary.to_csv(results_dir / "eda_missing_overall.csv")

    print("\n=== 4. MANCANTI PER CATEGORIA (SOLO VARIABILI DI INTERESSE) ===")
    key_cols = ["Age", "Sex"] + BIOMARKERS
    missing_by_cat = df.groupby("Category")[key_cols].apply(lambda g: g.isna().sum())
    print(missing_by_cat)
    missing_by_cat.to_csv(results_dir / "eda_missing_by_category.csv")

    complete_cases = df[["Category", "Age"] + BIOMARKERS].dropna().shape[0]
    print(
        f"\nComplete-case su (Category, Age, ALT, AST, GGT): {complete_cases} / {len(df)}"
    )

    print("\n=== 5. DISTRIBUZIONE DELLE CATEGORIE ===")
    cat_counts = df["Category"].value_counts().sort_index()
    cat_pct = (df["Category"].value_counts(normalize=True).sort_index() * 100).round(2)
    cat_table = pd.DataFrame({"n": cat_counts, "pct": cat_pct})
    print(cat_table)

    print("\n=== 6. DISTRIBUZIONE ETÀ E CONTINGENZA CATEGORIA x FASCIA DI ETÀ ===")
    print("Età complessiva:")
    print(df["Age"].describe().round(2))
    print("\nEtà mediana (IQR) per categoria:")
    age_by_cat = df.groupby("Category")["Age"].agg(
        n="count",
        median="median",
        Q1=lambda s: s.quantile(0.25),
        Q3=lambda s: s.quantile(0.75),
        min="min",
        max="max",
    )
    print(age_by_cat.round(2))

    df["Age_Group"] = assign_age_group(df["Age"])
    crosstab_age = pd.crosstab(df["Category"], df["Age_Group"], margins=True)
    print("\nTabella di contingenza Category x Age_Group:")
    print(crosstab_age)
    crosstab_age.to_csv(results_dir / "eda_category_age_crosstab.csv")

    print(f"\nSottogruppi con n < {MIN_STRATIFIED_N} (non informativi per i test):")
    ct_no_margins = pd.crosstab(df["Category"], df["Age_Group"])
    for cat in ct_no_margins.index:
        for grp in ct_no_margins.columns:
            n_val = ct_no_margins.loc[cat, grp]
            if n_val < MIN_STRATIFIED_N:
                print(f"  - {cat} | {grp}: n = {n_val}")

    print("\nTabella di contingenza Category x Sex (contesto demografico):")
    print(pd.crosstab(df["Category"], df["Sex"], margins=True))

    print("\n=== 7. CONTROLLO VALORI <= 0 (PER EVENTUALE SCALA LOG) ===")
    for marker in BIOMARKERS:
        n_nonpos = int((df[marker].dropna() <= 0).sum())
        print(f"{marker}: valori <= 0 -> {n_nonpos}")

    print("\n=== 8. STATISTICHE DESCRITTIVE ROBUSTE PER BIOMARCATORE (U/L) ===")
    desc_df = summarize_biomarkers_by_category(df)
    print(desc_df.to_string(index=False))
    desc_df.to_csv(results_dir / "eda_descriptives_overall.csv", index=False)

    print(f"\nTabelle EDA salvate in: {results_dir}")


if __name__ == "__main__":
    main()