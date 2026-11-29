# Jellyfin Franchise Explorer

<p align="center">
  <a href="https://www.Gost1o1.pro">
    <img src="docs/Gost1o1-logo.png" alt="Gost1o1" width="220" />
  </a>
</p>

<p align="center">
  Create virtual franchises, eras, phases, and custom watch orders for your existing Jellyfin library—without moving or duplicating your media.
</p>

<p align="center">
  <a href="#install-or-update"><img alt="Install in Jellyfin" src="https://img.shields.io/badge/Install-Jellyfin%20Plugin-086C4F?style=for-the-badge&logo=jellyfin&logoColor=white" /></a>
  <a href="https://github.com/Gost1o1/Jellyfin-Franchise-Explorer/releases"><img alt="Plugin releases" src="https://img.shields.io/badge/Download-Plugin%20Releases-325A82?style=for-the-badge&logo=github&logoColor=white" /></a>
  <a href="https://www.Gost1o1.pro"><img alt="Visit Gost1o1.pro" src="https://img.shields.io/badge/Website-Gost1o1.pro-4C5364?style=for-the-badge&logo=googlechrome&logoColor=white" /></a>
</p>

<p align="center">
  <a href="https://github.com/Gost1o1/Jellyfin-Franchise-Explorer/actions/workflows/build.yml"><img alt="Build status" src="https://github.com/Gost1o1/Jellyfin-Franchise-Explorer/actions/workflows/build.yml/badge.svg" /></a>
  <a href="https://github.com/Gost1o1/Jellyfin-Franchise-Explorer/actions/workflows/build.yml"><img alt="Development builds" src="https://img.shields.io/badge/Preview-Test%20Builds-325A82?logo=githubactions&logoColor=white" /></a>
</p>

> [!IMPORTANT]
> **Experimental project for Jellyfin 12.2.** Franchise Explorer is unfinished and is being tested on a personal Jellyfin server. Features and client compatibility can change. **Back up Jellyfin and your plugin data before installing or updating.** Chronological playback and automatic next-item playback are still experimental; do not assume they work in every client.

## v0.8.9.37 — KefinTweaks library navigation

Franchise Explorer’s Enhanced Home shelf no longer interferes with Jellyfin’s Home cleanup when opening a library.

## v0.8.9.36 — Delayed resume confirmation

Chronological resume allows more time for Jellyfin Web to report its new playback position after a seek. Resume playback shows a single diagnostic if the position cannot be confirmed.

## v0.8.9.35 — Chronological resume

Jellyfin Web restores the saved chronological resume position using the current browser’s playback session. Resume and subtitle errors now appear separately.

## v0.8.9.34 — Subtitle selection

Franchise playback follows Jellyfin’s default subtitle selection when **Override Jellyfin subtitles** is off. An enabled override requests a preferred starting track, and manual changes stay in effect during playback.

## v0.8.9.33 — Enhanced Home and chronological playback

KefinTweaks Enhanced Home gets a dedicated **Franchises** row so hiding Jellyfin's native My Media rows no longer hides the franchise link. Standard Jellyfin Home keeps its existing tile placement.

Chronological playback supplies Jellyfin Web with an explicit queue of the selected movies and episodes, keeping Up Next within the franchise watch order instead of expanding the current show. Resume offsets stay tied to the selected account and verified local playback device. Native queue transitions preserve the previous episode's completion when playback events arrive out of order. Browser regressions use reviewed upstream contracts and mocked server responses; the installed Jellyfin/KefinTweaks client still needs verification.

This release includes the v0.8.9.32 recovery changes.

## v0.8.9.32 — Recovery diagnostics and IMDb search (unreleased)

This branch prepares v0.8.9.32 with less explanatory text in the media recovery dialog and exact manual IMDb ID or title-URL searches for indexed library items. For a missing video, **Check video file** inspects the full server path from Jellyfin's own process and reports read access, file attributes, matching library content types, and actual native records, including unexpected types. **Scan Jellyfin libraries** queues Jellyfin's native scan; automatic recovery retries after indexing finishes. ReadOnly and Archive flags are reported without changing them. A scan request does not guarantee that Jellyfin imports the file, and an unindexed file cannot be linked until it has a real Jellyfin item ID. The published catalog remains on v0.8.9.31; v0.8.9.32 has not been released.

