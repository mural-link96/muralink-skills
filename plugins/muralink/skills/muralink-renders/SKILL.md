---
name: muralink-renders
description: Turn design files into photorealistic stills with Muralink. Use when the user wants to render a floorplan, a SketchUp, Rhino, Revit or Blender viewport screenshot, or a 3D model, or to create a concept image from a written idea. Explains which render app fits, what makes a good input and prompt, and the tool inputs for render_floorplan, render_viewport_image, generate_image_from_idea and 3D Model to Render.
---

# Muralink renders

Read the `muralink` skill first for finding the Canvas, uploads, credits and tracking runs.

## Pick the right render

| Source | Wanted | Use |
| --- | --- | --- |
| 2D floorplan image | A still | `render_floorplan` |
| 2D floorplan image | A moving 3D video | `animate_floorplan` (muralink-video) |
| Screenshot or export from SketchUp, Rhino, Revit, Blender, or any image of a massing model | A still | `render_viewport_image` |
| Several viewport screenshots of one scene | A walkthrough video | `render_viewport_walkthrough` (muralink-video) |
| The 3D model file itself (the user wants to orbit it and choose views) | Stills or a walkthrough | `open_canvas_app` with `app_id: "render-3d"` |
| Only words | A concept image | `generate_image_from_idea` |
| Only words | A drawn floorplan, layout or sketch, not a photo | `open_whiteboard` with a `drawing` (muralink-image-edits) |

Draw a requested floorplan on a Muralink whiteboard. Keep the same form for additions. For a requested render, use `change_editor_form` with any supplied `render_prompt`, `render_upscale` or `render_variations` (1, 2 or 4). The user opens Render Scene and presses Generate separately.

If the user has the model file but only wants one view rendered, a screenshot of that view with `render_viewport_image` is faster.

## Floorplan to Render: `render_floorplan`

- Input: `base_image` or `node_id` for a clear floorplan that shows the full layout, openings and labels. Crop out title blocks and other sheets first if the plan is small on the page.
- `prompt` (optional): the presentation angle, style, finishes, furniture and lighting. A clean plan renders well with no prompt when the user is open to interpretation.
- The render keeps room relationships, not exact dimensions. If the user needs verified dimensions or an editable drawing, keep the source plan and say so.

## Viewport to Render: `render_viewport_image`

- Input: one clean still with the intended camera, projection and linework. The model file is not needed.
- `prompt`: mood, time of day, materials, landscape and what must stay unchanged (openings, camera, geometry).
- `upscale`: `true` for 8K, `false` for 2K. Leave out any setting the user did not choose, and ask the questions the tool returns together. Pass `prompt: ""` or `add_references: false` only when the user declines or skips that question.
- `reference_images` (up to 3 saved images): say what each one supplies, such as a finish sample, planting style or lighting mood.
- `aspect_ratio` (optional, for example `"16:9"`): only when the user wants a different shape from the screenshot.
- Check the result keeps the view and the design cues before using it in another app.

## 3D Model to Render: `open_canvas_app`

For a Revit project (`.rvt`) or family (`.rfa`), follow the core skill's model upload steps and use the saved model node. A screenshot exported from Revit is an image and uses `render_viewport_image`.

Keep the same Canvas open throughout. Users can capture views themselves. One saved view produces a still and two to four ordered views produce a walkthrough. The variation selector controls the number of outputs independently of the camera views. Keep the captures when the count changes. Canvas checks the new price and the user presses Generate.

**If the user captured a view or asks for Generate in chat**, check the open renderer first. Call `open_canvas_app` with the project and Canvas IDs, `app_id: "render-3d"` and the existing `form_key`, omitting the revision. This works even when the host has no camera tools. If the key is missing, call with the model's `node_id` and follow the returned `next_arguments`. For `confirmation_required`, show `show_spend_confirmation` immediately. Ask for a first capture only if the open viewer reports zero saved views. A viewer still opening needs a fresh check.

1. **Open.** Find the model with `get_canvas_view`; ask if it is unclear which one. Call `open_canvas_app` with `app_id: "render-3d"`, the model's `node_id` and only the settings the user gave. Keep its `form_key`.
2. **Frame.** Look at candidate angles with `preview_model_views`; imported models can face any direction. If the side the user means is unclear, ask left or right. Adjust with `set_model_camera`.
3. **Capture.** `capture_model_view` with `slot: 1` for a still. Capture 2 to 4 views in camera order only for a walkthrough. To correct a still, replace slot 1.
4. **Settings.** Call `open_canvas_app` with the `next_arguments` from the last capture, and ask the questions it returns together. Apply the answers with `configure_model_render`; saved references go in `reference_node_ids` (up to 3). "8K" answers only the resolution question.
5. **Price.** Call `open_canvas_app` with the latest `next_arguments`:
   - `needs_references` means call `request_media_upload` with the returned `model_render` link. Follow the upload steps in the core skill, including `open_media_upload` with the returned `card_arguments` when requested. **Continue** attaches the images. The user reviews the updated price before pressing Generate.
   - `confirmation_required`: call `show_spend_confirmation`. Generate is always the user's press, in the chat or the Canvas, even with Auto-Approve on.

If a view or setting changes, get a new price. Never send a capture through `render_viewport_image` or a walkthrough tool instead. Captures are lost when the viewer closes or reloads. If it is unclear whether a render started, check the Canvas before trying again. If the 3D controls are missing, the user can capture views and generate in the form on the Canvas.

## Idea to Image: `generate_image_from_idea`

- `prompt`: subject, space, viewpoint, materials, light and mood in concrete words. For example "Corner of a Japandi living room at dusk, oak slatted wall, low linen sofa, warm cove lighting, eye-level view."
- `aspect_ratio`: `auto` or the shape the user needs; pick by where the image will be used (16:9 for slides, 4:5 or 9:16 for social).
- `reference_images` (up to 2): state the role of each.
- Use an edit or render app instead when the image must keep an existing scene's exact layout.

## Good results

- Name what must be preserved as clearly as what should change.
- Offer `variation_count: 2` or `4` only when the user wants options, and `upscale: true` for 8K only when they need print or large-screen output; both cost more.
- After a render, suggest the natural next step only when it helps: `change_image_camera_angle` for another angle, `stage_room` to furnish, `edit_image_with_form` to tweak, `upscale_image_to_8k` to finish.
