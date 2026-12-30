"""Audit X21 G1 retrieval against the complete, previously computed population.
Run: python compare.py path/to/CLDB21/reports/assessments.csv
Reads archived measurements. This is a ranking and decision audit, not a new structural solve.
"""
import csv
import hashlib
import json
from collections import Counter
from pathlib import Path
import sys


def main(csv_path):
    data = {s: {} for s in 'ABC'}
    with csv_path.open(encoding='utf-8-sig', newline='') as f:
        for row in csv.DictReader(f):
            s, i = row['scenario'], int(row['candidate_id'])
            assert i not in data[s]
            bits = json.loads(row['definition'])['ribs_R01_first']
            assert bits == format(i, '010b')[::-1]
            data[s][i] = row
    ids = set(range(1024))
    assert all(set(table) == ids for table in data.values())

    def values(s, key):
        return {i: float(data[s][i][key]) for i in ids}
    def objective(s):
        return {i: (float(row['mass_g']), float(row['cost_index'])) for i, row in data[s].items()}
    score = objective('A')
    assert all(objective(s) == score for s in 'BC')
    assert values('A', 'obstructed') == values('B', 'obstructed') == values('C', 'obstructed')
    assert values('A', 'stress_mpa') == values('B', 'stress_mpa')
    assert values('A', 'tip_mm') == values('B', 'tip_mm')

    def dominates(i, j):
        m, c = score[i]
        n, d = score[j]
        return m <= n and c <= d and (m < n or c < d)
    def front(pool):
        return {i for i in pool if not any(dominates(j, i) for j in pool)}

    feasible = {}
    fronts = {}
    for s, limit in [('A', .550), ('B', .650), ('C', .550)]:
        tip, stress, access = (values(s, k) for k in ('tip_mm', 'stress_mpa', 'obstructed'))
        good = {i for i in ids if tip[i] <= limit and stress[i] <= 140 and access[i] == 0}
        feasible[s], fronts[s] = good, front(good)
        for i in ids:
            v = 'reject' if i not in good else 'pareto' if i in fronts[s] else 'dominated'
            if data[s][i]['verdict'] != v:
                raise ValueError(f'Archived verdict differs from reconstructed value for {s}/{i}')

    old = fronts['A']
    latent = ids - old
    dist = {i: min((i ^ j).bit_count() for j in old) for i in latent}
    order = sorted(latent, key=lambda i: (dist[i], i))
    shells = Counter(dist.values())

    def trial(s, k):
        target = fronts[s] - old
        subset = set(order[:k])
        partial = front((old | subset) & feasible[s])
        return dict(k_latent=k, candidates_including_incumbents=k+len(old),
                    retrieved_entrants=sorted(target & subset),
                    entrant_recall=len(target & subset)/len(target),
                    subset_pareto=sorted(partial), missed_pareto=sorted(fronts[s]-partial),
                    spurious_pareto=sorted(partial-fronts[s]))

    answers = {}
    for s in 'BC':
        new = fronts[s] - old
        entries = {}
        for i in sorted(new):
            d = dist[i]
            first = sum(n for r, n in shells.items() if r < d) + 1
            last = first + shells[d] - 1
            entries[i] = dict(prior_verdict=data['A'][i]['verdict'], distance=d,
                              nearest=sorted(j for j in old if (i ^ j).bit_count() == d),
                              id_tie_rank=order.index(i)+1, rank_interval=[first, last])
        answers[s] = dict(added_to_feasible=sorted(feasible[s]-feasible['A']),
                          entries=entries, retrieval=[trial(s, k) for k in (64, 130, 455, 805, 1005)])
    # With unchanged physical evidence under B, only the tip rule has been relaxed.
    added = {i for i, r in data['A'].items() if .55 < float(r['tip_mm']) <= .65
             and float(r['stress_mpa']) <= 140 and float(r['obstructed']) == 0}
    assert feasible['B'] == feasible['A'] | added
    assert front(old | added) == fronts['B']
    # Under C, only a contraction of the feasible set is observed.
    # This property must be proven or checked before reusing the dominance relation.
    assert feasible['C'] <= feasible['A']
    all_dom = {i: {j for j in feasible['A'] if dominates(j, i)} for i in feasible['A']}
    def surviving_winners(witnesses):
        return {i for i in feasible['C'] if not all_dom[i] & witnesses & feasible['C']}
    only_old = surviving_winners(old)
    exact = surviving_winners(feasible['A'])
    assert exact == fronts['C']
    wrong = set(trial('C', 64)['spurious_pareto'])
    print(json.dumps(dict(
        source_sha256=hashlib.sha256(csv_path.read_bytes()).hexdigest(),
        method='Drop A-front incumbents from retrieval, sort other IDs by minimum Hamming distance to A front then numeric ID, re-evaluate shortlist plus incumbents.',
        denominator='Pareto entrants relative to scenario A. A new Pareto entrant can already have been feasible.',
        populations={s: dict(feasible=len(feasible[s]), pareto=sorted(fronts[s])) for s in 'ABC'},
        hamming_shell_sizes=dict(sorted(shells.items())), comparisons=answers,
        threshold_B=dict(newly_feasible=sorted(added),exact_front=sorted(front(old | added))),
        dominance_C=dict(old_pairs=sum(map(len,all_dom.values())), old_front_only_count=len(only_old),
            old_front_only_false_positives=len(only_old-fronts['C']), full_relation_winners=sorted(exact),
            lost_dominance_witnesses_at_64={i:sorted(all_dom[i]&fronts['C']) for i in sorted(wrong)}),
        scope='Synthetic study only. No timing claim, hardware test or solver reduction. The score order is unchanged in B and C.'
    ), indent=2))


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Run without -O so validation checks remain enabled.')
    main(Path(sys.argv[1]))
