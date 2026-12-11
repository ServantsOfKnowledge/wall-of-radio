"""Hand-picked list of community radio stations for the Wall. Writes data/radio.json.

Each row: id, name, kind, city, country, region, lat, lon, founded, url, about, events.
Coordinates are town level. Event months are the usual month. Founding years are first broadcasts where known.
"""
import json, sys

SA, EA, EU, NA, LA, AF, OC = 'South Asia', 'East and Southeast Asia', 'Europe', 'North America', 'Latin America', 'Africa and the Middle East', 'Oceania'

def E(t, k, m=None, when=None, u=None):
    return {k2: v for k2, v in dict(t=t, k=k, m=m, when=when, u=u).items() if v is not None}

AIR = E('On air: tune in locally', 'open')
LIVE = E('Listen live online', 'online')
JOIN = E('Volunteer: present, report or produce a show', 'volunteer')

A = [
 # South Asia
 ('sangham', 'Sangham Radio', 'rural', 'Pastapur, Zaheerabad', 'India', SA, 17.6800, 77.6100, 2008, None,
  'India’s first rural community radio licence, run by Dalit women farmers of the Deccan Development Society, in Telugu.', [AIR]),
 ('annafm', 'Anna FM', 'campus', 'Chennai', 'India', SA, 13.0110, 80.2350, 2004, None,
  'India’s first campus community radio, at Anna University, on air since 1 February 2004.', [AIR, JOIN]),
 ('namma', 'Namma Dhwani', 'rural', 'Budikote, Kolar', 'India', SA, 12.9150, 78.0860, 2003, None,
  '“Our voice”: a village media centre that began by sending programmes down cable lines before India allowed community FM.', [AIR]),
 ('radioactive', 'Radio Active 90.4', 'community', 'Bengaluru', 'India', SA, 12.9350, 77.6100, 2007, 'https://www.radioactive.org.in',
  'A Bengaluru community station with shows by and for transgender people, sex workers, waste pickers and migrant workers.', [AIR, LIVE, JOIN]),
 ('bundelkhand', 'Radio Bundelkhand', 'rural', 'Orchha', 'India', SA, 25.3510, 78.6400, 2008, None,
  'A Development Alternatives station for the villages around Orchha, in Bundeli.', [AIR]),
 ('mattoli', 'Radio Mattoli', 'community', 'Wayanad', 'India', SA, 11.7100, 76.0800, 2009, 'https://radiomattoli.org',
  'A Wayanad station that broadcasts in Malayalam and in the languages of the district’s Adivasi communities.', [AIR, LIVE]),
 ('mewat', 'Alfaz-e-Mewat', 'rural', 'Nuh', 'India', SA, 28.1000, 77.0000, 2012, None,
  '“Voice of Mewat”: a station run by the S M Sehgal Foundation for farmers and families in one of Haryana’s poorest districts.', [AIR]),
 ('gurgaon', 'Gurgaon Ki Awaaz', 'community', 'Gurugram', 'India', SA, 28.4595, 77.0266, 2009, None,
  'A community station for the city’s migrant workers, in Hindi and their home languages.', [AIR]),
 ('henvalvani', 'Henvalvani', 'rural', 'Chamba', 'India', SA, 30.3450, 78.3950, None, None,
  'A Garhwali community radio in the hills of Tehri Garhwal.', [AIR]),
 ('kotagiri', 'Radio Kotagiri', 'indigenous', 'Kotagiri', 'India', SA, 11.4210, 76.8620, None, None,
  'Run with the Keystone Foundation for the Nilgiris, in Badaga, Tamil and the languages of the hills’ Adivasi peoples.', [AIR]),
 ('sagarmatha', 'Radio Sagarmatha', 'community', 'Lalitpur', 'Nepal', SA, 27.6700, 85.3200, 1997, 'https://www.radiosagarmatha.org',
  'South Asia’s first independent community radio, on air since 1997.', [AIR, LIVE]),
 ('kothmale', 'Kothmale Community Radio', 'rural', 'Kothmale', 'Sri Lanka', SA, 7.0300, 80.6100, 1989, None,
  'A hill-country station that in 1999 became the first to “radio browse” the internet for its listeners on air.', [AIR]),
 # Africa and the Middle East
 ('bush', 'Bush Radio', 'community', 'Cape Town', 'South Africa', AF, -33.9300, 18.4800, 1993, 'https://bushradio.org.za',
  'Called the mother of community radio in Africa: it began by recording on cassette and went on air without a licence in 1995.', [AIR, LIVE, JOIN]),
 ('ada', 'Radio Ada', 'rural', 'Big Ada', 'Ghana', AF, 5.7800, 0.6300, 1998, None,
  'Ghana’s first community radio, broadcasting in Dangme for fishing and farming communities on the Volta estuary.', [AIR]),
 ('mamafm', 'Mama FM', 'community', 'Kampala', 'Uganda', AF, 0.3300, 32.5800, 2001, None,
  'Uganda’s women’s radio, started by the Uganda Media Women’s Association.', [AIR]),
 # Latin America
 ('huayacocotla', 'Radio Huayacocotla', 'indigenous', 'Huayacocotla', 'Mexico', LA, 20.5300, -98.4800, 1965, None,
  'A Jesuit-founded station in the Veracruz sierra, broadcasting in Spanish, Nahuatl, Otomí and Tepehua.', [AIR]),
 ('pioxii', 'Radio Pío XII', 'community', 'Siglo XX, Llallagua', 'Bolivia', LA, -18.4200, -66.5800, 1959, None,
  'A miners’ radio from Bolivia’s tin mines, part of the tradition of the radios mineras.', [AIR]),
 ('favela', 'Rádio Favela', 'community', 'Belo Horizonte', 'Brazil', LA, -19.9300, -43.9300, 1981, None,
  'A station from the Serra favela that broadcast without a licence for years before becoming legal.', [AIR]),
 ('latribu', 'FM La Tribu', 'community', 'Buenos Aires', 'Argentina', LA, -34.6000, -58.4300, 1989, 'https://fmlatribu.com',
  'An Almagro community station and cultural centre, run as a collective.', [AIR, LIVE, JOIN]),
 # Europe
 ('popolare', 'Radio Popolare', 'listener', 'Milan', 'Italy', EU, 45.4800, 9.1900, 1976, 'https://www.radiopopolare.it',
  'Owned by its listeners and staff, one of the free radios born when Italy opened its airwaves in 1976.', [AIR, LIVE]),
 ('dreyeckland', 'Radio Dreyeckland', 'listener', 'Freiburg', 'Germany', EU, 47.9990, 7.8420, 1977, 'https://rdl.de',
  'Germany’s oldest free radio, started as a pirate station by anti-nuclear protesters.', [AIR, LIVE, JOIN]),
 ('libertaire', 'Radio Libertaire', 'listener', 'Paris', 'France', EU, 48.8600, 2.3800, 1981, None,
  'The voice of the French anarchist federation, on the Paris airwaves since 1981.', [AIR, LIVE]),
 ('student', 'Radio Študent', 'campus', 'Ljubljana', 'Slovenia', EU, 46.0500, 14.4700, 1969, 'https://radiostudent.si',
  'One of Europe’s oldest independent student and urban radio stations.', [AIR, LIVE, JOIN]),
 ('resonance', 'Resonance 104.4 FM', 'community', 'London', 'United Kingdom', EU, 51.5000, -0.0900, 2002, 'https://www.resonancefm.com',
  'An arts station run by London Musicians’ Collective, with hundreds of volunteer presenters.', [AIR, LIVE, JOIN]),
 ('nearfm', 'Near FM', 'community', 'Dublin', 'Ireland', EU, 53.3900, -6.2000, 1983, 'https://www.nearfm.ie',
  'A north Dublin community station, one of Ireland’s first.', [AIR, LIVE, JOIN]),
 # North America
 ('kpfa', 'KPFA', 'listener', 'Berkeley', 'United States', NA, 37.8700, -122.2700, 1949, 'https://kpfa.org',
  'The first listener-supported radio station, founded by the pacifist Lewis Hill and the start of the Pacifica network.', [AIR, LIVE]),
 ('wfmu', 'WFMU', 'listener', 'Jersey City', 'United States', NA, 40.7200, -74.0400, 1958, 'https://wfmu.org',
  'A freeform station where DJs play whatever they like, kept going by its listeners.', [AIR, LIVE]),
 ('kboo', 'KBOO', 'community', 'Portland', 'United States', NA, 45.5100, -122.6500, 1968, 'https://kboo.fm',
  'A volunteer-powered community station on air since 1968.', [AIR, LIVE, JOIN]),
 ('wwoz', 'WWOZ', 'community', 'New Orleans', 'United States', NA, 29.9600, -90.0600, 1980, 'https://www.wwoz.org',
  'The jazz and heritage station of New Orleans, run by volunteer DJs who are often musicians themselves.', [AIR, LIVE, E('New Orleans Jazz & Heritage Festival broadcasts', 'festival', 4)]),
 ('kili', 'KILI Radio', 'indigenous', 'Porcupine', 'United States', NA, 43.2400, -102.3300, 1983, 'https://kiliradio.org',
  '“The Voice of the Lakota Nation”, on the Pine Ridge Reservation in South Dakota.', [AIR, LIVE]),
 ('kuyi', 'KUYI Hopi Radio', 'indigenous', 'Kykotsmovi', 'United States', NA, 35.8700, -110.6300, 2000, 'https://www.kuyi.net',
  'The radio of the Hopi Tribe, broadcasting in Hopi and English.', [AIR, LIVE]),
 ('cfro', 'Vancouver Co-op Radio', 'community', 'Vancouver', 'Canada', NA, 49.2800, -123.1000, 1975, 'https://coopradio.org',
  'CFRO, a co-operative station owned by its members since 1975.', [AIR, LIVE, JOIN]),
 ('ckut', 'CKUT 90.3', 'campus', 'Montreal', 'Canada', NA, 45.5050, -73.5770, 1987, 'https://ckut.ca',
  'McGill’s campus and community station, in English, French and many other languages.', [AIR, LIVE, JOIN]),
 # Oceania
 ('5uv', 'Radio Adelaide', 'campus', 'Adelaide', 'Australia', OC, -34.9200, 138.6000, 1972, 'https://radioadelaide.org.au',
  'Australia’s first community radio station, started as 5UV at the University of Adelaide.', [AIR, LIVE, JOIN]),
 ('3cr', '3CR', 'community', 'Melbourne', 'Australia', OC, -37.8000, 144.9800, 1976, 'https://www.3cr.org.au',
  'Melbourne’s community radio for unions, migrant communities and First Nations voices.', [AIR, LIVE, JOIN]),
 ('4zzz', '4ZZZ', 'community', 'Brisbane', 'Australia', OC, -27.4600, 153.0300, 1975, 'https://4zzz.org.au',
  'Brisbane’s independent music and news station, first on air in 1975.', [AIR, LIVE, JOIN]),
 ('caama', 'CAAMA Radio', 'indigenous', 'Alice Springs', 'Australia', OC, -23.7000, 133.8800, 1980, 'https://caama.com.au',
  'The radio of the Central Australian Aboriginal Media Association, in Arrernte, Pitjantjatjara, Warlpiri and other languages.', [AIR, LIVE]),
 ('koori', 'Koori Radio', 'indigenous', 'Sydney', 'Australia', OC, -33.8900, 151.1900, 2001, 'https://kooriradio.com',
  'Gadigal Information Service’s station for Aboriginal and Torres Strait Islander music and voices in Sydney.', [AIR, LIVE]),
]