| Component | Current target or requirement |
| --- | --- |
| Plugin build | Jellyfin 12.2 API packages and .NET 10 |
| Home tile and franchise tracker | Jellyfin Web with the separate JavaScript Injector plugin |
| Native clients and automatic next-item playback | Experimental; compatibility must be checked on the actual client |

## v0.8.9.31 — Collapsible recovery library picker

The published v0.8.9.31 release adds collapse controls for the media recovery library picker.

## v0.8.9.30 — Library picker for media recovery

The published v0.8.9.30 release adds a Jellyfin library picker for manually recovering missing media references when automatic remapping cannot resolve them.

## v0.8.9.29 — Automatic remapping and subtitle preferences

The published v0.8.9.29 release adds automatic remapping of missing media references when one library title matches exactly, plus subtitle preferences that persist for the signed-in user across Jellyfin Web and native playback. Ambiguous matches remain available for manual review.

## v0.8.9.28 — Visible media recovery and legacy references

The v0.8.9.28 release added visible media recovery for missing Jellyfin item IDs and access to legacy linked titles that have no browse row.

## v0.8.9.27 — Artwork previews and uploads (merged)

The v0.8.9.27 changes for artwork previews and photo uploads in franchise settings have merged into main. That work is included in v0.8.9.28 and later releases.

## v0.8.9.26 — Automation, media recovery and group layout

The v0.8.9.26 release added IMDb list assignments and background update controls, reviewed media recovery, nested group rows and a compact franchise layout.

## v0.8.9.23 — Franchise settings, media and artwork

Use the franchise tree to edit groups, subgroups and rows. The + button opens media management; settings include poster/backdrop galleries and photo uploads. Preview IMDb additions, removals and missing titles, apply the selected changes, then Save changes. TV shows use full-show cards and consecutive episode ranges; manual edits remain protected. See [Auto-Add documentation](Jellyfin-Franchise-Explorer/docs/AUTO_ADD.md) for source priority, chronology restrictions, persistence, and testing limits. Public IMDb lists are retrieved through the paginated IMDb API, including exact-ID episode matches; the live MCU check retrieved all 571 entries.

## Preview

The settings redesign on this development branch uses the real plugin configuration and Jellyfin library. It includes nested groups, a media-management popup, reviewed IMDb changes, and poster/backdrop selection or uploads. See the [settings editor guide](Jellyfin-Franchise-Explorer/docs/SETTINGS_EDITOR.md) for the new workflow and validation limits. The screenshots below show the earlier published editor.

### Franchise Explorer in action

Browse a complete franchise in one place, with a chronological watch order, phases, movies, TV shows, and collections. This is a **single vertically stitched screenshot** of the recent browser interface.

![Full Franchise Explorer browser showing the Marvel Cinematic Universe, chronological order, phases, movies, TV shows, and collections in one continuous screenshot](docs/screenshots/user-guide/00-franchise-explorer-full-page.png)

### Your franchises, right on Jellyfin Home

The **Franchises** tile sits beside your other libraries. **Continue Your Franchises** displays the current movie or series poster, upcoming episode, progress, and **Resume Watch Order**. The intent on a supported Jellyfin Web client is to start the video directly without navigating through the browsing or Details pages.

![Jellyfin Home with the Franchises My Media tile and the Marvel Cinematic Universe Continue Your Franchises card](docs/screenshots/user-guide/01-jellyfin-home.png)

### Organize franchises, phases, and watch orders

The main **Franchise Explorer settings editor** lets you build virtual hierarchies, create custom rows, select movies and episode ranges from your Jellyfin library, and put entries in exactly the order you want.

![Main Franchise Explorer settings editor with the Marvel Cinematic Universe selected, group hierarchy, and browse-row controls](docs/screenshots/user-guide/10-group-editor.png)

### Pick where to start watching

Open your chronological list from the homepage card's menu. Choose a particular movie or episode, then decide whether to **watch it once** or **count it toward your franchise timeline**. The menu also lets you restart the current item, reset chronological history, or open Details on purpose.

![Chronological Order selection dialog with playback device, numbered movies and episodes, and Watch controls](docs/screenshots/user-guide/04-chronological-selection.png)

