"""Remember how each published reel did, so the next one can learn from it. The log is a plain CSV that opens in Excel.
usage: results.py show [--log FILE]
       results.py add --reel NAME --platform instagram|facebook|youtube --hours 6 --length 56.4 --views 1000
                      [--avg-seconds 36] [--reached N] [--likes N] [--saves N] [--shares N] [--follows N]
                      [--drop "2 s: 71%, 10 s: 55%"] [--hook "..."] [--note "..."] [--log FILE]
Type only numbers read from the platform. Leave out what it does not show."""
import argparse, csv, os, sys
import base

COLS = ['reel', 'platform', 'hours', 'length', 'views', 'avg_seconds', 'reached', 'likes', 'saves', 'shares', 'follows', 'drop', 'hook', 'note']
DEFAULT = os.path.join(os.path.expanduser('~'), 'Reels', 'Results', 'results.csv')
SEED = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'assets', 'results_seed.csv')


def load(path):
    with open(path if os.path.exists(path) else SEED, encoding='utf-8-sig', newline='') as f:
        return list(csv.DictReader(f))


def save(path, rows):
    os.makedirs(os.path.dirname(os.path.abspath(path)), exist_ok=True)
    with open(path + '.new', 'w', encoding='utf-8-sig', newline='') as f:  # utf-8-sig: Excel then shows Hindi correctly
        w = csv.DictWriter(f, COLS)
        w.writeheader()
        w.writerows(rows)
    os.replace(path + '.new', path)


def num(v):
    try:
        return float(v)
    except (TypeError, ValueError):
        return None


def show(rows):
    print(f"{'reel':<28}{'platform':<11}{'after':>7}{'views':>9}{'length':>8}{'watched':>16}{'saves/1000':>12}")
    for r in rows:
        v, l, a, s = (num(r[c]) for c in ('views', 'length', 'avg_seconds', 'saves'))
        seen = f'{a:g} s ({a / l:.0%})' if a and l else '-'
        print(f"{r['reel'][:27]:<28}{r['platform']:<11}{r['hours'] + ' h':>7}{v or 0:>9,.0f}{l or 0:>7g}s{seen:>16}"
              f"{f'{s / v * 1000:.1f}' if s is not None and v else '-':>12}")
        for c in ('drop', 'note'):
            if r[c]:
                print(f'    {c}: {r[c]}')
    print(f"\n{len({r['reel'] for r in rows})} reel(s). Compare rows from the same platform and the same age only. "
          'Two or three reels are a hint, not proof; replays can push watched time up.')


def main():
    a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    s = a.add_subparsers(dest='do', required=True)
    s.add_parser('show').add_argument('--log', default=DEFAULT)
    p = s.add_parser('add')
    p.add_argument('--log', default=DEFAULT)
    p.add_argument('--platform', required=True, choices=['instagram', 'facebook', 'youtube'])
    for c in COLS:
        if c == 'platform':
            continue
        need = c in ('reel', 'hours', 'length', 'views')
        p.add_argument('--' + c.replace('_', '-'), required=need, type=str if c in ('reel', 'drop', 'hook', 'note') else float)
    a = a.parse_args()
    rows = load(a.log)
    if a.do == 'add':
        new = {c: f'{v:g}' if isinstance(v, float) and v < 1e5 else f'{v:.0f}' if isinstance(v, float) else v or '' for c in COLS for v in [getattr(a, c)]}
        same = [r for r in rows if all(r[c] == new[c] for c in ('reel', 'platform', 'hours'))]
        if same:
            sys.exit('This reel, platform and hour are already in the log. Nothing was changed.')
        rows.append(new)
        save(a.log, rows)
        print('saved to', a.log)
    show(rows)


if __name__ == '__main__':
    main()
