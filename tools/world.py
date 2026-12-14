"""Build the world map layer from Wikidata: data/world-<wall>.json.

    python3 tools/world.py bookshops|radio [out]

The same file is in wall-of-bookshops and wall-of-radio; WALLS below holds what differs. The root classes are
looked up by their English label (so no Q-id is hard-coded), then every item that is an instance of one of them
or any subclass is taken. Items with no coordinates of their own take the point of the place they are in or
headquartered at. Wikidata is CC0. Runs weekly in GitHub Actions (.github/workflows/world-<wall>.yml).
"""
import json, re, sys, time, urllib.parse, urllib.request
from datetime import date

WALLS = {
    'bookshops': {
        'roots': ['bookstore', 'bookshop', 'book shop', 'book store', 'bookseller', 'independent bookstore', 'antiquarian bookshop', 'second-hand bookshop', 'used bookstore'],
        'min': 100,  # Wikidata knows few bookshops; OpenStreetMap is the main layer
        'kinds': [('secondhand', r'second|used|antiquar|antikvar|bouquin|libreria antiquaria|old book|rare'), ('comics', r'comic|manga|bande'),
                  ('children', r'child|kinder|enfant|infantil|ragazzi'), ('cafe', r'caf[eé]|coffee|tea'), ('street', r'market|bazaar|stall|bouquiniste'),
                  ('specialist', r'poetry|travel|map|art|music|feminist|radical|religious|christian|islamic|catholic|university|academic|law|medical'),
                  ('independent', r'independent')],
        # shortcut: chains are dropped by name and by having a parent organisation; extend CHAINS when one slips through.
        'drop': r'barnes|waterstones|borders|books-a-million|kinokuniya|thalia|hugendubel|fnac|indigo|chapters|crossword|w ?h ?smith|blackwell|dymocks|mayersche|osiander|weltbild|libraccio|feltrinelli|mondadori|el ateneo|saraiva|bertrand|tsutaya|maruzen|junkudo|eslite|kyobo|times bookstores|mr bookseller|exclusive books|cna\b',
        'chain': True,
    },
    'radio': {
        'roots': ['community radio', 'community radio station', 'campus radio', 'college radio', 'student radio', 'free radio'],
        'min': 50,
        'kinds': [('campus', r'campus|college|student|universit'), ('indigenous', r'indigenous|aboriginal|first nations|native|tribal'),
                  ('rural', r'rural|farm|village'), ('listener', r'free radio|listener|freies'), ('community', r'community')],
        'drop': r'^$',
        'chain': False,
    },
}
# Closed, or no longer a place you can visit, though Wikidata does not say so yet. Add a Q-id here to drop it.
CLOSED = set()

UA = {'User-Agent': 'servantsofknowledge-walls-data/1.0 (open data project)', 'Accept': 'application/sparql-results+json'}
LANGS = 'en,mul,fr,es,de,it,pt,ru,ja,zh,hi'


def sparql(query, tries=6):
    for attempt in range(tries):
        try:
            body = urllib.request.urlopen(urllib.request.Request('https://query.wikidata.org/sparql', urllib.parse.urlencode({'query': query}).encode(), UA), timeout=120).read()
            return json.loads(body)['results']['bindings']
        except Exception as error:  # 429s and timeouts: back off
            print('retry', error, file=sys.stderr)
            time.sleep(10 * (attempt + 1))
    raise SystemExit('Wikidata did not answer')


def qid(uri):
    return uri.rsplit('/', 1)[1]


def kind_of(text, kinds, other):
    return next((k for k, pattern in kinds if re.search(pattern, text or '', re.I)), other)


