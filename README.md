
# Antscan Museum

Deploy `antscan-museum.html` on a static host.

## To wire the real Antscan dataset
1. Export specimen metadata to `assets/antscan-specimens.json` using the schema in `assets/antscan-specimens.schema.json`.
2. Add meshes as GLB files under `assets/specimens/` and store their relative URLs in each specimen.
3. Replace the demo geometry with mesh loading for `meshUrl` using Three.js `GLTFLoader`.
4. If you have landmark coordinates, add them under each specimen and compute trait summaries from those points.
5. If you have a Newick tree, convert it to the `phyloRoots` structure or render the tree from your own JSON.

## Suggested static hosts
- Vercel
- Netlify
- GitHub Pages

## Mesh loading now enabled
- The app now attempts to load `meshUrl` with Three.js `GLTFLoader`.
- If mesh loading fails, it falls back to procedural placeholder geometry.
- Add GLB meshes under `assets/specimens/` and set `meshUrl` for each specimen.
- Landmark coordinates can be stored under `landmarks` for later direct morphometric computation.

## Import pipeline
- Use `convert_antscan_to_museum.py input.csv output/antscan-museum/assets/antscan-specimens.json` to convert tabular specimen metadata into the museum format.
- The web app now derives mandible span and thorax length from landmark coordinates when they are available.
- This gives you a bridge from Antscan metadata tables to a browser-ready comparative museum dataset.

## Broad starting collection
- Because you have no preferred clade, the starter collection is now phylogenetically broad.
- It spans major functional morphotypes including leaf-cutter, trap-jaw, turtle, army, carpenter, and desert-running ants.
- This matches Antscan's own broad sampling logic across subfamilies, genera, ecologies, and body plans.

## Local build automation
- `build_museum_dataset.py` builds a deployment JSON from a metadata table plus a specimen mesh directory.
- `deploy.sh` regenerates `assets/antscan-specimens.json` before static deployment.
- `LOCAL_PIPELINE.md` documents the expected folder structure and matching rules.

## Coverage report
- Run `python3 coverage_report.py assets/antscan-specimens.json` to summarize the current subfamily, role, and body-plan distribution.
- The starter collection now spans additional extant lineages so the museum feels more like a true phylogenetic walk-through.

## Coverage snapshot
- Current starter set: 12 specimens spanning broad extant lineages and functional morphotypes.
- Use the coverage report to verify subfamily spread before replacing starter entries with real Antscan exports.


## Realistic 3D ant lighting and material
- The museum now uses soft, museum‑style lighting inspired by three‑point illumination and realistic shadowing.
- Ant meshes are rendered with a dark, matte‑cuticle material resembling real ant exoskeletons.
- These changes make the comparison mode look like a scientific 3D exhibit rather than a toy‑like abstraction.
