"""Reproduz três pares nos logs oficiais e imprime somente evidência mascarada."""

import hashlib
import io
import json
import re
import zipfile
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime
from urllib.request import urlopen


ROOT = 'https://resultados.tse.jus.br/oficial/ele2026/arquivo-urna'
DAYS = {1: '04/10/2026', 2: '25/10/2026'}
SECTIONS = {
    'Bragança': ('pa', '04332', '0013', '0344'),
    'Rio Maria': ('pa', '05690', '0060', '0050'),
    'Porto Seguro': ('ba', '38075', '0122', '0643'),
    'Casa Nova': ('ba', '34436', '0066', '0249'),
    'Limeira': ('sp', '66397', '0066', '0200'),
    'São Paulo': ('sp', '71072', '0255', '0478'),
}
PAIRS = [(1, 'Bragança', 'Rio Maria', 2), (2, 'Porto Seguro', 'Casa Nova', 22),
         (1, 'Limeira', 'São Paulo', 23)]
PHASES = {'Registrando mesários antes da votação': 'before',
          'Registrando mesários após a votação': 'after'}
REGISTRATION = re.compile(r'Mesário (\d{12}) registrado')
REQUEST = re.compile(r'Pedido de leitura da biometria do mesário (\d{12})')


def load(url):
    with urlopen(url, timeout=30) as response:
        return response.read()


def read_urna(key):
    city, turn = key
    uf, municipality, zone, section = SECTIONS[city]
    pleito = 3219 + turn
    base = f'{ROOT}/{pleito}/dados/{uf}/{municipality}/{zone}/{section}'
    aux_url = f'{base}/p{pleito:06d}-{uf}-m{municipality}-z{zone}-s{section}-aux.json'
    aux = json.loads(load(aux_url))
    package, = [item for item in aux['hashes'] if item['st'] == 'Totalizado'
                and any(file['tp'] == 'log' for file in item['arq'])]
    log, = [file['nm'] for file in package['arq'] if file['tp'] == 'log']
    signature, = [file['nm'] for file in package['arq'] if file['tp'] == 'vota']
    log_url = f"{base}/{package['hash']}/{log}"
    sig_url = f"{base}/{package['hash']}/{signature}"
    archive = load(log_url)
    digest = hashlib.sha512(archive)
    if digest.digest() not in load(sig_url):
        raise ValueError(f'SHA-512 do log ausente no VSC da seção {zone}/{section}, turno {turn}')
    with zipfile.ZipFile(io.BytesIO(archive)) as bundle:
        lines = bundle.read('logd.dat').decode('latin1').splitlines()
    manifest = {'city': city, 'uf': uf.upper(), 'municipality': municipality,
                'zone': zone, 'section': section, 'turn': turn, 'log': log_url,
                'aux': aux_url, 'vsc': sig_url, 'sha512': digest.hexdigest(),
                'sha256': hashlib.sha256(archive).hexdigest(), 'fileLines': len(lines)}
    return key, (manifest, read_events(lines, DAYS[turn]))


def read_events(lines, day):
    registrations = {'before': {}, 'after': {}}
    authorizations = {}
    phase = request = None
    detail = []
    for line, text in enumerate(lines, 1):
        fields = text.split('\t')
        if len(fields) != 6 or not fields[0].startswith(day + ' ') or fields[3] != 'VOTA':
            continue
        time, serial, message = fields[0][-8:], fields[2], fields[4]
        if message in PHASES:
            phase, request = PHASES[message], None
        elif message == 'Operador encerrou ciclo de registro de mesários':
            phase, request = None, None
        elif m := re.fullmatch(r'Mesário (\d{12}) habilitou o eleitor', message):
            authorizations[m[1]] = authorizations.get(m[1], 0) + 1
        elif phase and (m := REQUEST.fullmatch(message)):
            request = (m[1], serial, {'line': line, 'time': time})
            detail = []
        elif phase and request and serial == request[1]:
            if m := REGISTRATION.fullmatch(message):
                if m[1] != request[0]:
                    raise ValueError(f'Pedido e registro divergentes na linha {line}')
                trace = {'request': request[2], 'registration': {'line': line, 'time': time},
                         'context': detail, 'urn': serial}
                registrations[phase].setdefault(m[1], []).append(trace)
                request = None
            elif message.startswith(('Mesário ', 'Realizada a conferência da biometria',
                                     'Digital capturada não corresponde')):
                if message.startswith('Digital capturada não corresponde'):
                    message = message.split(':', 1)[0]
                detail.append({'line': line, 'time': time, 'message': re.sub(r'\d{12}', '[título]', message)})
    return registrations, authorizations


def seconds_between(first, second):
    fmt = '%H:%M:%S'
    return abs(int((datetime.strptime(second, fmt) - datetime.strptime(first, fmt)).total_seconds()))


def edit_pattern(correct, repeated):
    for index in range(len(correct)):
        shorter = correct[:index] + correct[index + 1:]
        if shorter.zfill(12) == repeated:
            return {'omissionPosition': index + 1, 'leftZeroPadding': True}
        for pos, digit in enumerate(shorter):
            if shorter[:pos] + digit + shorter[pos:] == repeated:
                return {'omissionPosition': index + 1, 'duplicationPositionAfterOmission': pos + 1}
    return None


def summarize(packets, case):
    turn, left, right, reported = case
    l_registered, l_auth = packets[left, turn][1]
    r_registered, r_auth = packets[right, turn][1]
    comparison = 3 - turn
    l_other = packets[left, comparison][1][0]
    r_other = packets[right, comparison][1][0]
    repeated, = l_registered['after'].keys() & r_registered['after'].keys()
    first, = l_registered['after'][repeated]
    second, = r_registered['after'][repeated]
    candidates = r_registered['before'].keys() & r_other['before'].keys() & r_other['after'].keys()
    alternate, = [title for title in candidates - r_registered['after'].keys()
                  if edit_pattern(title, repeated)]
    trails = {}
    for city, number in ((left, repeated), (right, alternate)):
        trails[city] = {str(t): {phase: packets[city, t][1][0][phase].get(number, [])
                               for phase in PHASES.values()} for t in DAYS}
    return {'cities': [left, right], 'turn': turn, 'reportedSeconds': reported,
            'requestSeconds': seconds_between(first['request']['time'], second['request']['time']),
            'registrationSeconds': seconds_between(first['registration']['time'], second['registration']['time']),
            'sameLiteralTitle': True, 'repeatedTitleAfterVoting': {left: first, right: second},
            'comparisonTraces': trails, 'compatibleEdit': edit_pattern(alternate, repeated),
            'stableCompanionsInSecondCity': len(candidates & r_registered['after'].keys()),
            'repeatedTitleAuthorizationEvents': {left: l_auth.get(repeated, 0), right: r_auth.get(repeated, 0)},
            'alternativeTitleAuthorizationEventsInSecondCity': r_auth.get(alternate, 0)}


def main():
    keys = [(city, turn) for city in SECTIONS for turn in DAYS]
    with ThreadPoolExecutor(max_workers=4) as pool:
        packets = dict(pool.map(read_urna, keys))
    result = {'schema': 'alp.mesarios-reel.v1', 'archives': [packets[key][0] for key in keys],
              'cases': [summarize(packets, case) for case in PAIRS],
              'limits': ['Comparação entre carimbos dos logs, sem aferição dos relógios.',
                         'SHA-512 encontrado no VSC, sem validação criptográfica da assinatura.',
                         'Títulos pessoais omitidos; conferência de identidade depende dos documentos e dados competentes.']}
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == '__main__':
    main()
