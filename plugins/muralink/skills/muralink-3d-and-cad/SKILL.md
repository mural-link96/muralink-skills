---
name: muralink-3d-and-cad
description: Create 3D models and CAD drawings with Muralink. Use when the user wants a 3D model (GLB, or SKP for SketchUp) from a written idea, a product photo or a sketch, or a CAD plan, section or elevation (PNG, DXF, DWG) from an image. Covers generate_3d_from_idea, generate_product_3d_model, generate_3d_from_sketch and convert_image_to_cad.
---

# Muralink 3D and CAD

Read the `muralink` skill first for finding media, uploads, credits and tracking runs.

## Choose the app

| Source | Use |
| --- | --- |
| Only a description | `generate_3d_from_idea` |
| A photo of a real product (chair, lamp, fixture) | `generate_product_3d_model` |
| A sketch or drawing of an object | `generate_3d_from_sketch` |
| An image that should become a technical drawing | `convert_image_to_cad` |

## Shared 3D options

- `output_format`: `glb` (default; web, AR, Blender, Rhino) or `skp` for SketchUp. Same price. Ask when the user has not said which software they use.
- `quality`: `standard` (quick) or `pro` (more detail, costs more). Default to standard unless the user asks for higher fidelity.
- One model per run. The model is added to the Canvas; the user can place it in a scene with Add Elements (`open_image_editor`, muralink-image-edits).

## Idea to 3D: `generate_3d_from_idea`

`prompt`: the object's shape and proportions, main parts, materials, colours and finish, plus real dimensions when they matter, such as "Round pedestal dining table, 120 cm diameter, solid walnut top, fluted base, satin finish."

## Product to 3D: `generate_product_3d_model`

- `base_image` (or `node_id`): one clear photo showing the whole product outline.
- `reference_images` (up to 3, **pro only**): other views of the same product and finish (back, side, detail).
- Check the result from several angles; verify dimensions against the maker's data when they matter.

## Sketch to 3D: `generate_3d_from_sketch`

- `base_image`: the sketch, which sets the shape.
- `prompt` (required): materials, colours, texture and features to carry through.
- `texture_image` (optional): a saved image for the surface look.
- If the user only needs a picture of the sketch, a render is cheaper (muralink-renders).

## Image to CAD: `convert_image_to_cad`

- `base_image`: a clear primary view; up to 3 `reference_images` for other views.
- `diagram_type`: `plan`, `section`, `front_elevation` or `side_elevation`.
- `output_format`: `png` (default), `dxf` or `dwg`.
- `prompt` (required): what to draw, plus real dimensions with units when accuracy matters, such as "Front elevation of the cabinet, overall 1800 × 900 mm, four equal doors."
- Generated dimensions are not measured. Say which dimensions came from the user and which are estimates, and ask for a maker's drawing or one known measurement when accuracy matters for fabrication.
