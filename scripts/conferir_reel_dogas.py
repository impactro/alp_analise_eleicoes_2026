"""Confronta o exemplo de Ceilândia e o saldo em municípios com queda de presença."""

import argparse
import json
from collections import Counter
from pathlib import Path

from scripts.conferir_historico_secoes import DETAIL_PINS, PINS, key, normalized, rows, selected


def summarize(votes_zip, detail_zip):
    sources = {}
    attendance = {1: Counter(), 2: Counter()}
    domestic_sections = {1: set(), 2: set()}
    for row in rows(detail_zip, 2026, 'detail', sources, DETAIL_PINS[2026]):
        turn = int(row['NR_TURNO'])
        if not selected(row, 2026, turn) or row['SG_UF'] == 'ZZ':
            continue
        if (normalized(row['ST_SECAO_INSTALADA']), normalized(row['ST_SECAO_ANULADA'])) != ('SIM', 'NAO'):
            continue
        section = key(row)
        if section in domestic_sections[turn]:
            raise ValueError('Seção duplicada no detalhe')
        domestic_sections[turn].add(section)
        attendance[turn][section[:2]] += int(row['QT_COMPARECIMENTO'])

    municipalities = attendance[1].keys() & attendance[2].keys()
    declining = {m for m in municipalities if attendance[2][m] < attendance[1][m]}
    flavio_declining = Counter()
    totals = {1: Counter(), 2: Counter()}
    ceilandia = {1: Counter(), 2: Counter()}
    labels = {'13': 'Lula', '22': 'Flávio Bolsonaro'}
    for row in rows(votes_zip, 2026, 'votes', sources, PINS[2026]):
        turn = int(row['NR_TURNO'])
        number = row['NR_VOTAVEL']
        if number not in labels or not selected(row, 2026, turn):
            continue
        who = labels[number]
        count = int(row['QT_VOTOS'])
        totals[turn][who] += count
        section = key(row)
        if section[0] == 'DF' and section[2:] == (8, 646):
            ceilandia[turn][who] += count
        if number == '22' and section in domestic_sections[turn] and section[:2] in declining:
            flavio_declining[turn] += count

    gains = {who: totals[2][who] - totals[1][who] for who in labels.values()}
    gain_total = sum(gains.values())
    return {'sources': sources, 'nationalIncludingExterior': totals, 'netGains': gains,
            'sumOfGains': gain_total, 'lulaPctOfSum': round(100 * gains['Lula'] / gain_total, 4),
            'ceilandiaZone8Section646': ceilandia,
            'domesticMunicipalitiesInBothTurns': len(municipalities),
            'municipalitiesWithLowerAbsoluteAttendance': len(declining),
            'flavioVotesInDecliningMunicipalities': flavio_declining,
            'flavioNetInDecliningMunicipalities': flavio_declining[2] - flavio_declining[1],
            'limits': ['O recorte municipal usa contagens absolutas de comparecimento.',
                       'Mudanças agregadas não identificam transições individuais nem a causa da mudança.']}


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--votes', type=Path, required=True)
    parser.add_argument('--detail', type=Path, required=True)
    args = parser.parse_args()
    print(json.dumps(summarize(args.votes, args.detail), ensure_ascii=False, indent=2))
