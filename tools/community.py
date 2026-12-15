"""Hand-picked list of children's, toy, street, village and travelling libraries for the Wall. Writes data/community.json.

Each row: id, name, kind, city, country, region, lat, lon, founded, url, about, events.
Coordinates are city or neighbourhood level. Event months are the usual month; `when` is only set where a dated
announcement was checked. The great national, public and academic libraries are on the Wall of Libraries; this wall is for the small ones.
"""
import json, sys

SA, EA, EU, NA, LA, AF, OC = 'South Asia', 'East and Southeast Asia', 'Europe', 'North America', 'Latin America', 'Africa and the Middle East', 'Oceania'

def E(t, k, m=None, when=None, u=None):
    return {k2: v for k2, v in dict(t=t, k=k, m=m, when=when, u=u).items() if v is not None}

OPEN = E('Open to readers', 'open')
KIDS = E('Story hours and reading for children', 'talk')
VOL = E('Volunteer, give books or start one', 'volunteer')

A = [
 # South Asia
 ('hippocampus', 'Hippocampus Reading Centre, Koramangala', 'children', 'Bengaluru', 'India', SA, 12.9350, 77.6240, 2004, 'https://www.hippocampus.in',
  'A children’s library in a house with a garden, started by Umesh Malhotra so that children could choose their own books.', [OPEN, KIDS]),
 ('bookworm-goa', 'Bookworm', 'children', 'Panaji', 'India', SA, 15.4730, 73.8210, 2005, 'https://www.bookwormgoa.in',
  'A children’s library and reading trust started by Sujata Noronha, which also takes books to Goa’s government schools.', [OPEN, KIDS, VOL]),
 ('tclp', 'The Community Library Project', 'people', 'Delhi', 'India', SA, 28.5330, 77.2190, None, 'https://www.thecommunitylibraryproject.org',
  'Free libraries in working-class neighbourhoods of Delhi and Gurugram, open to anyone, run largely by young volunteers who grew up reading there.', [OPEN, VOL]),
 ('sanathana', 'Sanathanadharmam Library, Neelamperoor', 'village', 'Neelamperoor', 'India', SA, 9.4800, 76.5200, 1926, None,
  'The village library P. N. Panicker started as a young man, where Kerala’s library movement began.', [OPEN, E('Vayana Dinam, Kerala’s Reading Day, on Panicker’s death anniversary (19 June)', 'day', 6)]),
 ('kslc', 'Kerala State Library Council (Granthasala Sangham)', 'village', 'Thiruvananthapuram', 'India', SA, 8.5240, 76.9370, 1945, None,
  'The network P. N. Panicker built from 47 village libraries, now thousands, one in almost every village of Kerala, each with its own reading room.', [OPEN, E('Vayana Dinam, Reading Day (19 June)', 'day', 6)]),
 ('bhilar', 'Bhilar, the Village of Books (Pustakanche Gaav)', 'village', 'Bhilar', 'India', SA, 17.9230, 73.7680, 2017, None,
  'A strawberry-growing village near Mahabaleshwar where homes, temples and schools keep shelves of Marathi books for any visitor to sit and read.', [OPEN]),
 ('toybank', 'Toy Bank', 'toy', 'Mumbai', 'India', SA, 19.0760, 72.8780, 2004, 'https://www.toybank.in',
  'Collects and cleans donated toys and sets up play centres in schools and shelters, so that children who have none can play.', [VOL]),
 ('bsk', 'Bishwo Shahitto Kendro', 'mobile', 'Dhaka', 'Bangladesh', SA, 23.7385, 90.3940, 1978, 'https://bskbd.org',
  'Abdullah Abu Sayeed’s reading movement, whose library buses stop at schools and street corners all over Bangladesh.', [OPEN, KIDS]),
 ('alif-laila', 'Alif Laila Book Bus', 'mobile', 'Lahore', 'Pakistan', SA, 31.5200, 74.3500, 1978, None,
  'A children’s library in an old double-decker bus, the start of a society that runs libraries in schools across Punjab.', [OPEN, KIDS]),
 ('read-nepal', 'READ Nepal Community Library and Resource Centres', 'village', 'Kathmandu', 'Nepal', SA, 27.7170, 85.3240, 1991, None,
  'Village libraries owned by their communities, each paying its way with a small business run alongside it.', [OPEN, VOL]),
 # East and Southeast Asia
 ('tcl-tokyo', 'Tokyo Children’s Library (Tokyo Kodomo Toshokan)', 'children', 'Tokyo', 'Japan', EA, 35.7070, 139.6650, 1974, 'https://www.tcl.or.jp',
  'Grown from home “bunko” libraries that mothers opened in their living rooms, it trains storytellers who tell tales by heart.', [OPEN, KIDS]),
 ('katsura', 'Katsura Bunko', 'children', 'Tokyo', 'Japan', EA, 35.7040, 139.6200, 1958, None,
  'The children’s writer Momoko Ishii opened her own home to neighbourhood children as a library; it inspired thousands of home libraries across Japan.', [OPEN, KIDS]),
 ('kuda-pustaka', 'Kuda Pustaka, the Horse Library', 'mobile', 'Purbalingga', 'Indonesia', EA, -7.3900, 109.3600, None, None,
  'Ridwan Sururi’s horse carries saddlebags of books to the villages on the slopes of Mount Slamet.', [VOL]),
 ('pustaka-bergerak', 'Pustaka Bergerak Indonesia', 'mobile', 'Jakarta', 'Indonesia', EA, -6.2000, 106.8170, None, None,
  'A network of volunteers who take books to remote islands and villages by boat, horse, motorbike and on foot.', [VOL]),
 ('mongolia-mobile', 'Mongolian Children’s Mobile Library', 'mobile', 'Ulaanbaatar', 'Mongolia', EA, 47.9200, 106.9200, None, None,
  'The writer Jambyn Dashdondog has taken books to herders’ children across the Gobi by camel, horse and van.', [VOL]),
 ('kariton', 'Kariton Klasrum', 'mobile', 'Cavite City', 'Philippines', EA, 14.4790, 120.8970, None, None,
  'Efren Peñaflorida’s pushcart classroom and library, wheeled to children who live and work on the streets and dumpsites.', [VOL]),
 # Europe
 ('iyl', 'International Youth Library (Internationale Jugendbibliothek)', 'children', 'Munich', 'Germany', EU, 48.1630, 11.4570, 1949, 'https://www.ijb.de',
  'Jella Lepman’s library of children’s books in more than a hundred languages, in Blutenburg Castle, founded after the war to build bridges between children.', [OPEN, KIDS]),
 ('heure-joyeuse', 'L’Heure Joyeuse', 'children', 'Paris', 'France', EU, 48.8520, 2.3450, 1924, None,
  'France’s first children’s library, in the Latin Quarter, where children were trusted to choose books from open shelves.', [OPEN, KIDS]),
 ('lekotek', 'Lekotek', 'toy', 'Stockholm', 'Sweden', EU, 59.3290, 18.0690, 1963, None,
  'Started by two mothers of children with disabilities, who lent toys and play advice: the idea behind toy libraries in many countries.', [OPEN]),
 ('phonebox', 'Telephone box library, Westbury-sub-Mendip', 'street', 'Westbury-sub-Mendip', 'United Kingdom', EU, 51.2330, -2.7160, 2009, None,
  'An old red telephone box turned into a village book exchange, one of the first of the hundreds now across Britain.', [OPEN]),
 ('bibliomotocarro', 'Bibliomotocarro', 'mobile', 'Ferrandina', 'Italy', EU, 40.4980, 16.4560, 1999, None,
  'The retired teacher Antonio La Cava’s three-wheeled van, a little house of books with a tiled roof, that tours the villages of Basilicata.', [KIDS]),
 ('epos', 'Epos book boat', 'mobile', 'Bergen', 'Norway', EU, 60.3910, 5.3220, 1963, None,
  'A library boat that brings books, and a puppet show or a story, to the islands and fjord villages of western Norway every autumn.', [KIDS]),
 ('cankaya', 'Çankaya bin men’s library', 'people', 'Ankara', 'Turkey', EU, 39.9180, 32.8550, 2017, None,
  'A library of books thrown away with the rubbish, saved and shelved by Ankara’s sanitation workers in an old brick factory, and lent to anyone.', [OPEN]),
 # North America
 ('lfl', 'Little Free Library', 'street', 'Hudson, WI', 'United States', NA, 44.9750, -92.7570, 2009, 'https://littlefreelibrary.org',
  '“Take a book, share a book”: a box on a post in a front yard, now more than a hundred thousand of them in over a hundred countries.', [E('Find a box near you', 'online', None, None, 'https://littlefreelibrary.org/map/'), VOL]),
 ('streetbooks', 'Street Books', 'mobile', 'Portland, OR', 'United States', NA, 45.5200, -122.6800, 2011, 'https://www.streetbooks.org',
  'A bicycle library for people living outside, started by Laura Moulton: no card, no fines, just a name and a promise to bring the book back.', [OPEN, VOL]),
 ('toyloan', 'Los Angeles County Toy Loan Program', 'toy', 'Los Angeles', 'United States', NA, 34.0520, -118.2440, 1935, None,
  'One of the oldest toy libraries in the world, started in the Depression after a shop owner caught a boy stealing toys.', [OPEN]),
 ('fbwl', 'The Free Black Women’s Library', 'people', 'Brooklyn', 'United States', NA, 40.6780, -73.9440, 2015, None,
  'OlaRonke Akinmowo’s library of books by Black women, which began as a pop-up where readers borrow a book by leaving one.', [OPEN, VOL]),
 # Latin America
 ('biblioburro', 'Biblioburro', 'mobile', 'La Gloria', 'Colombia', LA, 9.8300, -73.8000, None, None,
  'The teacher Luis Soriano carries books on two donkeys to the children of the villages around La Gloria.', [VOL]),
 ('ppp-bogota', 'Paraderos Paralibros Paraparques', 'street', 'Bogotá', 'Colombia', LA, 4.6480, -74.0830, None, None,
  'Book stops in Bogotá’s parks: little kiosks where anyone can borrow a book and read it on the grass.', [OPEN]),
 ('arma', 'Arma de Instrucción Masiva', 'mobile', 'Buenos Aires', 'Argentina', LA, -34.6040, -58.3820, 2015, None,
  'Raúl Lemesoff’s old Ford Falcon rebuilt as a tank of books, which gives them away to anyone who promises to read.', [VOL]),
 ('bicicloteca', 'Bicicloteca', 'mobile', 'São Paulo', 'Brazil', LA, -23.5500, -46.6330, 2011, None,
  'A bicycle library for people living on the streets of São Paulo, started by Robson Mendonça.', [OPEN, VOL]),
 # Africa and the Middle East
 ('camel', 'Camel Mobile Library, Garissa', 'mobile', 'Garissa', 'Kenya', AF, -0.4530, 39.6460, 1996, None,
  'The Kenya National Library Service’s camels carry boxes of books to nomadic settlements in the north-east, where there are no roads.', [OPEN]),
 ('shola', 'Shola Children’s Library', 'children', 'Addis Ababa', 'Ethiopia', AF, 9.0200, 38.7500, 2003, None,
  'Yohannes Gebregeorgis’s free children’s library, among the first in Ethiopia, which grew into Ethiopia Reads and its donkey libraries.', [OPEN, KIDS]),
 ('kitengesa', 'Kitengesa Community Library', 'village', 'Kitengesa', 'Uganda', AF, -0.2500, 31.7500, 1999, None,
  'A village library beside a secondary school, built by its readers, that lends books, solar lamps and bicycles.', [OPEN]),
 ('kanoon', 'Kanoon (Institute for the Intellectual Development of Children and Young Adults)', 'children', 'Tehran', 'Iran', AF, 35.7000, 51.4200, 1965, None,
  'Children’s libraries in cities across Iran, and mobile libraries for villages, from the publisher of many of the country’s best-loved picture books.', [OPEN, KIDS]),
]

