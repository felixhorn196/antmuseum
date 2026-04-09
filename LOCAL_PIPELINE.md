
# Local ingestion workflow

## Folder layout
Place your real Antscan export in this structure:

- `assets/metadata.csv` — specimen metadata table
- `assets/specimens/*.glb` — downloaded mesh files
- `assets/specimens/*.png` — optional thumbnails

## Build command
Run:

`python3 build_museum_dataset.py assets/metadata.csv assets/specimens assets/antscan-specimens.json`

Then deploy the folder as a static website.

## Matching logic
- Meshes are matched by lowercase specimen `id` to GLB filename stem.
- PNG thumbnails are matched the same way.
- If metadata already contains `meshUrl` or `thumbnail`, those values are preserved.

## Metadata fields supported
- species, common, subfamily, clade, caste
- habitat, locality, diet, notes
- mandibleLength, mandibleCurvature, thoraxRatio, headWidth
- bodyLength, legLength, spineLength, eyeSize
- soldierScale, queenScale, meshUrl, thumbnail
