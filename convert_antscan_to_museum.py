
from pathlib import Path
import csv, json, sys, math

ROOTS = {
    'Myrmicinae':'myrmicinae-root',
    'Ponerinae':'ponerinae-root',
    'Formicinae':'formicinae-root',
    'Dorylinae':'dorylinae-root'
}

ROLE_KEYWORDS = {
    'fungus':'Herbivore-farmer',
    'leaf-cutter':'Herbivore-farmer',
    'pred':'Predator',
    'trap-jaw':'Ambush predator',
    'raid':'Nomadic predator',
    'army':'Nomadic predator',
    'wood':'Wood excavator',
    'carpenter':'Wood excavator',
    'desert':'Thermal scavenger',
    'canopy':'Arboreal glider',
    'glid':'Arboreal glider',
    'scaven':'Thermal scavenger'
}

BODY_KEYWORDS = {
    'major':'robust polymorphic',
    'leaf-cutter':'robust polymorphic',
    'trap-jaw':'elongate fast-strike',
    'glid':'flattened armored',
    'turtle':'flattened armored',
    'army':'long-legged raider',
    'desert':'cursorial gracile',
    'runner':'cursorial gracile'
}

DIVERSE_STARTER = [
    ('Atta cephalotes','Leaf-cutter ant','Myrmicinae','Herbivore-farmer','robust polymorphic'),
    ('Odontomachus bauri','Trap-jaw ant','Ponerinae','Ambush predator','elongate fast-strike'),
    ('Cephalotes atratus','Turtle ant','Myrmicinae','Arboreal glider','flattened armored'),
    ('Eciton burchellii','Army ant','Dorylinae','Nomadic predator','long-legged raider'),
    ('Camponotus pennsylvanicus','Carpenter ant','Formicinae','Wood excavator','generalist robust'),
    ('Cataglyphis bicolor','Desert runner ant','Formicinae','Thermal scavenger','cursorial gracile')
]

def guess(mapping, text, default):
    t = (text or '').lower()
    for k, v in mapping.items():
        if k in t:
            return v
    return default

def f(v, default=0.0):
    try:
        return float(v)
    except:
        return default

def make_phylo(i, subfamily):
    root = ROOTS.get(subfamily, 'myrmicinae-root')
    x = 140 + (i % 3) * 120
    y = 90 + (i // 3) * 90
    return {"x":x, "y":y, "parent":root}

def starter_rows():
    rows = []
    for i, (species, common, subfamily, role, bodyplan) in enumerate(DIVERSE_STARTER):
        rows.append({
            'id': species.lower().replace(' ','-'),
            'species': species,
            'common': common,
            'subfamily': subfamily,
            'caste': 'worker',
            'habitat': 'Import real habitat from Antscan metadata',
            'role': role,
            'bodyPlan': bodyplan,
            'mandibleLength': 0,
            'mandibleCurvature': 0,
            'thoraxRatio': 0,
            'headWidth': 0,
            'bodyLength': 0,
            'legLength': 0,
            'spineLength': 0,
            'eyeSize': 0,
            'soldierScale': 1.0,
            'queenScale': 1.0,
            'meshUrl': '',
            'thumbnail': '',
            'notes': 'Starter broad-diversity placeholder awaiting Antscan export.'
        })
    return rows

def convert(rows):
    if not rows:
        rows = starter_rows()
    specimens = []
    for i, row in enumerate(rows):
        species = row.get('species') or row.get('taxon') or f'specimen-{i+1}'
        note_text = ' '.join(str(row.get(k,'')) for k in row.keys())
        subfamily = row.get('subfamily') or row.get('clade') or 'Unknown clade'
        role = row.get('role') or guess(ROLE_KEYWORDS, note_text, 'Unclassified ecology')
        bodyplan = row.get('bodyPlan') or guess(BODY_KEYWORDS, note_text, 'generalist')
        specimens.append({
            'id': row.get('id') or species.lower().replace(' ','-'),
            'species': species,
            'common': row.get('common') or species,
            'role': role,
            'bodyPlan': bodyplan,
            'clade': subfamily,
            'caste': row.get('caste') or 'worker',
            'habitat': row.get('habitat') or row.get('locality') or 'Unknown habitat',
            'diet': row.get('diet') or 'Unknown diet',
            'notes': row.get('notes') or 'Imported from Antscan-style metadata.',
            'traits': {
                'mandibleLength': f(row.get('mandibleLength')),
                'mandibleCurvature': f(row.get('mandibleCurvature')),
                'thoraxRatio': f(row.get('thoraxRatio')),
                'headWidth': f(row.get('headWidth')),
                'bodyLength': f(row.get('bodyLength')),
                'legLength': f(row.get('legLength')),
                'spineLength': f(row.get('spineLength')),
                'eyeSize': f(row.get('eyeSize'))
            },
            'casteDiff': {'worker': 1.0, 'soldier': f(row.get('soldierScale'),1.0), 'queen': f(row.get('queenScale'),1.0)},
            'body': {'head':[2.2,1.5,2.1], 'mesosoma':[2.5,1.5,1.8], 'gaster':[2.4,1.8,2.5], 'color':row.get('color') or '#7a4f2f', 'mandibleScale':1.0, 'legScale':1.0, 'spines':False},
            'ecology': [x.strip() for x in (row.get('ecology') or role).split(';') if x.strip()],
            'phylo': make_phylo(i, subfamily),
            'meshUrl': row.get('meshUrl') or '',
            'thumbnail': row.get('thumbnail') or ''
        })
    return {'specimens': specimens}

if __name__ == '__main__':
    if len(sys.argv) < 3:
        raise SystemExit('Usage: python convert_antscan_to_museum.py input.csv output.json')
    input_path, output_path = Path(sys.argv[1]), Path(sys.argv[2])
    rows = []
    if input_path.exists() and input_path.stat().st_size > 0:
        with input_path.open() as f:
            rows = list(csv.DictReader(f))
    output_path.write_text(json.dumps(convert(rows), indent=2))
