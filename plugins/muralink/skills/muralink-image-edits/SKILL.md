---
name: muralink-image-edits
description: Change existing images on a Muralink Canvas, and draw on Muralink whiteboards. Use when the user wants to edit an image in words or in part of it, change materials or colours, furnish or stage a room, erase an object, remove a background, see another camera angle or a grid of views, change the aspect ratio, restyle a drawing, retexture surfaces, relight, or upscale to 8K. Also use when the user asks to draw, sketch, use a whiteboard, or make a floorplan drawing, layout or diagram in a chat that uses Muralink. Covers edit_image_with_form, relight_image, enhance_image, retexture_image, sketch_on_image, open_whiteboard, draw_in_canvas_form, change_editor_form, open_smart_layers, control_smart_layers, magic_3d_object, stage_room, erase_from_image, remove_image_background, change_image_camera_angle, generate_multishot_grid, change_image_aspect_ratio, restyle_drawing, upscale_image_to_8k and the hands-on editor tools.
---

# Muralink image edits

Read the `muralink` skill first. For a chat photo without a chosen Canvas, call `resolve_chat_canvas` with `{}` when available, or use the core skill's in-chat selection steps for older connectors. Decide the destination before creating an upload link or opening the editor. An attachment alone never requests a new Canvas.

Edit the exact node or version the user means. Follow “Find the right image” in the core skill, pass its `node_id` and `mapping_id`, and ask if several images could match. Wait for an image to finish generating before editing it.

For a requested sequence such as image → 8K → animation, follow the core guide's sequence steps. Open one Canvas, set `multi_step: true` on the first paid app when supported and call `follow_canvas_run` with its form key as soon as the card appears. Use the verified output for the next step. Never repeat a generation to reconnect.

## Choose the edit

Each app has one tool. Edits that use the website's image editor open on the image in Muralink's side panel, with the editor's full form in the chat; the user presses its paid button there. Follow-up changes ("warmer", "only the back wall") go through `change_editor_form` with the form's `form_key`.

