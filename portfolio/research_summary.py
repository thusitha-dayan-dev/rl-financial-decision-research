"""Read the public, archived research summary; never load market data or models.

Usage: python portfolio/research_summary.py [--json] [--verify]
Python standard library only. Paths resolve relative to this file.
"""
import argparse
import hashlib
import json
from pathlib import Path


def load_summary():
    return json.loads(Path(__file__).with_name('project.json').read_text(encoding='utf-8'))


def verify(summary, root):
    errors = []
    for source in summary['evidence']:
        path = (root / source['path']).resolve()
        if not path.is_relative_to(root.resolve()):
            errors.append(f"Outside repository: {source['path']}")
        elif not path.is_file():
            errors.append(f"Missing evidence: {source['path']}")
        elif hashlib.sha256(path.read_bytes()).hexdigest() != source['sha256']:
            errors.append(f"Changed evidence: {source['path']}")
    return errors


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--json', action='store_true', help='Print the archived project summary as JSON')
    parser.add_argument('--verify', action='store_true', help='Check SHA-256 identities of included evidence')
    args = parser.parse_args()
    summary = load_summary()
    if args.verify:
        errors = verify(summary, Path(__file__).resolve().parents[1])
        if errors:
            parser.exit(1, '\n'.join(errors) + '\n')
    if args.json:
        print(json.dumps(summary, indent=2, ensure_ascii=True))
    else:
        print(summary['title'])
        print(f"Status: {summary['status']} | Evidence as of {summary['evidence_date']}")
        print(summary['conclusion'])
        for result in summary['results']:
            print(f"- {result['label']}: {result['value']}")
        print('Archived development evidence; no live inference, trading, or new backtest.')
        if args.verify:
            print(f"Verified {len(summary['evidence'])} evidence file hashes (identity only, not independent scientific review).")


if __name__ == '__main__':
    main()
