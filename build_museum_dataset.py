
from pathlib import Path
import csv, json, shutil, sys

ROOTS = {
    'Myrmicinae':'myrmicinae-root',
    'Ponerinae':'ponerinae-root',
    'Formicinae':'formicinae-root',
    'Dorylinae':'dorylinae-root'
}

ROLE_KEYWORDS = {
    'fungus':'Herbivore-farmer', 'leaf-cutter':'Herbivore-farmer', 'pred':'Predator',
    'trap-jaw':'Ambush predator', 'raid':'Nomadic predator', 'army':'Nomadic predator',
    'wood':'Wood excavator', 'carpenter':'Wood excavator', 'desert':'Thermal scavenger',
    'canopy':'Arboreal glider', 'glid':'Arboreal glider', 'scaven':'Thermal scavenger'
}
BODY_KEYWORDS = {
    'major':'robust polymorphic', 'leaf-cutter':'robust polymorphic', 'trap-jaw':'elongate fast-strike',
    'glid':'flattened armored', 'turtle':'flattened armored', 'army':'long-legged raider',
    'desert':'cursorial gracile', 'runner':'cursorial gracile'
}


def f(v, default=0.0):
    try:
        return float(v)
    except:
        return default

def guess(mapping, text, default):
    t = (text or '').lower()
    for k, v in mapping.items():
        if k in t:
            return v
    return default

def phylo_position(i, subfamily):
    root = ROOTS.get(subfamily, 'myrmicinae-root')
    x = 140 + (i % 3) * 120
    y = 90 + (i // 3) * 90
    return {'x': x, 'y': y, 'parent': root}

def build_specimens(rows, specimen_dir):
    specimen_dir = Path(specimen_dir)
    mesh_map = {p.stem.lower(): p for p in specimen_dir.glob('*.glb')}
    thumb_map = {p.stem.lower(): p for p in specimen_dir.glob('*.png')}
    out = []
    for i, row in enumerate(rows):
        species = row.get('species') or row.get('taxon') or f'specimen-{i+1}'
        sid = (row.get('id') or species.lower().replace(' ','-')).lower()
        note_text = ' '.join(str(row.get(k,'')) for k in row.keys())
        subfamily = row.get('subfamily') or row.get('clade') or 'Unknown clade'
        role = row.get('role') or guess(ROLE_KEYWORDS, note_text, 'Unclassified ecology')
        body_plan = row.get('bodyPlan') or guess(BODY_KEYWORDS, note_text, 'generalist')
        mesh = row.get('meshUrl') or ''
        thumb = row.get('thumbnail') or ''
        if not mesh and sid in mesh_map:
            mesh = './assets/specimens/' + mesh_map[sid].name
        if not thumb and sid in thumb_map:
            thumb = './assets/specimens/' + thumb_map[sid].name
        out.append({
            'id': sid,
            'species': species,
            'common': row.get('common') or species,
            'role': role,
            'bodyPlan': body_plan,
            'clade': subfamily,
            'caste': row.get('caste') or 'worker',
            'habitat': row.get('habitat') or row.get('locality') or 'Unknown habitat',
            'diet': row.get('diet') or 'Unknown diet',
            'notes': row.get('notes') or 'Imported by local Antscan museum pipeline.',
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
            'casteDiff': {
                'worker': 1.0,
                'soldier': f(row.get('soldierScale'), 1.0),
                'queen': f(row.get('queenScale'), 1.0)
            },
            'body': {
                'head': [2.2,1.5,2.1], 'mesosoma': [2.5,1.5,1.8], 'gaster': [2.4,1.8,2.5],
                'color': row.get('color') or '#7a4f2f', 'mandibleScale': 1.0, 'legScale': 1.0, 'spines': False
            },
            'ecology': [x.strip() for x in (row.get('ecology') or role).split(';') if x.strip()],
            'phylo': phylo_position(i, subfamily),
            'meshUrl': mesh,
            'thumbnail': thumb
        })
    return {'specimens': out}

def main(input_csv, specimen_dir, output_json):
    with open(input_csv, newline='', encoding='utf-8') as f:
        rows = list(csv.DictReader(f))
    data = build_specimens(rows, specimen_dir)
    Path(output_json).write_text(json.dumps(data, indent=2), encoding='utf-8')
    print(f'Wrote {len(data["specimens"])} specimens to {output_json}')

if __name__ == '__main__':
    if len(sys.argv) != 4:
        raise SystemExit('Usage: python build_museum_dataset.py metadata.csv specimen_dir output.json')
    main(sys.argv[1], sys.argv[2], sys.argv[3])
