"""Compara dígitos dos votos por seção com Benford e reconcilia os totais TSE."""

import argparse
import csv
import hashlib
import io
import json
import re
from collections import Counter
from math import log10
from pathlib import Path
from zipfile import ZipFile

from scripts.conferir_historico_secoes import (
    DETAIL_PINS, PINS, aggregate_votes, check_details, count_scope, key, rows,
)


def digit_summary(votes, position):
    observed = Counter(int(str(vote)[position - 1]) for vote in votes if vote >= 10 ** (position - 1))
    digits = range(1, 10) if position == 1 else range(10)
    expected = ({d: log10(1 + 1 / d) for d in digits} if position == 1 else
                {d: sum(log10(1 + 1 / (10 * first + d)) for first in range(1, 10)) for d in digits})
    size = sum(observed.values())
    if not size:
        raise ValueError('Nenhuma contagem elegível para este dígito')
    shares = {d: observed[d] / size for d in digits}
    return {
        'counts': {d: observed[d] for d in digits}, 'n': size,
        'sharePct': {d: round(100 * shares[d], 4) for d in digits},
        'benfordPct': {d: round(100 * expected[d], 4) for d in digits},
        'distancePct': round(50 * sum(abs(shares[d] - expected[d]) for d in digits), 4),
    }


def compare_bu(path, checksum, sections, eligible, year):
    expected = re.search(r'\b[0-9a-fA-F]{128}\b', checksum.read_text(encoding='utf-8')).group().lower()
    with path.open('rb') as stream:
        actual = hashlib.file_digest(stream, 'sha512').hexdigest()
    if actual != expected:
        raise ValueError('SHA-512 do BWEB divergente')
    observed = {}
    all_keys = set()
    ufs = set()
    elections = set()
    with ZipFile(path) as archive, archive.open(path.stem + '.csv') as stream:
        for row in csv.DictReader(io.TextIOWrapper(stream, encoding='latin1', newline=''), delimiter=';'):
            if (row['ANO_ELEICAO'], row['NR_TURNO'], row['CD_CARGO_PERGUNTA']) != (str(year), '2', '1'):
                continue
            elections.add(row['CD_ELEICAO'])
            section = key(row)
            all_keys.add(section)
            ufs.add(section[0])
            option = int(row['NR_VOTAVEL'])
            if option in (13, 22):
                compound = (section, option)
                if compound in observed:
                    raise ValueError('Votação duplicada no BWEB')
                observed[compound] = int(row['QT_VOTOS'])
    if len(ufs) != 1 or len(elections) != 1:
        raise ValueError('O recorte presidencial do BWEB deve conter uma UF e uma eleição')
    uf = ufs.pop()
    in_scope = {section for section in eligible if section[0] == uf}
    found = {section for section, _ in observed if observed.get((section, 13), 0) + observed.get((section, 22), 0) > 0}
    intersection = in_scope & found
    disagreements = sum(sections[k][:2] != [observed.get((k, 13), 0), observed.get((k, 22), 0)] for k in intersection)
    return {'uf': uf, 'file': path.name, 'sha512': actual, 'distinctPresidentialSections': len(all_keys),
            'sectionsCompared': len(intersection), 'onlyInBwebPositive': len(found - in_scope),
            'onlyInSectionVotes': len(in_scope - found), 'nominalDisagreements': disagreements,
            'lula': sum(observed.get((k, 13), 0) for k in intersection),
            'adversario': sum(observed.get((k, 22), 0) for k in intersection)}


def analyze(year, votes_zip, detail_zip, bulletin_files):
    sources = {}
    vote_sections = aggregate_votes(rows(votes_zip, year, 'votes', sources, PINS[year]), year)
    eligible, _, checks = check_details(rows(detail_zip, year, 'detail', sources, DETAIL_PINS[year]), vote_sections, year)
    positive = [vote_sections[key] for key in eligible]
    return {
        'year': year, 'scope': 'Presidente, 2º turno, Brasil e exterior; seções instaladas, não anuladas e com voto nominal positivo',
        'sources': sources, 'checks': checks,
        'bwebComparisons': [compare_bu(path, checksum, vote_sections, eligible, year) for path, checksum in bulletin_files],
        'sectionCounts': count_scope(vote_sections, allowed=eligible, include_foreign=True),
        'totalsInScope': dict(zip(('lula', 'adversario', 'brancos', 'nulos'), map(sum, zip(*(row[:4] for row in positive))))),
        'digits': {candidate: {pos: digit_summary([row[i] for row in positive], pos) for pos in (1, 2)}
                   for i, candidate in enumerate(('lula', 'adversario'))},
    }


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--year', required=True, type=int, choices=(2022, 2026))
    parser.add_argument('--votes', required=True, type=Path)
    parser.add_argument('--detail', required=True, type=Path)
    parser.add_argument('--bu', nargs=2, action='append', type=Path, default=[], metavar=('ZIP', 'SHA512'))
    args = parser.parse_args()
    print(json.dumps(analyze(args.year, args.votes, args.detail, args.bu), ensure_ascii=False, indent=2))
