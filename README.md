# Muralink for Claude

The Muralink connector and skills in one Claude plugin. Installing it connects Claude to your Muralink account and teaches Claude how to use Muralink well: which app fits a request, what makes a good input, how uploads, credits and confirmations work, and how to run Tasks and Budget.

## What's inside

Version 0.1.13 teaches Claude to open the selected project's Trash in the current workspace and choose Media, Canvas, Pages, Product Search or BOQ Products. Viewing Trash requires Edit or Full project access. Restoring an item takes a separate request.

Version 0.1.12 teaches Claude to recover an exact Trash entry, browse manual and bookmarked products across all pages, and review generated video using labeled stills. 3D Video to Render takes 4–30 seconds and up to eight reference images. These features need the corresponding tools on the connected MCP server.

Version 0.1.11 guides Claude through dependent generations from the first confirmation. With an updated connector and a host that supports tracking, Claude can prepare an image, upscale it and set up the animation in the same conversation. You press Generate for each paid step. If Canvas is still opening, the first card waits for it and offers **Retry connection** after ten seconds.

Version 0.1.10 offers **Create a new Canvas** alongside even one existing Canvas when you have Edit or Full access to the project. Claude asks which project to use when there are several, then shows the Canvases you can edit. It creates the first Canvas in an unambiguous empty project and keeps follow-ups on the Canvas you chose. Selection stays in chat even when Claude cannot see `resolve_chat_canvas`. A website default never answers the project question.

The plugin uses the current workspace when you switch pages. The upload picker accepts Revit projects and families. Change Aspect Ratio uses Claude's question card for any missing ratio or resolution.

This preview connects to the **development server** at `https://mcp-dev.muralinkai.com/mcp`. You sign in with your own account. In expanded view you work in Canvas. Chat cards stay linked for side-by-side review. When direct upload is unavailable, the fallback picker can appear over Canvas. Continue only uploads or attaches the file.

Where offered, the user can choose 1, 2 or 4 variations and review the updated total before pressing Generate in Canvas or chat. Erase accepts instructions, brush marks or both. Product Search checks the final outcome after Stop and avoids claiming a refund without a receipt.

Whiteboards and Sketch Tools use the original linked form for additions. The user opens Render Scene to review any requested settings and presses Generate separately.

For a linked 3D model, capture a view in Canvas to check the price automatically. You can press Generate there or ask for the Generate bar in chat. Chat can review a saved capture even when the camera controls are unavailable.

| Skill | Claude uses it for |
| --- | --- |
| `muralink` | The core flow: projects and Canvases, the side panel, getting files onto the Canvas, choosing an app, credits and confirmations, following a run |
| `muralink-renders` | Floorplan, viewport and 3D model renders; images from a written idea |
| `muralink-image-edits` | Edit Image, staging, erase, background removal, camera angle, Multishot, aspect ratio, restyle, retexture, the hands-on editor tools, 8K upscale |
| `muralink-video` | Animate, walkthroughs, floorplan video, 3D video render, modify, reframe, 4K upscale |
| `muralink-3d-and-cad` | 3D models (GLB or SketchUp SKP) from ideas, product photos and sketches; CAD drawings |
| `muralink-tasks` | Phases, tasks, templates, schedules, time tracking, comments |
| `muralink-budget` | Budget, BOQ items, product sourcing, approvals, estimates and invoices |

## Install

### Claude (web and desktop)

1. Open **Customize > Plugins**, choose **Add**, then **Add marketplace**, and enter `mural-link96/muralink-skills`.
2. Install **muralink**.
3. Sign in to Muralink when Claude asks. On Team and Enterprise plans, an Owner first adds the Muralink connector for the organization.

Without the marketplace, upload `dist/muralink-plugin.zip` under **Customize > Plugins > Add > Upload plugin**.

To add only the connector, use **Customize > Connectors > Add custom connector** with `https://mcp-dev.muralinkai.com/mcp`.

### Organization (admins)

Upload `dist/muralink-plugin.zip` in **Organization settings > Plugins & skills**. Members get the skills automatically. An Owner adds the Muralink connector for the organization.

### Claude Code

```
/plugin marketplace add mural-link96/muralink-skills
/plugin install muralink@muralink
```

Then run `/mcp` and sign in to Muralink.

### Skills only, in other agents

```
npx skills add mural-link96/muralink-skills
```

This copies the skills only. Add the Muralink MCP server (`https://mcp-dev.muralinkai.com/mcp`) in that agent separately.

## Repository layout

```
.claude-plugin/marketplace.json       marketplace entry (Claude and Claude Code)
plugins/muralink/
  .claude-plugin/plugin.json          plugin manifest
  .mcp.json                           Muralink MCP server address
  skills/<name>/SKILL.md              one folder per skill
scripts/validate.py                   checks manifests and skills
scripts/build.py                      builds the upload zips in dist/
```

## Maintaining the public plugin

Every branch is public. Keep credentials, environment files, account data, real project examples and server implementation details out of commits. The plugin's `.mcp.json` contains only the transport type and public endpoint. Switch to production when its address is approved.

1. Edit shared guidance in `plugins/muralink/skills/muralink/SKILL.md` and app-specific instructions in the matching specialist folder. Keep authorization, billing and input enforcement in the MCP server.
2. Run `python -B scripts/validate.py` to check the public files. Maintainers with a trusted local connector checkout also run `python -B scripts/validate.py --mcp-repo ../muralink-mcp`. This checks backticked identifiers against the server source. Verify changed behavior separately against the matching connector version.
3. Bump `version` in `plugins/muralink/.claude-plugin/plugin.json` for skill changes. Update this README, review `git diff --cached` before pushing and submit a pull request to `main`.
4. Run `python -B scripts/build.py` to produce the plugin and individual skill ZIPs under `dist/`. The builder packages only the plugin manifest, connector config and skill guides. Keep generated files out of Git and attach reviewed packages to a versioned release.

Skill frontmatter accepts `name`, `description`, `license`, `compatibility`, `metadata` and `allowed-tools`.