| The user wants | Use |
| --- | --- |
| Any change described in words: materials, colours, objects, lighting, style, mood, in all or part of the image | `edit_image_with_form` |
| An object removed and the gap filled | `erase_from_image` (Edit Image's form in Erase mode) |
| Relit with lights the user can move | `relight_image` |
| Tone and colour (brightness, contrast, warmth, saturation, sharpness) | `enhance_image` |
| New materials or paint on specific surfaces | `retexture_image` |
| Drawing or notes on the image | `sketch_on_image` |
| A new drawing: a whiteboard, floorplan drawing, layout, diagram or concept sketch | `open_whiteboard` |
| Objects separated into layers to move, hide or edit | `open_smart_layers` |
| A 3D model of one object in the image | `magic_3d_object` |
| An empty or dated room furnished | `stage_room` |
| A cut-out with a transparent background | `remove_image_background` (free) |
| One new viewpoint of the same scene | `change_image_camera_angle` |
| Several alternative views to choose from | `generate_multishot_grid` |
| A different shape (landscape to portrait, banner) | `change_image_aspect_ratio` |
| A drawing turned into another style (ink, watercolour, marker) | `restyle_drawing` |
| A 2D image or 3D model placed into the scene | `open_image_editor` (Add Elements, website only) |
| A sharper, 8K version | `upscale_image_to_8k` |

## Edit Image: `edit_image_with_form`

- `node_id`: the Canvas image. Edit Image opens on it in the side panel and its form shows in the chat; nothing runs until the user presses Generate.
- `prompt`: the change plus what must stay the same, such as "Replace the sofa with a cognac leather Chesterfield; keep the walls, rug, window and camera unchanged."
- To limit the change to an area, the user picks Region or Auto-segment in the form and marks it on the image.
- `resolution: "8K"` and `variations` 2 or 4 only when asked; they cost more.
- For an accessible chat attachment, follow the direct upload steps in the core skill and edit the returned node. If transfer fails, use `request_media_upload` with `open_editor` app `editimge` and the instructions in its settings. Follow the returned upload steps, including in expanded view.

## Draw and sketch: `open_whiteboard`, `sketch_on_image`

In a chat that uses Muralink, every drawing request goes here, never to a Claude artifact, whiteboard, SVG or code drawing. Make one of those only if the user asks for it by name.

- **New drawing** ("draw a building design in a whiteboard", "sketch a floorplan", "draw the layout"): `open_whiteboard` without `node_id` adds a new 3:2 whiteboard to this chat's Canvas. Pass `node_id` to work on an existing whiteboard.
- **On an existing image** ("mark the window", "outline the sofa"): `sketch_on_image` with the image's `node_id`. Look at the image first (`inspect_canvas_images` with that one node and `refresh: true`, ignoring the label bar), so the marks land in the right place.
- **Draw it yourself** when the user asks you to draw: pass `drawing` with `items`.
  - Item types: path (with `closed` for an outline, and an optional fill), rect, ellipse, arrow and text.
  - Coordinates are fractions of the surface, from 0 to 1, with x running left to right and y top to bottom.
  - Plan the drawing before you call: keep walls straight, close room outlines, and label rooms or parts with text items.
  - Use `layer` to keep parts apart, such as walls, furniture and labels.
- Keep the original `form_key` for every batch. Use `draw_in_canvas_form` for additions and `clear` to redraw a layer. Read or change settings with `change_editor_form`. The existing form updates in place. Do not reopen it or call `inspect_canvas_viewport` while drawing.
- Save whiteboard and Save version are free. Only when the user requests a render, prepare the supplied `render_upscale`, `render_prompt` or `render_variations` (1, 2 or 4) with `change_editor_form`. The user opens Render Scene to review the settings and presses Generate separately. Never open review automatically or send the drawing through `render_viewport_image`.
- **The panel** needs to show the selected Canvas. Follow the core skill's `show_muralink_page` flow if you need to bring it into view.

## Follow-ups in an open form

Use the existing editor's `form_key` or Restyle Drawing's `canvas_form` as `key` for follow-ups. Change only the fields the user requests.

- Settings, instructions, lights, sliders, surfaces, brush or resolution: `change_editor_form`. Leave `settings` out to read what the form shows now.
- Smart Layers: `control_smart_layers`. It reads the layers and can enhance, rename text, hide, reorder or select one. An AI change to a layer opens that layer's edit form, and the user presses its Generate.
- Magic 3D: look at the image first in the same way, then `mark_magic_3d_region` with a rectangle or polygon around the object.

For a requested output count of 1, 2 or 4, use `variations` for Edit Image or Retexture and `variation_count` for Restyle Drawing. Keep the same form open while pricing updates.

## Virtual Staging: `stage_room`

- `prompt`: room type, style and anything to keep or avoid, such as "Scandinavian living room, light oak, keep the fireplace and the window wall clear."
- `remove_existing_furniture: true` when the room is furnished and the user wants it replaced.
- `reference_images` (1): a mood or product image.
- To place one specific product deliberately, use Add Elements (`open_image_editor`) instead.

## Erase and Remove Background

- `erase_from_image` opens Erase on the selected image. Put the removal instructions in `prompt` or omit them if the user will brush over the area. Instructions, strokes or both are valid. For follow-ups, update `erase_prompt` through `change_editor_form` on the same key. Keep the ordinary edit prompt separate. The user starts the erase from Canvas or chat.
- `remove_image_background`: no settings and no credits. The result is added beside the original.

## Camera angle and Multishot

- `change_image_camera_angle`: `horizontal_angle` 0–360 (orbit around the subject), `vertical_angle` -30 to 90 (from below up to top-down), `zoom` 0–10, and an optional `additional_prompt` in scene terms, such as "eye level from the entry, island centred". A new angle is inferred from one image, so unseen areas are invented; for accurate geometry, capture the view from the real model and use muralink-renders.
- `generate_multishot_grid`: `grid_size` `"2x2"` or `"3x3"` and an optional `prompt` naming views to include. Use it to explore, then let the user pick.

## Aspect ratio and Restyle

- Call `change_image_aspect_ratio` with the supplied `aspect_ratio` (for example `"9:16"` or `"16:9"`) and `upscale` (`false` for 2K, `true` for 8K). Omit unspecified settings. On `needs_input`, use Claude's multiple-choice question tool to ask only the returned questions together. Retry with the answers. For “16:9 in 8K” both choices are already set. In expanded Canvas, keep the linked form for review. The app adapts the scene, so check edges and lettering. It does not offer an exact pixel crop.
- `restyle_drawing` asks no questions first:
  - Call it (or the upload card for an attached file) straight away. Pass `prompt` and `upscale` only when the user already gave them; `prompt` can list what to keep (composition, linework, labels).
  - Its chat card shows a copy of the website's Restyle form above Generate: Resolution quality, the "Select style" grid with "Upload your own style", and additional instructions. The same form opens on the image in the side panel, and the two stay linked.
  - The user picks the style in either one. Generate turns on once a style is picked, and its price follows the resolution.
  - When the user asks you to change it ("style 3", "8K", new instructions), call `change_editor_form` with the run's `canvas_form` key and settings `style` (`image1.jpg` for style 1 through `image10.jpg` for style 10), `upscale` or `prompt`.
  - Set `add_references` only when the user wants to upload a style image of their own through the upload card.

## Retexture: `retexture_image`

- Name the surfaces in `surfaces` ("floor", "wall behind the bed"). The user picks textures or paints, in the chat form or the Canvas, and presses Generate.
- After a run the form stays open on the version review, as on the website:
  - The new versions are listed, and choosing the original returns to editing.
  - "Add another texture" retextures the version shown, free until the next Generate.
  - "Edit this image" turns the form into Edit Image's form on that version.
- Do these for the user with `change_editor_form` and `do`: `select_version` with a version `id` from the read, `add_texture`, or `edit_version`.

## Add Elements

Add Elements is the one image tool with no form in the chat. Call `open_image_editor` with the `node_id` and `tool: "add_elements"`, then pass on the steps it returns: the user places a 2D image or 3D model into the scene in the website editor, then presses **Blend**.

## 8K Upscale: `upscale_image_to_8k`

Adds detail and raises resolution to 8K. Settle framing first (aspect ratio, crop) so credits are not spent twice. For video, use `upscale_video_to_4k` (muralink-video).

## Versions

Edits that change a node keep its earlier versions. To go back, use `list_canvas_image_versions` then `activate_canvas_image_version`.
