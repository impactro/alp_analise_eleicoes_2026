"""Compara o comparecimento de 2026 na mesma chave territorial por seção."""

import argparse
import json
from collections import defaultdict
from pathlib import Path
from fractions import Fraction

from scripts.conferir_historico_secoes import DETAIL_PINS, key, normalized, rows, selected


def summarize(path):
    provenance = {}
    turns = {1: {}, 2: {}}
    for row in rows(path, 2026, 'detail', provenance, DETAIL_PINS[2026]):
        turn = int(row['NR_TURNO'])
        if turn not in turns or not selected(row, 2026, turn) or row['SG_UF'] == 'ZZ':
            continue
        if (normalized(row['ST_SECAO_INSTALADA']), normalized(row['ST_SECAO_ANULADA'])) != ('SIM', 'NAO'):
            continue
        section = key(row)
        if section in turns[turn]:
            raise ValueError('Seção presidencial duplicada no turno')
        eligible, attendance, absent = (int(row[name]) for name in ('QT_APTOS', 'QT_COMPARECIMENTO', 'QT_ABSTENCOES'))
        if min(eligible, attendance, absent) < 0 or eligible != attendance + absent:
            raise ValueError('Comparecimento, abstenções e aptos não conciliam')
        turns[turn][section] = (eligible, attendance, row['NR_LOCAL_VOTACAO'])

    first, second = turns[1], turns[2]
    matched = first.keys() & second.keys()
    if not matched:
        raise ValueError('Nenhuma seção pareada')
    stable = [section for section in matched if first[section][0] == second[section][0] and first[section][2] == second[section][2]]
    by_uf = defaultdict(lambda: [0, 0, 0, 0, 0])
    for section in matched:
        a, x, _ = first[section]
        b, y, _ = second[section]
        state = by_uf[section[0]]
        state[0] += 1
        state[1] += x
        state[2] += y
        state[3] += a
        state[4] += b
    extreme = {'rise': 0, 'fall': 0}
    for section in stable:
        eligible, before, _ = first[section]
        if eligible < 100:
            continue
        delta = second[section][1] - before
        if 5 * delta >= eligible:
            extreme['rise'] += 1
        if -5 * delta >= eligible:
            extreme['fall'] += 1
    return {'source': provenance['detail2026'], 'scope': 'Brasil sem exterior, presidente, seções instaladas e não anuladas',
            'totalsByTurn': {str(turn): {'sections': len(entries), 'eligible': sum(v[0] for v in entries.values()),
                                        'attendance': sum(v[1] for v in entries.values())} for turn, entries in turns.items()},
            'matched': len(matched), 'firstOnly': len(first) - len(matched), 'secondOnly': len(second) - len(matched),
            'samePollingPlaceAndEligibleTotal': len(stable),
            'stableSectionsAtLeast100Eligible': sum(first[s][0] >= 100 for s in stable),
            'stableSectionsAtLeast100EligibleAndDelta20pp': extreme,
            'byUfMatched': {uf: {'sections': n, 'attendance1': x, 'attendance2': y, 'net': y-x,
                                'rateDeltaPp': round(float(100*(Fraction(y,b)-Fraction(x,a))),4)}
                            for uf, (n,x,y,a,b) in sorted(by_uf.items())}}


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--detail', required=True, type=Path)
    args = parser.parse_args()
    print(json.dumps(summarize(args.detail), ensure_ascii=False, indent=2))