GOV = {'kslc', 'bhilar', 'camel', 'heure-joyeuse', 'toyloan', 'kanoon', 'ppp-bogota', 'epos'}  # the rest are run by volunteers, trusts and neighbours

# Days kept by community libraries everywhere.
DAYS = [
 E('Library Lovers’ Day (14 February)', 'day', 2),
 E('International Children’s Book Day (2 April, Hans Christian Andersen’s birthday)', 'day', 4),
 E('World Book and Copyright Day (23 April)', 'day', 4, None, 'https://www.unesco.org/en/days/world-book-and-copyright'),
 E('Vayana Dinam, Kerala’s Reading Day (19 June)', 'day', 6),
 E('International Literacy Day (8 September)', 'day', 9),
 E('Children’s Day and National Library Week in India (14–20 November)', 'day', 11),
]

# One thing each library keeps that a visitor would not expect: shown on the Treasures deck, Library of the day and the back of each card.
TREASURE = {
    'lfl': 'The first box: a model one-room schoolhouse Todd Bol built in 2009 in memory of his mother, a teacher, and put on a post in his front yard.',
    'biblioburro': 'Two donkeys, Alfa and Beto, who have carried the books across the hills for years.',
    'camel': 'Camels, because they need no road and little water: a box of books rides on each side.',
    'iyl': 'The White Ravens, its yearly list of remarkable new children’s books from around the world.',
    'phonebox': 'A red telephone box the village adopted from BT for one pound.',
    'cankaya': 'Thousands of books that had been thrown away, now on loan again.',
    'alif-laila': 'A double-decker bus, its seats turned into reading corners.',
    'arma': 'A turret, made of books.',
    'katsura': 'A living room: the library was in the writer’s own house.',
    'toyloan': 'Toys lent like books, and earned: children who bring them back in good shape can keep one.',
    'epos': 'A puppet theatre on board.',
}

