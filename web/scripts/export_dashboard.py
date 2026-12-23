"""Export the existing audited aggregate DB to React JSON, never raw customer data."""
import argparse
import json
import sqlite3
from pathlib import Path
TABLES = ('meta','arm_stats','campaign_effects','segment_effects','uplift_curves','uplift_summary','uplift_model_selection','uplift_quintiles','validation_checks')
p = argparse.ArgumentParser()
p.add_argument('database', type=Path, help='Existing real-data data/dashboard.db')
p.add_argument('--output', type=Path, default=Path(__file__).resolve().parents[1] / 'src/results.json')
args = p.parse_args()
with sqlite3.connect(f'file:{args.database.resolve()}?mode=ro', uri=True) as conn:
    conn.row_factory = sqlite3.Row
    meta = dict(conn.execute('SELECT key, value FROM meta'))
    if meta.get('source') != 'hillstrom' or meta.get('n_rows') != '64000':
        raise ValueError('Expected an audited 64,000-customer Hillstrom aggregate DB.')
    data = {table: [dict(row) for row in conn.execute(f'SELECT * FROM {table}')] for table in TABLES}
    if not all(row['passed'] for row in data['validation_checks']):
        raise ValueError('Data validation checks failed.')
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(data, separators=(',', ':'), allow_nan=False))
print(f'Exported aggregate data to {args.output}')