### Make every franchise look the way you want

Upload separate posters, backdrops, clearlogos, icons, and banners—or use inherited artwork from existing Jellyfin collections and linked titles. Restoring an inherited slot does not change the original media artwork.

![Franchise Explorer artwork editor with poster, backdrop, clearlogo, thumb/icon, and banner slots](docs/screenshots/user-guide/13-artwork-slots.png)

*Screenshots show one example library and configuration, not bundled content. Direct playback and automatic next-item handoff are experimental and can vary by Jellyfin client.*

See the [Marvel Cinematic Universe example walkthrough](#example-setup-marvel-cinematic-universe) for more screenshots, or jump to the [illustrated user guide](docs/USER_GUIDE.md) for detailed instructions.

**New to Franchise Explorer?** Start with the [complete illustrated user guide](docs/USER_GUIDE.md). It explains every editor field and button, how to resume directly from Jellyfin Home, use the card's three-dot menu, choose whether a selected episode counts toward chronological progress, set up franchises and subgroups, link Jellyfin media, create chronological rows, and manage artwork. The guide includes **20 screenshots** of the recent Home and scrolling settings interface.

## Install or update

Franchise Explorer has a standalone Franchises browser, but its **My Media tile, Continue Your Franchises homepage tracker, and tile settings menu require the separate [JavaScript Injector plugin](https://github.com/n00bcodr/Jellyfin-JavaScript-Injector)**. Install both plugins for the complete Jellyfin Web experience. JavaScript Injector is not bundled with Franchise Explorer.

### Step 1 — Add both plugin repositories

1. Open **Jellyfin Dashboard → Plugins → Repositories**.
2. Select **Add** (or the **+** button).
3. Give the first repository the name **Gost1o1 — Franchise Explorer** and paste this URL:

```text
https://raw.githubusercontent.com/Gost1o1/Jellyfin-Franchise-Explorer/main/manifest.json
```

4. Save, select **Add** again, name the second repository **n00bcodr — JavaScript Injector**, and paste the repository URL from the [JavaScript Injector project's installation instructions](https://github.com/n00bcodr/Jellyfin-JavaScript-Injector#installation). The maintainer states the same catalog URL supports Jellyfin 10.11 and 12:

```text
https://raw.githubusercontent.com/n00bcodr/jellyfin-plugins/main/manifest.json
```

5. Save. If either repository is already present, keep its existing entry rather than creating a duplicate.

### Step 2 — Install the plugins

1. **Back up** Jellyfin and your Franchise Explorer configuration and artwork. The plugin's JSON export includes franchise metadata, **not uploaded image files**.
2. Open **Dashboard → Plugins → Catalog**. Install the Jellyfin 12-compatible **JavaScript Injector** plugin and **Franchise Explorer** from their respective repositories.
3. **Restart Jellyfin** after installing or updating either plugin (on Windows, restart the Jellyfin service).
4. Open **Dashboard → Plugins → JavaScript Injector** (or **JS Injector** in the dashboard sidebar). Under **Plugin Scripts**, you should see **one enabled Franchise Explorer - My Media tile** entry registered by Franchise Explorer itself. In **v0.8.9.33**, its Script ID is `jellyfin-franchise-explorer-my-media-v08933` and Plugin Version is `0.8.9.33`. You do **not** need to click **Add Script** or paste JavaScript manually when this entry is present.
5. Hard-refresh Jellyfin Web with **Ctrl+Shift+R**, then check **Home → My Media → Franchises**, **Continue Your Franchises**, and the separate **Franchises browser**. On a desktop, hover over (or keyboard-focus) the Franchises artwork to reveal its three-dot settings menu. On touch devices the button remains visible. Clicking the rest of the tile opens browsing.
6. Open Franchise Explorer settings to create or manage franchises and chronological watch orders.

**Already installed JavaScript Injector?** Keep the one registered Franchise Explorer plugin script enabled. Avoid creating a second, manually pasted copy; conflicting older scripts can interfere with the homepage integration. Version **0.8.9.37** registers `jellyfin-franchise-explorer-my-media-v08937` and attempts to retire only the old plugin-owned `jellyfin-franchise-explorer-my-media-v08936`, `jellyfin-franchise-explorer-my-media-v08935`, `jellyfin-franchise-explorer-my-media-v08934`, `jellyfin-franchise-explorer-my-media-v08933`, `jellyfin-franchise-explorer-my-media-v08932`, `jellyfin-franchise-explorer-my-media-v08931`, `jellyfin-franchise-explorer-my-media-v08930`, `jellyfin-franchise-explorer-my-media-v08929`, `jellyfin-franchise-explorer-my-media-v08928`, `jellyfin-franchise-explorer-my-media-v08927`, `jellyfin-franchise-explorer-my-media-v08926`, `jellyfin-franchise-explorer-my-media-v08925`, `jellyfin-franchise-explorer-my-media-v08924`, `jellyfin-franchise-explorer-my-media-v08923`, `jellyfin-franchise-explorer-my-media-v08922`, `jellyfin-franchise-explorer-my-media-v08921`, `jellyfin-franchise-explorer-my-media-v08920`, `jellyfin-franchise-explorer-my-media-v08919`, `jellyfin-franchise-explorer-my-media-v08918`, `jellyfin-franchise-explorer-my-media-v08917`, `jellyfin-franchise-explorer-my-media-v08916`, `jellyfin-franchise-explorer-my-media-v08915`, `jellyfin-franchise-explorer-my-media-v08914`, `jellyfin-franchise-explorer-my-media-v08913`, `jellyfin-franchise-explorer-my-media-v08912`, `jellyfin-franchise-explorer-my-media-v08911`, `jellyfin-franchise-explorer-my-media-v08910`, `jellyfin-franchise-explorer-my-media-v0899`, `jellyfin-franchise-explorer-my-media-v0898`, `jellyfin-franchise-explorer-my-media-v0897`, `jellyfin-franchise-explorer-my-media-v0896`, `jellyfin-franchise-explorer-my-media-v0895`, `jellyfin-franchise-explorer-my-media-v0894`, `jellyfin-franchise-explorer-my-media-v0893`, and `jellyfin-franchise-explorer-my-media-v1` entries. If multiple IDs remain, confirm the new script is installed before disabling the old entries. If the browser still displays an older tracker, verify the installed DLL version, restart Jellyfin, and try a private browsing window to rule out cached web assets.

**Franchise title visibility:** Open **Dashboard → Plugins → Franchise Explorer → Playback & Home preferences** and find **Hide franchise titles from Continue Watching and Next Up**. It defaults to **off**, so native Jellyfin titles remain visible. Turn it **on** to hide movies and episodes linked to your active franchise chronological timelines from those two native home rows, including previously viewed episodes after a timeline reset. Unrelated titles remain visible, and the **Continue Your Franchises** card is unchanged. This is a **per-user, per-browser display preference**; configure it separately on other browsers/devices. No Jellyfin watched/resume records are altered.

**Still seeing an older layout?** v0.8.9.37 displays the root franchise name, the current series or movie, the next episode (where applicable), Primary poster artwork in both portrait and landscape layouts (with a blurred poster backdrop), and progress. The My Media tile includes cinematic ensemble artwork, with **Franchises** centered and a softened background; its three-dot menu stays **inside the bottom-right of the tile artwork**. The root browsing page displays franchise posters directly with **TV Shows / Movies** counts, no extra subsection heading, and **Your order** as the navigation default. On the Continue Your Franchises card, its three-dot menu works **without opening the Franchises browser**: **Restart chronological history** opens a small centered confirmation asking whether to reset the named franchise; **Restart current viewing** starts the current video at 0:00, preserving earlier timeline history; **Select from chronological list** displays the full existing scrolling list as a centered popup **over Jellyfin Home**, exactly as in the homepage layout. The player choices and tracked vs one-off viewing options remain. This release also intercepts stale navigation links from older Injector scripts, but you should still disable duplicate manual scripts. Long lists in the editor can be collapsed. In Jellyfin Web's browser DevTools Console, run `window.__franchiseExplorerUiVersion` to check the actual script; it should return `0.8.9.37`. The tracker marker `document.querySelector('#franchise-timeline-resume')?.dataset.feVersion` should also report `0.8.9.37`. If an older marker remains, verify the installed DLL, restart Jellyfin and hard-refresh. See [previous upgrade notes](Jellyfin-Franchise-Explorer/docs/UPGRADE_V08917.md).

**Homepage progress bars:** The **Continue Your Franchises** card displays the current movie or episode's playback progress first, then the number of episodes completed in the current configured TV range (only if that range contains multiple episodes), followed by overall chronological progress. Adjacent ranges from the same TV show are counted separately. These counters reflect Franchise Explorer timeline state, not unrelated Jellyfin watched records.

### New in v0.8.9.19 — Import into groups and browse rows

- **Choose where collection members go:** **Existing Jellyfin collection → Import members into group** offers the current franchise and its subgroups. Under **Manage imported virtual references**, each title has an **Assign to group** selector and a list of browse rows already using that exact reference. Expand **Show in browse rows** to assign or unassign it directly. Titles independently added through row search are labeled separately. Assigning to a subgroup alone does not add it to a custom browse row; tick a row to avoid the Unassigned shelf. All changes require **Save plugin configuration**; Jellyfin files never move.

### Retained from v0.8.9.16 — Languages and cleanup

- **Localized Jellyfin Home:** Franchises can now be inserted into the My Media library row without relying on the English heading. German home-screen labels and the Collections tile are handled, and the resume card uses the tile as a language-independent anchor. Confirm behavior on your particular Jellyfin Web client after updating.
- **Subtitles:** Franchise playback uses Jellyfin's usual subtitle selection by default. To request a preferred starting track, turn on **Override Jellyfin subtitles** in **Dashboard → Plugins → Franchise Explorer → Playback & Home preferences**. Choose a language or keep **Use Jellyfin preference** to inherit the signed-in user's preferred language. The override is saved for the Jellyfin account across devices. You can still change tracks in the player during playback.
- **Remove leftover imported links:** The **Unassigned Movies & TV Shows** section is generated when links haven't been assigned to custom browse rows. Disconnecting a collection does not erase links imported earlier. In the selected franchise's editor, use **Manage imported virtual references → Remove unassigned references**, confirm, then **Save plugin configuration**. You can expand the list for individual removals. No original media or collections are touched.

See [previous upgrade notes](Jellyfin-Franchise-Explorer/docs/UPGRADE_V08917.md) for the deployment checklist and known client limits.

**v0.8.9.18 direct playback:** Click the poster or **Resume Watch Order** on Jellyfin Home to play the current movie/episode at its saved position **without opening the Franchises browser or the chronological list**. Once an episode finishes and verified chronology advances, the next item is scheduled through the Home player bridge; no Details-page route is used. If Jellyfin cannot start its player, a temporary error appears without falsely advancing history. The three-dot **Details** action is the only intended navigation to the item's Details page. The Continue card prefers the same Primary poster artwork at every screen orientation.

**Using a GitHub download instead?** See [Releases](https://github.com/Gost1o1/Jellyfin-Franchise-Explorer/releases) for compiled plugin packages when a release is published. **Do not install GitHub's “Source code” ZIP as a Jellyfin plugin.** The Actions **Preview — Test Builds** link is for development artifacts, not a verified stable release.

**v0.8.9.18 playback update:** Clicking a playable movie or episode in the Franchises browser transfers a short-lived play request to Jellyfin Web's Home view. The **Restart current viewing** shortcut explicitly uses **Play from 0:00**, not Jellyfin's independently remembered **Resume** position. If a Jellyfin Web client cannot play directly, it reports the problem on Home instead of automatically opening Details. The reset prompt is a centered in-page dialog, not a browser-native confirmation.

**v0.8.9.18 Home navigation:** The Continue Your Franchises card's three-dot menu includes **Details** for the current playable title. Franchise playback remembers the same-tab page you came from: when Jellyfin returns to that title's Details after closing the player, the Web bridge returns you to the original Home or Franchises browser page. This only applies to franchise-started playback and does not hijack an intentionally opened Details page. The enabled hide setting now covers the franchise's entire saved chronological queue rather than just its current entry.

**v0.8.9.18 notification update:** Playback errors and other temporary failure messages now disappear automatically after roughly 6–8 seconds. These errors are also reported to Jellyfin's normal server log as `Franchise Explorer client notification`, when an authenticated connection is available. The browser console remains the fallback if reporting fails. This only changes notification display and diagnostics; failed playback still does **not** advance chronological history. Persistent editing state and loading information are not automatically dismissed. To view the server log, open Jellyfin Dashboard → Logs and search for `Franchise Explorer client notification`.

**v0.8.9.19 Android Integrated Player candidate fix:** On Android with the Integrated Player enabled, chronological playback now uses Jellyfin Android's ExoPlayer bridge to launch the next movie or episode. After returning from the native player, the Home script can recover the session from the server's playback record, but only if the session belongs to that same Android device. Android's repeating handoff warnings are suppressed on screen after the first notice while still being logged. The desktop/Web Player card-click and playback verification paths are unchanged. Offline simulated tests pass; **real Android Integrated Player autoplay still needs testing** before declaring the fix confirmed.

### New in v0.8.9.22 — Android Integrated Player chronological queue

- **Android-only autoplay handoff:** The native Android player now receives the remaining chronological movie and episode IDs as **one native playback queue**, starting at the selected title. In v0.8.9.19 it received only the first ID, so the native player closed and sent Android back to Jellyfin Home at the end of that movie. This change does not alter the desktop Jellyfin Web playback path or native Jellyfin watched records.
- **Required Jellyfin user preference:** On the Jellyfin account used by Android, enable **Play next episode automatically** / **Enable next episode autoplay** in Jellyfin's Playback preferences. The official Android Integrated Player only advances its native queue when that preference is enabled. Without it, the Android player exits after the current item even with a valid queue.
- **Safety:** **Watch only** launches just the selected video; it never chains the tracked chronology. A missing or inconsistent queue launches only the selected video rather than guessing the next item. The server continues to record timeline completions from actual Jellyfin playback events, not from a guessed UI transition.
- **Verification status:** This version has offline regression tests for mixed movies and episodes, resuming halfway through a queue, one-off playback, and desktop isolation. A physical Android Integrated Player test is still required before marking autoplay verified.

**Developer note:** Pushing updated source files or passing GitHub Actions does **not** update the plugin already installed on your Jellyfin server. Publish and install the compiled release (or explicitly deploy a compatible test DLL), restart Jellyfin, then refresh the browser. A newer source version may not appear in the Jellyfin catalog until that version is actually released and added to the repository manifest.

## Example setup: Marvel Cinematic Universe

The screenshots below show an **example configuration**, not franchises or media included with the plugin. They use an existing Jellyfin library with artwork already available. Your titles, posters, phases, and watch order will depend on the media and groups you add.

For explanations of **all** available settings and controls, see [How to use Franchise Explorer](docs/USER_GUIDE.md).

### 1. Create a franchise and organize its groups

Open **Dashboard → Plugins → Franchise Explorer**. Create a top-level franchise (for example, **Marvel Cinematic Universe**), then add subgroups for its phases. Select a group to set its name, description, order, artwork, and optional **Browse rows**. Use the rows to decide how subgroups, collections, and watch-order entries appear to viewers. Changes to these virtual groups do not move your Jellyfin media files.

![Current Franchise Explorer editor showing the Marvel Cinematic Universe virtual hierarchy and configurable browse rows](docs/screenshots/user-guide/10-group-editor.png)

### 2. Open the Franchises browser

Select **Open Franchises browser** from the editor, or open **Franchises** from Jellyfin Web's **My Media** row. The top level displays franchise posters directly, with no redundant introductory banner or duplicate "Groups and subgroups" heading. Franchise cards show separate counts for distinct TV shows and movies; entering a franchise defaults to **Your order** while still allowing A–Z sorting. Click the top-left **F logo / Franchise Explorer title** at any level to return to **Your franchises**. The playback and native home-row visibility checkboxes live in **Dashboard → Plugins → Franchise Explorer** under **Playback & Home preferences**, rather than on the browsing page.

![Franchises My Media tile with the Open Franchises and Franchise Explorer Settings menu](docs/screenshots/user-guide/07-my-media-tile-menu.png)

### 3. Configure a franchise's phases and collections

Select **Marvel Cinematic Universe** in the editor and configure separate **Phases** and **Collections** browse rows. Expand each row to choose the linked phase subgroups or existing Jellyfin collections and arrange their display order. These are references to your existing media and virtual groups, not duplicate Jellyfin libraries.

![Expanded Phases browse row containing Phase One through Phase Six](docs/screenshots/user-guide/15-phases-expanded.png)

![Expanded Collections browse row showing linked native Jellyfin collections](docs/screenshots/user-guide/18-collections-expanded.png)

### 4. Arrange and play a chronological watch order

Add movies, shows, seasons, or episode ranges to a chronological row in the editor. In the browser, scroll to **Chronological Order** to review the sequence, track progress, or choose **Play chronological order**. The progress indicators show Franchise Explorer's watch-order state; they are not a replacement for Jellyfin's native watched status. Playback and automatic handoff between items remain experimental.

![Expanded Chronological Order editor with Marvel films and Agent Carter season ranges](docs/screenshots/user-guide/14-chronological-items.png)

### 5. Resume from the Jellyfin homepage

With **JavaScript Injector** and the registered Franchise Explorer script enabled, Jellyfin Web shows a **Franchises** tile under **My Media** and a **Continue Your Franchises** card for a started watch order. The card shows the current title, next episode, completion progress, and **Resume Watch Order**. This example also shows the hide-active-title setting **on**, so **Agent Carter** remains in the franchise resume card but is absent from the regular **Continue Watching** and **Next Up** rows. Other, unrelated titles remain visible.

![Jellyfin homepage showing the Franchises tile and a Captain America resume card for the Marvel Cinematic Universe](docs/screenshots/user-guide/01-jellyfin-home.png)

README feature screenshots come from the recent user-supplied images, stored in [`docs/screenshots/user-guide/`](docs/screenshots/user-guide/).

## What it does

- Build virtual franchise hierarchies, such as Marvel phases or Star Wars eras.
- Arrange collections, movies, shows, seasons, and episode ranges into custom horizontal watch-order rows.
- Reuse Jellyfin artwork or apply plugin-specific poster, backdrop, logo, and banner overrides.
- Track per-user progress in an experimental chronological player, with resume options and watched indicators.
- Add an optional **Franchises** entry to Jellyfin Web's **My Media** section.
- Resume different franchise watch orders from persistent homepage cards showing the next title, artwork, and individual progress (on supported Jellyfin Web installations).
- Show the current **movie/series poster** on the Continue Your Franchises card in **portrait and landscape**, with blurred background fill where needed, instead of swapping to separate wide artwork.
- Optionally hide the active watch-order show/movie from **Continue Watching** and **Next Up** while keeping it in **Continue Your Franchises** (Jellyfin Web only).
- Reveal the My Media Franchises tile options on **desktop hover or keyboard focus**; leave them visible for touch input.
- Open Franchise Explorer's administrator settings from the My Media Franchises tile or the browser header.

**Your existing movies, shows, files, and native Jellyfin Collections remain in place.** Normal franchise browsing does not rename, move, or duplicate library media. Plugin watch-order progress is separate from Jellyfin's native watched state.

## Need help?

- [Step-by-step setup and complete settings reference](docs/USER_GUIDE.md)
- [Report a bug or request a feature](https://github.com/Gost1o1/Jellyfin-Franchise-Explorer/issues)
- [Source code and developer notes](Jellyfin-Franchise-Explorer/)
- [Development history](Jellyfin-Franchise-Explorer/CHANGELOG.md)
- [Build and browser tests](https://github.com/Gost1o1/Jellyfin-Franchise-Explorer/actions/workflows/build.yml)
- [Visit Gost1o1.pro](https://www.Gost1o1.pro)

## License and credits

[**Personal and Noncommercial Use License (Draft) v0.1**](LICENSE). This is a custom source-available license, **not an OSI-approved open-source license**. Commercial use requires separate written permission; third-party software and artwork retain their own terms.

Created by **Quinton Burgess (Gost1o1)**, with development assistance from **ChatGPT (OpenAI GPT-6)**. Project direction, configuration, and hands-on Jellyfin testing are by Gost1o1. Testing on one server is not a compatibility guarantee.

> [!CAUTION]
> **UNFINISHED PROJECT — USE WITH CAUTION.** Make backups and test new versions with a short timeline before relying on playback automation.