APPROX = {'biblioburro': 'state', 'camel': 'region', 'mongolia-mobile': 'country', 'pustaka-bergerak': 'country', 'kuda-pustaka': 'city', 'epos': 'region',
          'lekotek': 'city', 'kitengesa': 'city', 'kanoon': 'city', 'tclp': 'city', 'read-nepal': 'country', 'kslc': 'state', 'bsk': 'city'}

def build(out):
    keys = 'id name kind city country region lat lon founded url about events'.split()
    rows = [dict(zip(keys, r)) for r in A]
    ids = [r['id'] for r in rows]
    assert not (set(GOV) - set(ids)), set(GOV) - set(ids)
    assert len(ids) == len(set(ids)), 'duplicate id'
    assert not (set(TREASURE) - set(ids)), set(TREASURE) - set(ids)
    assert not (set(APPROX) - set(ids)), set(APPROX) - set(ids)
    for r in rows:
        if r['id'] in APPROX: r['approx'] = APPROX[r['id']]
        if r['id'] in TREASURE: r['treasure'] = TREASURE[r['id']]
        r['own'] = 'government' if r['id'] in GOV else 'private'
        assert (r['lat'] is None) == (r['lon'] is None) and (r['lat'] is None or (-90 <= r['lat'] <= 90 and -180 <= r['lon'] <= 180)), r['id']
        for e in r['events']:
            assert e.get('m') is None or 1 <= e['m'] <= 12, r['id']
    json.dump({'community': [{k: v for k, v in r.items() if v is not None} for r in rows], 'days': DAYS}, open(out, 'w'), ensure_ascii=False, separators=(',', ':'))
    print(len(rows), 'libraries', len({r['country'] for r in rows}), 'countries')

if __name__ == '__main__':
    build(sys.argv[1] if len(sys.argv) > 1 else 'data/community.json')