GOV = {'annafm'}  # a state university station; the rest are run by NGOs, collectives and listeners

# Days kept by community radio everywhere.
DAYS = [
 E('World Radio Day (13 February)', 'day', 2, None, 'https://www.unesco.org/en/days/world-radio'),
 E('International Mother Language Day (21 February): radio in your own language', 'day', 2),
 E('World Press Freedom Day (3 May)', 'day', 5),
 E('International Day for Universal Access to Information (28 September)', 'day', 9),
]

# One thing each station keeps that a listener would not expect.
TREASURE = {
    'sangham': 'Programmes made for years on tape and played back to village groups, before India gave the women a licence.',
    'kothmale': 'The first “radio browsing”: presenters searched the web on air for listeners’ questions, in 1999.',
    'bush': 'Its early tapes, made when broadcasting without a licence could land the team in court.',
    'kpfa': 'Its archive in the Pacifica Radio Archives, with recordings of James Baldwin, Martin Luther King Jr. and Allen Ginsberg.',
    'wfmu': 'One of the world’s largest record libraries held by a radio station.',
    'dreyeckland': 'Its start as Radio Verte Fessenheim, a pirate voice of the protest against a nuclear plant.',
    'kili': 'A tower on Porcupine Butte that carries Lakota voices across the reservation.',
}