def rows_for(c, borrowed):
    """Instances of class c: with their own point, or (borrowed) the point of where they are located or headquartered."""
    where = '?a wdt:P625 ?coord .' if not borrowed else 'FILTER NOT EXISTS { ?a wdt:P625 [] } ?a wdt:P276|wdt:P159|wdt:P131 ?p . ?p wdt:P625 ?coord .'
    return sparql(f'''SELECT ?a ?aLabel ?coord ?countryLabel (COUNT(?parent) AS ?parents) WHERE {{ ?a wdt:P31 wd:{c} . {where}
      FILTER NOT EXISTS {{ ?a wdt:P576|wdt:P3999 [] }} OPTIONAL {{ ?a wdt:P17 ?country }} OPTIONAL {{ ?a wdt:P749|wdt:P127 ?parent }}
      SERVICE wikibase:label {{ bd:serviceParam wikibase:language "{LANGS}". }} }} GROUP BY ?a ?aLabel ?coord ?countryLabel LIMIT 40000''', tries=3 if borrowed else 6)


def keep(name, parents, cfg):
    return not (re.search(cfg['drop'], name, re.I) or (cfg['chain'] and parents))


def main(wall, out):
    cfg = WALLS[wall]
    labels = ' '.join(f'"{l}"@en' for l in cfg['roots'])
    roots = {qid(b['r']['value']) for b in sparql(f'SELECT DISTINCT ?r WHERE {{ VALUES ?l {{ {labels} }} ?r rdfs:label ?l . FILTER EXISTS {{ ?x wdt:P31 ?r }} }}')}
    assert roots, 'no root class found by label'
    values = ' '.join('wd:' + r for r in roots)
    classes = {qid(b['c']['value']): b.get('cLabel', {}).get('value', '') for b in sparql(
        f'SELECT DISTINCT ?c ?cLabel WHERE {{ VALUES ?r {{ {values} }} ?c wdt:P279* ?r . SERVICE wikibase:label {{ bd:serviceParam wikibase:language "en". }} }}')}
    print(len(roots), 'root classes', sorted(roots), len(classes), 'classes', file=sys.stderr)
    seen = {}
    for c, label in classes.items():
        try:
            got = rows_for(c, False) + rows_for(c, True)
        except SystemExit:  # one class timing out must not lose the rest
            continue
        for b in got:
            point = re.match(r'Point\(([-\d.eE]+) ([-\d.eE]+)\)', b['coord']['value'])
            key = qid(b['a']['value'])
            name = b.get('aLabel', {}).get('value', key)
            if not point or key in seen or key in CLOSED or re.fullmatch(r'Q\d+', name) or not keep(name, int(b.get('parents', {}).get('value', 0)), cfg):
                continue
            seen[key] = [name, round(float(point[2]), 4), round(float(point[1]), 4), b.get('countryLabel', {}).get('value', ''), key,
                         kind_of(name + ' ' + label, cfg['kinds'], wall if wall == 'radio' else 'bookshop')]
        time.sleep(0.3)
    assert len(seen) > cfg['min'], f'only {len(seen)} places: refusing to overwrite'
    json.dump({'source': 'Wikidata (CC0)', 'retrieved': date.today().isoformat(), 'count': len(seen), 'fields': ['name', 'lat', 'lon', 'country', 'wikidata', 'kind'],
               wall: sorted(seen.values())}, open(out, 'w'), ensure_ascii=False, separators=(',', ':'))
    print(len(seen), wall, 'from', len(classes), 'classes')


if __name__ == '__main__':
    if len(sys.argv) < 2:  # self-check of the offline parts
        b = WALLS['bookshops']
        assert kind_of('Librairie Bouquinerie', b['kinds'], 'bookshop') == 'secondhand' and kind_of('City Lights', b['kinds'], 'bookshop') == 'bookshop'
        assert not keep('Waterstones Piccadilly', 0, b) and not keep('Some Shop', 1, b) and keep('Shakespeare and Company', 0, b)
        assert kind_of('KILI aboriginal radio', WALLS['radio']['kinds'], 'radio') == 'indigenous' and keep('Anything', 3, WALLS['radio'])
        print('ok')
    else:
        main(sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else f'data/world-{sys.argv[1]}.json')
