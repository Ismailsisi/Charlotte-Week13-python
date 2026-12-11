
"""Week 13 Class 5 independent assessment. Finish TODOs without copying solutions.

Sample:
python code/assessment_starter.py --input data/synthetic_well_daily.csv --output-dir outputs
"""
import argparse
from pathlib import Path

import matplotlib
matplotlib.use("Agg")  # create files without a display
import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns

REQUIRED = {"date", "well_id", "oil_rate_bpd", "pressure_psi", "downtime_hours"}


def load_and_clean(input_file: Path) -> pd.DataFrame:
    """Return a clean, chronologically sorted DataFrame; preserve missing pressures."""

    # TODO 1: pd.read_csv(input_file). Use clear error for missing file.
    if not input_file.exists():
        raise FileNotFoundError(f"File not found: {input_file}")
    df = pd.read_csv(input_file)

    # TODO 2: detect missing REQUIRED columns; raise ValueError identifying them.
    missing = REQUIRED - set(df.columns)
    if missing:
        raise ValueError(f'Missing required columns: {sorted(missing)}')

    # TODO 3: convert 'date' to datetime; reject invalid dates.
    df['date'] = pd.to_datetime(df['date'], errors='raise')

    # TODO 4: convert three numeric measurement columns using pd.to_numeric.
    for col in ('pressure_psi', 'oil_rate_bpd', 'downtime_hours'):
        df[col] = pd.to_numeric(df[col], errors='raise')

    # TODO 5: handle missing pressure values honestly; validate oil rate and downtime.
    if df['pressure_psi'].isna().any():
        print("Warning: Some pressure readings are missing.")

    if (df['oil_rate_bpd'] < 0).any():
        raise ValueError("Oil rate cannot be negative.")

    if (df['downtime_hours'] < 0).any():
        raise ValueError("Downtime hours cannot be negative.")

    # TODO 6: sort by date and well_id, returning a new DataFrame.
    df = df.sort_values(by=['date', 'well_id'])
    return df


def make_dashboard(df: pd.DataFrame, output_dir: Path) -> tuple[Path, Path]:
    """Create and save a 2x2 chart to PNG and PDF; return both paths."""

    # TODO 7: create output directory and 2x2 subplots.
    output_dir.mkdir(parents=True, exist_ok=True)
    fig, ax = plt.subplots(2, 2, figsize=(14, 10))

    # TODO 8: plot oil_rate_bpd trend by well (time series).
    for well, well_data in df.groupby('well_id'):
        ax[0, 0].plot(well_data['date'], well_data['oil_rate_bpd'], label=well, marker='o')

    # TODO 9: plot pressure_psi trend by well on log y-axis (ignore NaN readings).
    for well, well_data in df.groupby('well_id'):
        pressure_data = well_data.dropna(subset=['pressure_psi'])
        ax[0, 1].plot(pressure_data['date'], pressure_data['pressure_psi'], label=well, marker='o')

    ax[0, 1].set_yscale('log')

    # TODO 10: chart downtime sum per well, with readable units.
    downtime = df.groupby('well_id')['downtime_hours'].sum()
    ax[1, 0].bar(downtime.index, downtime.values)
    ax[1, 0].set_ylabel('Downtime (hours)')

    # TODO 11: heatmap of 3-column numeric correlation matrix.
    numeric_data = df[['oil_rate_bpd', 'pressure_psi', 'downtime_hours']]
    correlation = numeric_data.corr()
    sns.heatmap(correlation, annot=True, cmap='coolwarm', ax=ax[1, 1])

    # TODO 12: add titles, axis units, date labels and SYNTHETIC heading.
    ax[0, 0].set_title('Oil Production Trend')
    ax[0, 0].set_xlabel('Date')
    ax[0, 0].set_ylabel('Oil Rate (barrels per day)')
    ax[0, 0].legend()

    ax[0, 1].set_title('Pressure Trend')
    ax[0, 1].set_xlabel('Date')
    ax[0, 1].set_ylabel('Pressure (psi)')
    ax[0, 1].legend()

    ax[1, 0].set_title('Total Downtime per Well')
    ax[1, 0].set_xlabel('Well ID')

    ax[1, 1].set_title('Correlation Heatmap')

    fig.suptitle('SYNTHETIC WELL HEALTH DASHBOARD', fontsize=16)
    fig.tight_layout()

    # TODO 13: save well_health_dashboard.png/.pdf and close figure.
    png_path = output_dir / 'well_health_dashboard.png'
    pdf_path = output_dir / 'well_health_dashboard.pdf'

    fig.savefig(png_path, dpi=300, bbox_inches='tight')
    fig.savefig(pdf_path, bbox_inches='tight')

    plt.close(fig)
    return png_path, pdf_path


def main() -> None:
    parser = argparse.ArgumentParser(description="Synthetic well operations dashboard")
    parser.add_argument("--input", type=Path, required=True)
    parser.add_argument("--output-dir", type=Path, required=True)
    args = parser.parse_args()
    df = load_and_clean(args.input)
    files = make_dashboard(df, args.output_dir)
    print("Saved:", *files)


if __name__ == "__main__":
    main()