APPROX = {}


def build(out):
    keys = 'id name kind city country region lat lon founded url about events'.split()
    rows = [dict(zip(keys, r)) for r in A]
    ids = [r['id'] for r in rows]
    assert not (set(GOV) - set(ids)), set(GOV) - set(ids)
    assert len(ids) == len(set(ids)), 'duplicate id'
    assert not (set(TREASURE) - set(ids)), set(TREASURE) - set(ids)
    for r in rows:
        if r['id'] in APPROX: r['approx'] = APPROX[r['id']]
        if r['id'] in TREASURE: r['treasure'] = TREASURE[r['id']]
        r['own'] = 'government' if r['id'] in GOV else 'private'
        assert (r['lat'] is None) == (r['lon'] is None) and (r['lat'] is None or (-90 <= r['lat'] <= 90 and -180 <= r['lon'] <= 180)), r['id']
        for e in r['events']:
            assert e.get('m') is None or 1 <= e['m'] <= 12, r['id']
    json.dump({'radio': [{k: v for k, v in r.items() if v is not None} for r in rows], 'days': DAYS}, open(out, 'w'), ensure_ascii=False, separators=(',', ':'))
    print(len(rows), 'radio', len({r['country'] for r in rows}), 'countries')

if __name__ == '__main__':
    build(sys.argv[1] if len(sys.argv) > 1 else 'data/radio.json')
