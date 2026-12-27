# Muralink Claude skills

Treat every branch as public. Keep credentials, private code, user files, local settings and generated ZIPs out of Git. The connector config contains only a public HTTPS address and transport type. Review staged files before pushing. Keep the distribution file list in `scripts/build.py` explicit when adding resources.

Maintain the seven guides under `plugins/muralink/skills/`. Update the core guide for shared behavior and the relevant specialist guide for app details. Bump the plugin version for skill changes and record user-visible changes in the README.

Keep Trash page navigation on `show_muralink_page` first. Confirm that `trash_tab` uses the same item types as `list_trash`, and that an open request never implies recovery.

Keep Trash selection and both paginated product lists aligned with the connector. Check a manual upload and a bookmark beyond page one. Keep the video guide aligned on 4–30 second walkthroughs, eight optional references and read-only inspection of the active saved video. Describe only the sampled stills. Exclude inspection from generation plans.

Keep the core and image editing guides aligned on `resolve_chat_canvas` when available and in-chat selection when missing. Check fresh chats with an attached photo or 3D model, multiple projects including a default, multiple editable Canvases and an empty project. With one editable Canvas, offer a new Canvas if project permissions allow creation. Test a direct share without creation rights separately. Follow `needs_input` one answer at a time. Use the returned `next_tool` and the complete chosen arguments. Never infer a choice from the website default or ask users to create a Canvas manually.

Use `show_muralink_page` before opening a new panel. Preserve the closed-panel fallback, direct Revit model uploads and Claude's multiple-choice questions for missing Change Aspect Ratio settings. In expanded Canvas keep the linked form.

Keep the core, image editing and video guides aligned on dependent runs. Open one Canvas, use `multi_step` only when supported, follow the first form even while connecting and never replay a paid step to reconnect. Check both an initially closed workspace and a standalone action.

Keep linked generation, upload and product search guidance aligned with the MCP tools. Forward returned upload card arguments even in expanded view. Keep the user's Generate press separate from upload, chat replies and repricing. Distinguish view count from variations and a cancellation request from a confirmed refund. Check Erase follow-ups against the dedicated erase prompt.

Keep the core and rendering skills aligned on manual 3D captures. For a Generate request in chat, review the existing form with `open_canvas_app` by key without a revision, even when camera tools are unavailable. Preserve the user's final Generate press.

Keep drawing instructions consistent in the core, image editing and rendering skills. Reuse the original drawing form key and skip viewport inspection during edits. Claude may prepare requested render settings. The user opens Render Scene and separately presses Generate.

After editing the skills, run `python -B scripts/validate.py --mcp-repo ../muralink-mcp` from this repository. Keep distribution builds separate from source edits.
