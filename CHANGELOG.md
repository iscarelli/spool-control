# Changelog

Versioning follows [SemVer](https://semver.org/): **MAJOR.MINOR.PATCH**

| Digit | When to bump |
|---|---|
| **MAJOR** | Breaking change — incompatible schema change, route removal, deploy restructuring |
| **MINOR** | New backward-compatible feature — new route, new report, new integration |
| **PATCH** | Bug fix, visual tweak, copy improvement, dependency update |

---

## [1.42.1] — 2026-12-27

- Changed: the help is now organized like a wiki. The "Help" page is an index of every question, grouped by topic, and each topic opens on its own short page with a list of its questions, related links and previous/next topic (on a computer, also a menu of topics on the side). The search box looks through the questions and answers of all topics. The "?" buttons go straight to the matching question, and old links to the help still work.

## [1.42.0] — 2026-12-27

- New: help inside the app. A "?" button at the top, next to the QR icon (always visible, on phones too), and "Help" in the menu under your name open a page written for someone new to the app and to 3D printing: first steps, weighing, labels, stock, common problems, a glossary and, for administrators, a short admin part. It has a search box.
- New: a "?" next to the fields that are not obvious (spool, filament, weighing, empty spool, settings, integrations, users, notifications) opens a short explanation on the same page. Some of the text that was always shown under a field moved into it. The weighing screens, the label queue and the QR scanner also link to the matching part of the help.
- New: a yellow warning on the spool form and on the weighing screens when there is no empty spool weight, because the plastic would then be counted as filament. It does not stop you from saving, and nothing in the calculation changed.
- Changed names on screen: "Threshold" is now "Limit" (reaching either limit, grams or percentage, is enough); "Net" is now "Filament (g)" or "Total filament"; "Nominal weight" is now "Filament weight when new"; "Effective tare" and "Spool tare" are now "Empty spool weight"; the menu item is "Empty spools"; "Custom / unknown tare" is "Not listed (enter weight)"; "Save Weighing" is "Save weight"; "Spools near end" is "Spools running low"; the user roles show as "Read only" and "Administrator".
- Changed: the English and Spanish texts read as written for native speakers. Spanish now addresses you informally everywhere and uses "bobina" for a spool with filament and "carrete" for the empty one.
- Fixed: a few texts on the brands page and in the label queue were not translated.
- Fixed: in the light theme the text of the colored notices (yellow, blue, green, red) was too pale to read.
- Fixed: between 1200 and 1400 pixels wide, the top menu fits on one line again. Between 992 and 1400 pixels the search box is narrower, and between 1200 and 1280 the menu has no icons, to make room for the new button.
- Changed: Settings no longer has a printer model list with a single option; it says that the printer is recognized when it connects and lists the accepted models.

## [1.41.4] — 2026-12-27

- Updated: Niimbot printing driver updated from v2.6.0 to v2.7.0. If a printer reports that it received fewer rows than the label has, the print is now reported as unconfirmed instead of success. On the D11_H, multi-label prints are sent faster and without pauses.
- The new D110_M in that release is not offered: it has only been identified, never printed, so it is still refused like any unsupported printer. The printer and label size lists are unchanged.
- Updated: built-in filament database (SpoolmanDB) refreshed, from 5344 filaments by 67 brands to 7708 by 92. Spools and filaments you already have are not touched.

## [1.41.3] — 2026-12-27

- Security: pyasn1 is now required at 0.6.5 or newer. Version 0.6.4, which a server could still have installed, has four high-severity denial-of-service vulnerabilities (CVE-2026-119194 to CVE-2026-119197), reachable during passkey registration by a signed-in user.
- Security: all indirect dependencies now have a minimum version too, so their fixes reach installed servers on update, and these minimums are checked for known vulnerabilities every week.
- Fixed: on Python 3.10 (Ubuntu 22.04) the dependencies of 1.41.2 could not be installed, so the update stopped and kept the previous version running. It now installs, but with Pillow 12.3.0 and ReportLab 5.1.0: the Pillow security fixes announced in 1.41.2 need Python 3.11 or newer.
- Updated: minimum versions of webauthn (3.1.0), reportlab (5.2.0), qrcode (8.3.1) and, for development, pypdf (7.4.2).

## [1.41.2] — 2026-12-13

- Security: Pillow is now required at 13.0.0 or newer. Version 12.3.0 had 42 published vulnerabilities fixed in 13. The update does not upgrade packages that are already installed, so raising the minimum is what makes servers pick up the fix.
- Security: brand logos (fetched from the internet or uploaded) are now accepted only as PNG, JPEG, WEBP or ICO images and checked before being saved; labels also only open logos in those formats. Anything else is skipped, and a fetch tries the next source.
- Security: the "back to previous page" redirects (language switch, demo-mode block, expired-session error) now go back only to a page of this same site. A link from another site can no longer bounce you to it through them.
- Updated: Niimbot printing driver and printer list updated from v1.3.4 to v2.6.0. A print the printer never confirmed is now reported as an error instead of success. More printers and label sizes are offered (D11_H, D110, B2 Pro, N1, and several smaller sizes), and the B1 Pro 50 x 30 label is now 576 px wide (was 584), as reported by the printer itself.
- Updated: Bootstrap 5.3.3 to 5.3.9 and Bootstrap Icons 1.11.3 to 1.13.2 (every icon the app uses is still present).
- Updated: minimum versions of webauthn (3.0.1), gunicorn (27.0.1), reportlab (5.1.3) and pyotp (2.12.5).

## [1.41.1] — 2026-11-10

- Fixed: by mistake, in 1.41.0 the "Finish spool" button was left out of the QR scanner (it only appeared on the spool page). It now appears in the scanner result, with the confirmation showing what will be written off (remaining grams and % of nominal, or "never weighed"), without leaving the scanner. The button on the spool page from 1.41.0 stays.

## [1.41.0] — 2026-11-10

- New: finish a spool straight from its page, which is where scanning the spool's QR label takes you. "Finish spool" opens a confirmation that shows what will happen before anything changes: the filament still on record that will be written off (grams and % of nominal, or "never weighed" when there is no weighing), that the spool leaves the active list and can no longer be weighed, and whether it is in the label print queue. After confirming you stay on the spool's page, now marked "Finished". Finishing from the spool list and the edit form works as before.

## [1.40.0] — 2026-10-29

- New: SpoolmanScale integration. Spool Control now answers the Spoolman-compatible `/api/v1` API that the SpoolmanScale scale uses, so the scale can read your spools, send weighings and register new spools (including picking a filament from the built-in filament database). On the scale choose the Spoolman backend, set this server's URL as the base URL and paste the key from Admin > Integrations > SpoolmanScale. Details in `docs/spoolmanscale.md`.
- Weighings from the scale are stored like any other (recorded by "SpoolmanScale"). A spool that was never weighed is never reported with an invented remaining weight.
- Empty-spool weight can now also be set per maker and per filament (through the API, which is what the scale uses; there is no screen for it yet). The tare used everywhere is: this spool's own, then its spool model, then the filament's, then the maker's, else 0. Existing spools are unaffected unless one of the new values is filled in.
- Filaments gain optional article number, external id, density, spool weight, and nozzle and bed temperature fields; spools remember when they were last used. Nothing to do on update: the database upgrades itself.

## [1.39.28] — 2026-10-24

- Fixed: on phones, the theme, language, account and log-out buttons in the open menu now sit together in one row under the search box instead of each on its own line. Desktop is unchanged.

## [1.39.27] — 2026-10-24

- You are now told when a filament is down to its last spool. Finishing a spool shows a warning banner: "Only 1 spool of X left." or "That was the last spool of X. Out of stock." The spool page and the QR scanner result also warn "This is the last spool of X." while a spool is the only active one of its filament.
- New optional push alert, "When a filament runs out (no spool left)", switchable per user under Account > Notifications (off by default). The existing "only one spool left" alert is unchanged.
- Fixed: on phones, the account and language menus opened at the far right edge of the screen instead of under their buttons. They now open under the button below the large-screen breakpoint; on desktop they stay right-aligned.

## [1.39.26] — 2026-10-24

- The QR scanner now keeps everything on one page: the scan result and the weighing happen inside the scanner, and the camera is opened once per page. On iPhone this stops the camera permission prompt that used to come back at every weighing. If the camera is not available, you can type the spool number instead.
- New Web Push notifications page under Account > Notifications. Each device turns notifications on for itself, there is a test button, and a check of the device's camera and notification permissions with the steps to fix a blocked one. On iPhone, notifications only work once the app is added to the Home Screen (iOS 16.4 or later). This release adds the `pywebpush` dependency. The push keys are generated automatically on first use and are not part of the backup, so after restoring a backup on a new installation each user turns notifications on again.
- Three optional alerts, switchable per user on that page: "Spool running out" when a weighing takes a spool below a weight you choose (once per crossing; it re-arms if a later weighing goes back above), "Last spool" when finishing a spool leaves a single active spool of that filament, and a weighing reminder every N days (sent between 09:00 and 21:00, only to users who can weigh, and only when some spool has gone unweighed for longer than N days). Nothing is sent in demo mode.

## [1.39.25] — 2026-10-24

- The iPhone home-screen app now keeps its camera permission instead of asking again on every scan or after the screen locks. The app registers a minimal service worker (no offline caching), so iOS treats it as an installed app. To benefit, remove the app from the Home Screen once and add it again.
- Users who have two-step verification turned on can now add a passkey (Face ID, Touch ID or the device unlock) under Account > Two-step verification, and confirm their login with it instead of typing the authenticator code. The password is still required first, and authenticator and recovery codes keep working as an alternative. Turning two-step verification off also removes the account's passkeys. Passkeys are tied to the site's address, so they only work on the domain where they were created. This release adds the `webauthn` Python dependency.

## [1.39.24] — 2026-10-14

- The "Spools near the end" card on the dashboard and the matching report now show each spool's color, so two spools of the same material, brand and family can be told apart.

## [1.39.23] — 2026-10-13

- Pages left open, or restored from the phone's tab history, now refresh themselves after a server update instead of showing an outdated version. If you are in the middle of editing a form, a "New version available" banner with a Reload button appears instead. The installed app (home-screen icon) also gets a reload button in the top bar, since it has no address bar or pull-to-refresh.

## [1.39.22] — 2026-10-13

- The dashboard summary cards fit on one row again on wide screens (the fifth card, with the add buttons, had wrapped onto its own line). The yellow warning cards and the yellow table headers on the dashboard (low stock, spools near the end) now use dark text, so they are readable in the dark theme.

## [1.39.21] — 2026-10-13

- The weighing page now has a Save button right next to the weight field, so on a phone you no longer have to scroll down to save. The numeric keypad opens for the weight field.

## [1.39.20] — 2026-10-13

- A QR scan button in the top bar now scans spool labels inside the app and opens the spool page or its weighing page in the same tab, instead of the camera app opening a new browser tab per scan. The target (spool page or weighing) is a per-device setting. Works on Android and iPhone (camera needs HTTPS).

## [1.39.19] — 2026-10-13

### Fixed
- Long color names on labels are no longer cut off with "…". They now wrap onto a second line and, if still too long (for example a single long word like "Transparent"), shrink slightly to fit. Applies to both PDF and Niimbot labels, and never overlaps the storage location.

## [1.39.18] — 2026-10-13

### Fixed
- The Weigh button on the spool list opens the weighing dialog again. It had stopped responding because the browser's security policy blocks inline click handlers.
- The Print button in all six reports works again.
- The weight field now has focus when the weighing dialog opens, so you can type right away.
- Clicking an action button or the empty space of the actions cell in the spool and filament lists no longer also opens the row.

## [1.39.17] — 2026-10-13

### Added
- **Finish a spool from its detail page.** A new Finish button (with confirmation) sits next to Edit. The page stays open afterwards and shows the Finished badge, instead of jumping back to the list.

## [1.39.16] — 2026-10-13

### Changed
- **Low Stock is now per filament.** A filament is flagged only when all its active spools together hold less than the new limit (default 1000 g, Admin → Settings). One nearly-empty spool no longer raises the alert while full spools of the same filament are on the shelf. Never-weighed spools count as new and full.
- The old per-spool list is now called **Spools near end**, with its own dashboard card, table and report. It still uses the existing weight and percentage thresholds.
- The dashboard shows both cards and both tables, and the Reports menu has both reports.
- API: `/api/summary` gains a `low_stock_filaments` key (count, threshold and items). `low_stock` in the summary and `/api/low-stock` are unchanged and keep the per-spool meaning.

## [1.39.15] — 2026-09-28

### Fixed
- The scale icon is larger and bolder, matching the other action icons (view, print, edit, copy, delete) in the spool list.

### Changed
- In the grouped spool list, the Qty column now sits right after the ID column.

## [1.39.14] — 2026-09-28

### Changed

- New scale icon (a kitchen scale with a dial) everywhere the weigh button appears.
- Spool list: the "View" text buttons are now an eye icon, on both single rows and group rows.
- Spool list, grouped mode: a sortable "Qty" column shows how many spools each row stands for (N for a group, 1 for a single spool). Sorting by ID now uses each group's first spool instead of putting all groups first.

## [1.39.13] — 2026-09-28

### Changed

- Spool list, grouped mode: a group row now has the same action buttons as a normal row, so the columns line up. View opens the filament, the queue button adds or removes every spool in the group, Add more of the same copies from the group's first spool, and Finish (with confirmation) finishes all of them. Weigh, Edit and Delete are disabled with a hint to expand the group. Clicking a button no longer expands or collapses the group.

## [1.39.12] — 2026-09-28

### Added

- Spool list: an "Group" toggle collapses never-weighed spools of the same filament into one row with an "N×" count; click (or Enter/Space) expands it to the individual spools. Weighed spools stay one row each. The choice is remembered per session.

## [1.39.11] — 2026-09-28

### Fixed

- Color squares (lists, search, label queue, inventory, spool form) now have an outline that contrasts with the background in both themes, so a black filament no longer disappears on the dark theme.

## [1.39.10] — 2026-09-28

### Fixed

- The stock summary at the end of the inventory report now follows the selected sort, like the tiles above it, instead of always listing the biggest stock first. In the per-roll view, which summarizes by material only, sorting by color falls back to material order.

## [1.39.9] — 2026-09-28

- The inventory report now ends with a stock summary: the total filament in stock (kg) and the number of spools, plus a table breaking it down by material (per-roll view) or by the groups of the current view (brand, material, family and color; or material and color across brands), biggest stock first, with each row's share of the total. It follows the current view and search, and unweighed rolls count at their nominal weight. The two stock sort options are now called "Sort: lowest stock first" and "Sort: highest stock first".

## [1.39.8] — 2026-09-28

- The inventory report now shows each roll's color name on every tile (the name you gave the filament, or the basic color family when there is none), in the search text and in the detail dialogs. There is a new view, "Group by material and color", that merges the same material and color across brands into one tile (for example all black PETG), listing the brands and the total remaining. A new sort selector orders the inventory by material and brand, color, least or most remaining, number of rolls (grouped views) or newest first; the choice is kept together with the view and the search.

## [1.39.7] — 2026-09-28

- Filaments can now have a second color (dual-color silk, e.g. "Black Green"). Tick "Two colors" on the filament form and pick the second color; the swatch shows a diagonal two-color split and the remaining-stock donut shows both colors everywhere (lists, details, search, label queue, inventory and its modal). Single-color filaments look exactly as before, and existing databases upgrade automatically. Printed labels still use the main color.

## [1.39.6] — 2026-09-28

### Added
- **Grouped inventory view.** The inventory report has a new selector next to the
  search box: "Each spool" (unchanged, the default) or "Group by brand, material and
  color". Grouped view shows one tile per brand/material/family/color with a count badge
  (e.g. 5×), the combined remaining percentage and weight (unweighed spools count as
  full), and the header shows groups and spools totals. Click a tile to list its spools
  with links, remaining weight and location. Search works in both views.

### Fixed
- **Black spools no longer vanish on the dark theme.** Every spool donut now has a thin
  outline on its outer and inner edges (black in the light theme, white in the dark one).

## [1.39.5] — 2026-09-28

### Added
- **"Add more like this" for spools.** After buying more of a filament you already
  have, a new button on the spool page (and a small copy icon on each row of the spool
  list) opens the New Spool form pre-filled with that spool's filament, empty-spool
  model or custom tare, nominal weight, location and price. Notes, weigh-ins and the
  status are not copied and the purchase date stays today. Type how many you bought in
  Quantity; after saving, the app still asks whether to add the new spools to the
  label print queue.

## [1.39.4] — 2026-09-28

### Fixed
- **The public demo now also blocks brand logo upload/fetch, manual system update
  and manual catalog refresh** — closing the gap where a visitor could write files
  that survived the daily reset, trigger a fetch from a domain of their choosing,
  or kick off a real update/catalog refresh. The daily automatic catalog refresh
  is unaffected. Creating a new brand with a domain also skipped the logo fetch in
  demo now (only the DB row is written, same as before); adding/deleting a brand
  without a logo fetch stays unchanged.
- **Disabled controls now show as disabled, with a short note, instead of only
  failing after Save/click.** Applies to Settings, brand logo upload/fetch, the
  system-update and catalog-refresh buttons, backup config/restore and
  integration regenerate/toggle.

## [1.39.3] — 2026-09-28

### Fixed
- **The catalog panel on Admin → Update now shows the last refresh, marked (auto)
  when it was the daily automatic one.** The row used to read "Last automatic
  refresh" but also changed after pressing the manual "Refresh catalog now"
  button, which made the label misleading. It's now "Last update", with an
  "(auto)" suffix only when the daily job produced it; a manual refresh shows
  the plain timestamp.

## [1.39.2] — 2026-09-27

### Added
- **The filament catalog (SpoolmanDB) now refreshes itself.** The vendored snapshot
  behind "Import from catalog" was fetched in June and had fallen behind — it's
  refreshed now (67 brands, up from 53) — and the server keeps it current going
  forward: a daily automatic refresh (piggybacking on the existing backup schedule)
  and a manual "Refresh catalog now" button on the Admin → Update page. If a refresh
  ever fails (no network, upstream down), the app quietly keeps using the last good
  snapshot — the catalog never goes empty because of a failed update.
- **Clear and translucent filaments are no longer shown as plain white.** A new
  "Transparent / translucent" checkbox on the filament form (also pre-filled when
  importing from the SpoolmanDB catalog) marks a filament as see-through; every
  color swatch and stock ring across the app then shows it with a transparency
  (checkerboard) pattern instead of a solid color, so a clear PETG no longer looks
  identical to White.
- **Printed labels (PDF and Niimbot) now say when a spool is translucent.** A small
  "Translucent" line appears under the color name — or on its own if the filament
  has no color name — without shrinking the color name itself. Nothing prints if
  the color name already says it (e.g. "Transparent Blue").

## [1.39.1] — 2026-08-07

### Fixed
- **The empty-value labels in the reports now show up translated.** Anyone using the
  system in English or Spanish saw `(sem marca)`, `(sem material)` and `(sem local)` in
  Portuguese in the middle of the screen — they are now `(no brand)` / `(no material)` /
  `(no location)` and `(sin marca)` / `(sin material)` / `(sin ubicación)`. Affects the
  "Consumption History" and "Stock by Location" reports.
- **`GET /api/stock` no longer returns a display label.** A spool with no location now
  comes back with a blank `location` instead of the text `(sem local)`: the API is read
  by machines (Home Assistant), and Portuguese interface text has no place in it.

## [1.39.0] — 2026-08-07

### Added
- **New "Consumption History" report** (Reports menu), which answers two
  questions the system could not answer: *how many spools have we already used up* and
  *how much filament went out per month*. The screen shows the total of finished spools,
  the total consumed in kilos, the period covered, a month-by-month table and the
  breakdowns by material and by brand. You can see the last 12 months or the whole history.
- **A finished spool now stores the date.** Until now, finishing a spool only took it out
  of the active list and the "when" was lost — there was a total, never a history. As of
  this version the date is recorded at the moment the spool is finished.

### Limitations stated on the screen itself
- **Spools finished before this version have no recorded date**, so the system
  estimates it from the last weighing of each one. Those dates appear marked with **≈**:
  they are a lower bound (the spool ran out at some point from there on), not the real
  date. A finished spool that was never weighed does not get an invented date — it is
  counted separately, in the "No date" row.
- **The total in kilos only sees spools that were weighed**, because consumption is
  measured by the difference between two weighings of the same spool. A spool that was
  never weighed shows up in the spool count and adds nothing to the kilos.

## [1.38.7] — 2026-08-07

### Fixed
- **After updating, the new feature did not show up until the browser cache was cleared.**
  The browser kept using the JavaScript and the CSS of the previous version, which it
  had already stored — the screen opened with the old behaviour and nothing indicated
  that something was out of date. Anyone testing a freshly published change concluded,
  rightly, that it had not worked. Now every stylesheet, script, icon and logo file
  carries an identifier derived from its own content: as soon as the file
  changes, the browser is forced to download the new version — and while it does not
  change, it keeps using what it already has (pages still open fast). Nothing needs to
  be done: no Ctrl+F5, no cache clearing, no incognito tab.

## [1.38.6] — 2026-08-07

### Fixed
- **"Finish Spool" did not finish anything.** On the spool edit screen, the button
  showed the message "Spool updated" and the spool stayed active — it saved the
  edit instead of finishing. The confirmation "Mark spool as finished?"
  never appeared either. Cause: the finish form was written **inside**
  the edit form, and HTML does not allow a nested form — the browser
  discards the inner one and the button starts belonging to the outer one. Finishing from
  the spool **list** always worked; only the edit screen was affected.
- **"Remove" on a filament saved instead of removing.** The same defect hit the
  removal button (visible only to admins) on the filament edit screen, also
  without asking for confirmation.

## [1.38.5] — 2026-08-04

### Added
- **Admin → About page.** New screen at `/admin/about` with the installed version, the
  purpose of the system, a link to the source code on GitHub and the support
  e-mail. The project now **formally declares the MIT license** with a
  `LICENSE` file at the root of the repository — before, the repository was public
  but carried no license file at all.

## [1.38.4] — 2026-07-28

### Added
- **"See what's new" even when already up to date.** The Updates screen showed the
  release notes only while there was a pending update — anyone already on the
  latest version saw just "System up to date", with no way to reread what
  changed in it. Now, when up to date, a link shows the notes of the installed
  version itself (or, if they cannot be loaded, leads to the releases page on
  GitHub).

## [1.38.3] — 2026-07-28

### Changed
- **Warning when the history of new features could not be loaded in full.**
  The Updates screen shows the notes of ALL versions between the installed one and the
  most recent; if GitHub is unavailable and the card falls back to the note of only the
  last release, a discreet warning now appears saying that the history may
  be incomplete, with a link to see everything on GitHub. No warning when the
  update is just one patch ahead (there the last note is already the whole story).

## [1.38.2] — 2026-07-10

### Security
- **Sanitizes `color_hex` on output (anti CSS injection).** The filament color is a
  free-text field and went straight into `style="…background:…"` and into the SVG `stroke`.
  Jinja's autoescape prevents breaking out of the attribute, but does not prevent injecting
  CSS properties inside it. A new `hexcolor` filter only lets a valid `#RGB`/`#RRGGBB`
  through (otherwise it uses a neutral one), applied to every color swatch and donut
  (spool and filament list/detail, search, label queue, inventory). Low severity
  (only someone with write access sets the color; the CSP already blocks external
  loading), but it is the correct fix at the output layer.

## [1.38.1] — 2026-07-10

### Changed
- **"Color" column in the filament list too.** Color swatch + name (the one entered
  or the bucket derived from the hex value), as already existed in the spool list.

## [1.38.0] — 2026-07-10

### Added
- **When registering a filament, it asks whether you want to create a spool.** After
  saving a new filament, the detail screen opens a modal offering to register a spool of
  that filament right away (leads to "New Spool" with the filament already selected).
- **"Color" column in the spool list.** Each row shows a swatch of the color + the
  name (entered on the filament or, failing that, the bucket derived from the hex value).

### Changed
- **The purchase date now comes pre-filled with today's date** when registering a spool
  (editable). Applies both to the manual registration and to coming from the flow above.
  When editing an existing spool nothing changes.
- **"See what's new" now shows the accumulated history.** Anyone several versions
  behind sees all the news between the installed version and the latest (not just the
  last release). Source: the `CHANGELOG.md` at the most recent tag (via
  `raw.githubusercontent`, without the API's 60/h limit); if the fetch fails, it falls
  back to the notes of the last release.

## [1.37.0] — 2026-07-10

### Added
- **Delete spool (permanent) from the list.** Every row of the spool list gained a
  definitive deletion button (trash can, red). Unlike "Finish" (which
  only marks `active=0` and keeps the history), deletion erases the spool and its whole
  weighing history from the database — irreversible, with confirmation. It is **restricted
  to admins** (`/spools/<id>/delete`, `admin_required`); the button only shows up for admins.
- **Finish straight from the list.** The "Finish" button (which only existed on the edit
  screen) is now also on every row of the list, for anyone with write
  permission.
- **Register several identical spools at once.** The "New Spool" screen gained a
  **Quantity** field (1–50): it creates N identical spools with distinct IDs in a single
  submission. When registering 1, the flow is the usual one (goes to the detail and offers
  the queue). When registering several, it goes back to the list and offers to add **all N**
  to the print queue at once (one label/QR per spool), reusing `label_queue_add_all`.

## [1.36.2] — 2026-06-11

### Fixed
- **The "See what's new" card disappeared when the GitHub API failed (only the link was
  left).** The update page fetches the release notes through GitHub's REST API
  (`/releases/latest`), which is fail-open. On a one-off failure (rate limit of 60/h per
  IP — there is no token on the server — or timeout) `latest_release_notes()` returned `''`
  and the template fell back to the plain GitHub link instead of the expandable card. Now
  the fetch **reuses the last note obtained successfully** instead of zeroing it out (the
  card only turns into a link if we **never** managed to get notes) and the timeout went
  from 4s to 8s.

## [1.36.1] — 2026-06-11

Responsiveness on mobile. The base was already mobile-first (Bootstrap 5.3, collapsible
navbar, forms on a grid), but the **lists were wide tables** that scrolled
horizontally — bad to read on a phone — and some action/header bars
overflowed the screen. Markup/CSS only; the desktop does not change.

### Changed
- **Lists turn into stacked cards on mobile (≤576px).** Every item table
  (Spools, Filaments, Label Queue, Low Stock, reports by
  Material/Location, Weighing History, Empty Spools, Search, Users, Backups,
  plus the histories in the detail screens) now becomes one card per row with
  `label: value` — **no horizontal scrolling**. On the desktop it stays a table.
  Implemented with a single `@media (max-width:576px)` block over the `.sc-stack` class +
  `data-label` on the cells; the `<thead>` is hidden on mobile.
- **Toolbars and action bars wrap onto another line** (`flex-wrap`) on the
  list pages and on the spool detail, instead of squeezing/overflowing on narrow screens.
- **Login and 2FA cards** go from a fixed width (`360px`) to
  `max-width:360px` with a side margin, no longer sticking to the edges on
  320–375px screens.
- **Toasts and alerts** get `max-width:calc(100vw - 2rem)` so they do not overflow the
  viewport width on mobile.

## [1.36.0] — 2026-06-10

Security hardening driven by an external (black-box) test. Several
findings in the report were already covered by the code (per-IP login throttle,
generic error message, anti-SSRF and anti open-redirect guards); what follows are
the real gaps that were fixed, each one with an automated test.

### Security
- **Role-based access control on the write routes (RBAC).** The `viewer` role
  is labelled "read-only", but the inventory mutation routes
  (`/spools/new` and `/edit`/`/weigh`/`/deactivate`, `/weigh`, `/filaments/*`,
  `/spool-models/*`) were protected only by `@login_required` — a viewer
  could create/edit/delete/weigh. A new `@write_required` decorator enforces the
  role **on the server** (403 for a viewer, both the form GET and the POST). The write
  buttons also disappear from the UI for a viewer (`can_write`), as defence in depth.
- **Server-side session revocation (CWE-613).** Flask's session cookie is
  *stateless*: `logout` only erased the cookie from the browser, so a captured cookie
  stayed valid until it expired (up to ~30 days with "keep me signed in"); changing the
  password also did not drop old sessions. Each user now has a `session_token`
  in the database, revalidated on every authenticated request; **logout and a password
  change rotate the token**, immediately invalidating any old cookie (the password change
  drops the *other* sessions and keeps the current one). A password reset by an admin
  drops the target's session. Cookies from before this version drop once and the user
  logs in again.
- **The API key no longer travels in the DOM (CWE-200).** The Admin → Integrations page
  embedded the whole key in a `data-key` attribute (visible in *view-source*). Now
  the HTML only receives the masked version; the clear value is fetched **on demand**
  by an admin endpoint (`/admin/integrations/<int>/key`, `no-store` response) when
  clicking Reveal/Copy.
- **Routing exceptions no longer turn into 500s.** The `errorhandler(Exception)`
  captured `HTTPException` and turned it into a 500 — a GET on `/logout`
  (POST-only) or a POST on `/spool-models` (GET-only) returned 500 instead of 405.
  The handler now passes `HTTPException` through and there is a dedicated 405 page.
- **`/.well-known/security.txt`** (RFC 9116) with a responsible disclosure channel.

### Notes
- Low-severity findings from the report were assessed and kept as they are
  (version in the footer / sequential IDs — behind auth and mitigated by the RBAC;
  powerful admin routes already require `@admin_required`). Brute force: the per-IP
  throttle (10 failures / 15 min) already existed; *per-account lockout* was not added
  so as not to open a DoS against the well-known `admin` user — the opt-in 2FA is the
  strong control.

---

> **Entries below this line are in Brazilian Portuguese.** Release notes switched to
> English as of v1.36.0. Older entries are historical record and were deliberately left
> untranslated — retranslating them would risk altering what was actually recorded.

---

## [1.35.2] — 2026-06-10

### Changed
- **Rolo recém-cadastrado (ainda não pesado) passa a exibir o peso nominal como peso assumido** (cheio), em vez de mostrar "—" / "Não pesado ainda". O detalhe do rolo, a lista, o detalhe do filamento e o inventário agora mostram o nominal rotulado como `não pesado`, consistente com os relatórios e as roscas (que já o tratavam como cheio desde v1.35.0). Nenhuma pesagem é criada — o dado continua honesto (o histórico de pesagens segue vazio até a primeira pesagem real); só a exibição deixou de parecer "zerada".

## [1.35.1] — 2026-06-10

### Fixed
- **Modo demo não oferece mais "Trocar senha" e "Verificação em duas etapas".** O backend já bloqueava ambas (`@demo_blocked`), mas o menu do usuário ainda exibia os links — que viravam beco sem saída (clique → aviso → volta). No `DEMO_MODE` o menu agora mostra apenas o nome do usuário, sem ações de conta.

## [1.35.0] — 2026-06-10

### Added
- **Navegação anterior/próximo nas telas de detalhe.** No topo das páginas de detalhe de rolo (`/spools/<id>`) e de filamento (`/filaments/<id>`), ao lado do botão voltar, há agora dois botões para ir ao item anterior e ao próximo, seguindo a mesma ordem da listagem. Nas pontas o botão correspondente fica desabilitado (sem dar a volta). A navegação de rolos respeita o estado (ativos/finalizados) do rolo atual.

### Fixed
- **Rolo recém-cadastrado deixava de contar o peso nominal nos relatórios.** Um rolo ainda não pesado é tratado como cheio (= peso nominal) no resto do app, mas três relatórios o contavam como 0g: ele aparecia falsamente em "Estoque Baixo" (inclusive no card do dashboard) e zerava os totais por material/local. Os relatórios `por material`, `por local` e `estoque baixo` agora usam o fallback para o peso nominal, consistente com as demais telas.

## [1.34.0] — 2026-06-10

### Added
- **Dólar canadense (CAD) nas moedas.** Nova opção em Configurações (símbolo `C$`, formato `1,234.56`). Como o formato é orientado pelo registro de moedas, formatação e parsing de preços já funcionam sem mudanças adicionais.
- **Horário do backup automático configurável.** Em `/admin/backup` é possível escolher a hora local (00:00–23:00) em que o backup diário é gerado. A rotação continua sendo um arquivo por dia da semana — só muda o instante da gravação.

### Changed
- **Timer de backup agora acorda de hora em hora** (`OnCalendar=*-*-* *:00:00`); o `backup.py` decide se é a hora certa (setting `backup_hour`, default 03:00) e roda no máximo uma vez por dia, com catch-up se a máquina estava desligada na hora marcada e retry horário em caso de falha. Mantém o horário no app (não no systemd), evitando exigir root/`daemon-reload` para trocá-lo. Instalações existentes seguem em 03:00 por padrão.
- Deploy re-arma o `spool-backup.timer` (`systemctl restart`) após o `daemon-reload`, garantindo o re-cálculo do próximo disparo quando o agendamento muda. Nenhuma ação manual é necessária ao atualizar.

## [1.33.3] — 2026-06-10

### Fixed
- **Tara do modelo exibida no lugar do campo oculto.** Ao selecionar um modelo de carretel, o campo "Tara Personalizada" e seu rótulo são substituídos pelo rótulo "Tara do modelo" e o valor em gramas. Ao voltar para "Tara personalizada / desconhecida", o campo de entrada reaparece.
- Placeholder do campo tara personalizada corrigido para "Preencha com o peso do carretel".

## [1.33.2] — 2026-06-10

### Fixed
- **Campo Tara Personalizada oculto sem deslocar os campos adjacentes.** A v1.33.1 usava `display:none`, que removia o elemento do fluxo e reorganizava os outros campos. Corrigido para `visibility:hidden` — o espaço é preservado e o layout não muda.

## [1.33.1] — 2026-06-10

### Fixed
- **Campo Tara Personalizada some quando modelo de carretel está selecionado.** Antes o campo ficava visível mas desabilitado (difícil de perceber). Agora o campo e seu rótulo são ocultados completamente; voltam a aparecer ao selecionar "Tara personalizada / desconhecida".

## [1.33.0] — 2026-06-10

### Added
- **Campo Nome da Cor no filamento.** Texto livre (não obrigatório) para registrar o nome do fabricante ou como o usuário identifica a cor (ex: "Galaxy Black", "Silk Silver"). Usado na etiqueta impressa; se em branco, mantém o fallback automático via `classify_color()` — zero regressão para filamentos existentes.
- **Import do catálogo Spoolman preenche o Nome da Cor.** O campo `color` do catálogo (ex: "Almond", "Sky Blue") agora vai para "Nome da Cor" em vez de "Notas".
- **Configuração de moeda.** Nova opção em Configurações para escolher BRL (R$), USD ($) ou EUR (€), independente do idioma da interface. Símbolo e separadores decimais/de milhar se adaptam em todos os campos de preço.
- **Cor no dropdown de seleção de filamento.** Ao cadastrar ou editar um spool, cada opção do dropdown mostra o nome da cor e o hex (ex: `PLA — Bambu Lab / Matte · Galaxy Black (#1A2B3C)`), facilitando distinguir filamentos idênticos de cores diferentes.
- **Download de backup diário.** Ícone de download ao lado de cada slot na tabela de backups automáticos em `/admin/backup`.

### Fixed
- **Bug de preço: valores com decimais eram gravados errados** (ex: "21,60" virava 2160,00). O handler de `submit` do JavaScript convertia o formato BR "21,60" para "21.60" antes de enviar; `_parse_price` então interpretava o ponto como separador de milhar e gravava 2160. Handler removido — `_parse_price` já tratava o formato BR corretamente sem ele.
- **Tara Personalizada desabilitada quando modelo de carretel está selecionado.** Ao escolher um modelo cadastrado, o campo fica desabilitado (a tara vem do modelo); ao voltar para "Tara personalizada / desconhecida", o campo reabilita.
- Texto corrigido: "modelo acima" → "modelo ao lado" (os campos ficam lado a lado, não empilhados).

## [1.32.4] — 2026-06-09

### Fixed
- **Login não acontecia: o botão "recarregava" a tela de login (regressão da v1.31.0).** Após o logout, ao logar com credenciais corretas e sem `?next=`, a sessão era criada mas o usuário voltava para `/login` (ou caía numa página "Redirecting… target URL:" em branco) — sem mensagem de erro, dando a impressão de senha errada; remover o `/login` da URL revelava que já estava logado. Causa: o fix de open redirect da 1.31.0 passou a validar o destino só por `urlparse().netloc`/`.scheme`, e a string vazia (login sem `next`) passava nesse teste e virava `redirect("")` — que o navegador resolve recarregando a própria `/login`. Agora o redirect pós-login só segue o `next` quando é um caminho relativo de verdade (começa com `/` e não `//`); sem `next`, vai para o dashboard. A barreira anti-open-redirect do CodeQL é preservada. Teste de regressão cobrindo o login sem `next`.

## [1.32.3] — 2026-06-09

### Changed
- **Bump de validação** — sem mudança funcional. Publicada apenas para exercitar o fluxo de autoatualização ponta a ponta (resolução da última release → smoke test → `git archive` → restart) após as correções da 1.32.2 (SIGPIPE e falha-em-silêncio). Confirma que o botão web e o `update` do console aplicam a nova versão sem intervenção manual.

## [1.32.2] — 2026-06-09

> Consolida o que foi publicado nas 1.32.0/1.32.1 (removidas por carregarem o bug do autoupdate abaixo); a 1.32.2 é a única release da linha 1.32.x.

### Fixed
- **Autoatualização travada em toda instalação ≥1.31.1 (crítico).** A resolução da última release fazia `git ls-remote … | head -1`: o `head` fechava o pipe na 1ª linha e o `git ls-remote`, ainda escrevendo, levava **SIGPIPE (exit 141)** — que com `set -o pipefail` abortava o update inteiro logo após "Resolvendo ultima release no GitHub…". Como é uma corrida (depende do timing do `ls-remote`), passava despercebido em alguns deploys e travava em outros — a produção ficou presa na 1.31.1. Agora a saída do `git ls-remote` é **capturada inteira** e a tag é extraída em bash puro (`${tags%%…}`), **sem pipe para o `head`** — impossível dar SIGPIPE. Afetava o botão web e o `update` do console (o caminho `--ref` nunca foi atingido).
- **A atualização web não falha mais em silêncio.** Quando o deploy aborta no smoke test (ex.: uma dependência nova como o `pyotp` da 1.31.0 não instala — PyPI inacessível, disco cheio) o serviço continua na versão atual (fail-safe), mas antes a UI só ficava girando até o teto de 5 min **sem dizer o motivo** — o admin via "Atualizando…" e a versão simplesmente não mudava. Agora o `update-lxc.sh` grava o resultado em `data/.update-status` (gravação sem privilégio: root escreve, o app `spool` lê), o endpoint `GET /admin/update/status` expõe esse resultado e o poller da `/admin/update` **mostra a falha com o motivo** e reabilita o botão, em vez de girar sem explicação. O `pip install` do smoke test também passou a ser tratado com mensagem clara (em vez de morrer via `set -e`) e tem a saída capturada no `/tmp/spool-smoke.log`.

### Added
- **Instalação de versão fixa via `SETUP_REF`.** O `proxmox-deploy.sh` e o `setup-inside.sh` passam a aceitar a variável de ambiente `SETUP_REF` (tag/branch/commit): faz `git checkout` da ref logo após o clone, **antes** do `git archive` (mesmo padrão do `update-lxc.sh`), instalando uma versão específica em vez da latest do `main`. Sem `SETUP_REF`, instala a latest como sempre — retrocompatível. Útil para reproduzir o estado de um cliente numa release antiga. Ex.: `SETUP_REF=v1.29.0 bash -c "$(curl -fsSL .../deploy/proxmox-deploy.sh)"`.

> Instalações já presas numa versão ≥1.31.1 precisam de **um** update manual no console que pule a resolução quebrada: `bash /opt/spool-control/deploy/update-lxc.sh --ref v1.32.2`. A partir daí o autoupdate volta a funcionar normalmente.

## [1.31.1] — 2026-06-08

### Fixed
- **Checagem de versão deixa de depender da REST API anônima do GitHub** (limite de 60/h por IP, compartilhado por toda a rede — qualquer vizinho de IP podia esgotá-lo e fazer a `/admin/update` mostrar "não foi possível verificar"). Agora a **detecção da última versão** usa o redirect de `github.com/.../releases/latest` (o site, via header `Location` — sem REST API, sem limite). A REST API só é usada para as **notas da release**, e somente quando se está na página `/admin/update`, de forma tolerante a falha (sem as notas se a API estiver indisponível).
- **O badge "Nova" do menu Admin não dispara mais consulta de rede.** Passou a ler **só o cache** (`cached_latest_tag`) — a verificação acontece **apenas na página de atualização**, que é quem popula o cache. Some o vazamento de chamadas a partir de páginas comuns de admin.
- **`/admin/update` não força mais uma consulta a cada carregamento** — usa cache curto (60s) + debounce de 30s, evitando martelar em refreshes.
- **`update-lxc.sh --latest-release`** resolve a última tag via `git ls-remote` (protocolo git, sem REST API) em vez da API — o gatilho do update também fica imune ao rate limit.

### Removed
- Endpoint órfão `GET /admin/update/status` (nenhum cliente o usava; o poller da página sonda o `/health`).

## [1.31.0] — 2026-06-08

### Security
- **Open redirect (CWE-601) no `?next=` do login — corrigido no sink.** A validação do destino passou a ser feita **no próprio ponto do `redirect`** (`_promote_session`), no padrão que o CodeQL reconhece: remove barras invertidas (navegadores tratam `\` como `/`, então `"/\evil.com"` viraria `"//evil.com"`) e exige caminho relativo (sem esquema/host via `urlsplit`). O helper `_safe_next` também foi endurecido. Fecha o alerta `py/url-redirection` do CodeQL.
- **`py/flask-debug` eliminado.** O bloco `if __name__ == "__main__"` (só dev — em produção sobe via gunicorn) não usa mais `debug=True`/`host=0.0.0.0` fixos: `debug`/`host`/`porta` vêm do ambiente, com default **sem debug** e ligado só ao **localhost**.

### Added
- **Verificação em duas etapas (2FA / TOTP), opcional por usuário.** Cada usuário pode ativar em **Conta → Verificação em duas etapas**: escaneia um QR com qualquer app autenticador (Google Authenticator, Authy, FreeOTP…) — padrão aberto (RFC 6238), grátis e offline, sem serviço externo. **Off por padrão** (zero atrito na LAN; disponível para quem expõe à internet). Na ativação são gerados **8 códigos de recuperação** one-time (mostrados uma vez, hasheados no banco) e é possível regenerá-los. Com o 2FA ligado, o login passa a ter duas etapas (senha → código de 6 dígitos ou código de recuperação), com o mesmo throttle por IP anti força-bruta. Bloqueado no `DEMO_MODE`. Requer relógio sincronizado (NTP — o Debian 12 já roda `systemd-timesyncd`).
- **Válvula de escape para lockout:** `deploy/reset-2fa.py <usuario>` zera o 2FA de um usuário a partir do servidor (acesso ao servidor = fator de recuperação final desta app self-hosted).
- **Convite de 2FA no primeiro login.** Após trocar a senha temporária, o usuário novo cai numa tela que oferece — sem obrigar — ativar a verificação em duas etapas (**Ativar agora** / **Agora não**). Quem já tem 2FA ativo não vê o convite.
- **Botão "Copiar códigos"** na tela de códigos de recuperação — copia os 8 códigos para a área de transferência de uma vez (com confirmação visual "Copiado!").

## [1.30.3] — 2026-06-08

### Security
- **Remoção total do `sudo` + hardening do systemd.** Como todas as instalações já migraram para o vigia `.path` (sem privilégio), o fallback `sudo` foi **removido do app** (`routes/admin.py`) e o `spool-control.service` ganhou `NoNewPrivileges=true`, `RestrictSUIDSGID=true`, `CapabilityBoundingSet=` (vazio), `SystemCallFilter=@system-service`, `ProtectProc=invisible`, `ProcSubset=pid`. A aresta app→root pelo caminho web deixou de existir. O `update-lxc.sh` ainda remove qualquer grant sudoers legado por garantia.

### Added
- **`backup_age_h` no `/health`** — horas desde o último backup automático bem-sucedido (`null` se nunca rodou), para um monitor externo alertar quando os backups pararem.

### Removed
- Imagem antiga `docs/2026-06-02_19-25.png` (não referenciada).

## [1.30.2] — 2026-06-08

### Added
- **Screenshots no README** (dashboard, filamentos, inventário, detalhe do spool, estatísticas, integrações).

### Fixed
- **Internacionalização completa.** A página de **detalhe do spool** estava em português fixo (não passava pelo `_()`), e havia títulos de aba, tooltips e textos em JS hardcoded em alguns templates (relatórios, fila de etiquetas, pesagem rápida, lista de spools). Tudo foi movido para `_()` com tradução PT/EN/ES — a interface fica 100% no idioma escolhido.

## [1.30.1] — 2026-06-08

### Fixed
- **"Bad Gateway" no fim da atualização pela web.** A página recarregava por tempo (~1,5s após o status indicar "concluído"), batendo bem na janela em que o serviço reinicia — o proxy respondia 502 e era preciso recarregar à mão. Agora a página **sonda o `/health` até o serviço voltar já na versão nova** (o `/health` reporta a versão do processo em execução, que só muda após o restart) e só então recarrega — atravessando o reinício sem erro. Teto de 5 min com mensagem de fallback.

## [1.30.0] — 2026-06-08

### Added
- **Integração com Home Assistant (API de leitura).** Novos endpoints **somente leitura** para o HA acompanhar o estoque: `GET /api/summary` (totais + estoque baixo + por material), `GET /api/low-stock` (o que está acabando) e `GET /api/stock` (por material e por local). Usam a plataforma REST nativa do HA — sem MQTT/add-on. Passo a passo (sensores, automações, exemplos de `configuration.yaml`) em **[`docs/home-assistant.md`](docs/home-assistant.md)**.
- **Gestão de chaves de API por integração (Admin → Integrações).** Cada integração tem a **sua** chave, independente: rotacionar a do Home Assistant **não** afeta a da balança e vice-versa. A página permite **revelar/copiar**, **gerar nova chave** e **habilitar/desabilitar**. Escopo **least-privilege**: a chave do HA é **somente leitura** (não grava pesagem); a da balança é leitura+escrita.
  - A chave da balança herda a `SPOOL_API_KEY` existente (installs atuais não quebram); a do HA nasce gerada. A autenticação aceita qualquer chave habilitada (com escopo) e mantém o fallback da `SPOOL_API_KEY` legada.
  - A integração da **balança fica pronta mas oculta** por enquanto (gerenciável quando quiser exibir).

## [1.29.1] — 2026-06-08

### Changed
- **Configuração da pasta de backup externa movida para a aba Backup** (antes ficava em Configurações). Tudo relacionado a backup agora fica num lugar só. Sem mudança de comportamento — a pasta continua opcional e o backup diário sempre grava local.

## [1.29.0] — 2026-06-08

### Added
- **Backup automático diário.** Um `systemd .timer` gera um backup por dia da semana (7 arquivos rotativos, `spool-backup-1.zip`…`spool-backup-7.zip` — número em vez de nome, independente de idioma), sobrescrevendo o do mesmo dia a cada semana. Escrita atômica + validação do snapshot antes de promover (nunca sobrescreve um backup bom com lixo); arquivos com `chmod 600` (contêm hashes de senha).
  - **Tabela na UI** (Admin → Backup) lista os 7 slots com a **data real** de cada arquivo (do `mtime`, formatada no idioma) e o tamanho, e permite **restaurar com um clique** a partir de um backup local — sem precisar baixar/subir.
  - **Cópia externa opcional**: em Admin → Configurações define-se uma pasta (ex.: disco/rede montado). O backup diário **sempre grava local** e, se a pasta estiver definida, **copia também** para lá. Se a gravação externa falhar, um **alerta** aparece na página de Backup e um badge no menu Admin (o backup local não é afetado). Ao salvar a pasta, há um teste de escrita imediato.
  - O **backup manual** (download on-demand) continua com o nome `spool-backup-AAAAMMDD-HHMMSS.zip`, separado da rotação diária.
  - Mecanismo: `backup.py` (lógica compartilhada), `deploy/backup-cron.py`, `deploy/spool-backup.{service,timer}` (oneshot como `spool`, sandbox brando p/ permitir a pasta externa). Habilitado no `setup-inside.sh` e no `update-lxc.sh` (instalações existentes ganham no próximo update).

## [1.28.1] — 2026-06-08

### Fixed
- **Instalação quebrada pela referência a um arquivo apagado.** `setup-inside.sh` (e o installer do proxmox-helper) ainda tentavam instalar `deploy/sudoers-spool-update`, apagado na v1.26.0 — com `set -euo pipefail`, isso **abortava a instalação nova**. Como esses scripts rodam **só na instalação** (updates passam pelo `update-lxc.sh`), a correção faz a instalação nova **nascer já no mecanismo sem privilégio** (flag-file + systemd `.path` watcher), **sem** grant sudo. Instalações legadas que ainda não migraram seguem com seu grant existente e o fallback em `routes/admin.py` — **a autoatualização via sudo continua funcionando** nelas até atualizarem (o `update-lxc.sh` então remove o sudoers e habilita o `.path`).

### Security
- **Guard-rail de `DEMO_MODE`.** Para evitar que o modo demonstrativo vaze para uma instalação real, agora há: aviso gritado no journal no boot (`demo_mode.enabled`), exposição de `demo_mode` no `/health` (monitores externos detectam o vazamento) e `DEMO_MODE=0` documentado no `spool.env.example`.

## [1.28.0] — 2026-06-08

### Added
- **Troca de senha obrigatória no 1º login.** O admin inicial (cuja senha é gerada na instalação) e qualquer usuário criado ou com a senha resetada por um admin são levados a definir uma senha própria antes de usar o sistema. Há também uma página de **troca de senha self-service** (menu do usuário → "Trocar senha"). Não afeta instalações existentes (a coluna nasce com default 0). Desativado no `DEMO_MODE`.

### Security
- **SSRF na busca de logos mitigada.** Downloads externos (logos de marca, checagem de release no GitHub) passam por uma guarda que resolve o host, recusa endereços não-públicos (loopback, privados, link-local/metadata, reservados) e revalida cada redirect — bloqueia rebind para IPs internos.
- **Frontend vendorado (sem CDN).** Bootstrap e Bootstrap Icons agora são servidos same-origin a partir de `static/vendor/` (atualizados por `deploy/vendor-frontend.sh`), e o **CSP foi apertado** para remover `cdn.jsdelivr.net` (`default-src 'self'`). Sem dependência de terceiros no carregamento de assets; operação offline.
- **Hardening do serviço systemd.** `deploy/spool-control.service` ganhou sandbox (`ProtectSystem=strict` + `ReadWritePaths`, `PrivateTmp`, `Protect*`, `MemoryDenyWriteExecute`, `RestrictAddressFamilies`…). `NoNewPrivileges`/`RestrictSUIDSGID` ficam para depois da remoção do sudoers legado (manteriam o fallback de update quebrado).

## [1.27.0] — 2026-06-07

### Added
- **Importar do catálogo de filamentos.** No cadastro de filamento, o botão "Importar do catálogo" abre uma busca (por marca, material ou cor) sobre uma base aberta de ~4.200 filamentos de dezenas de marcas e **pré-preenche** o formulário (marca, material, família, cor e diâmetro) — é só revisar e salvar. Os campos de marca/material também passam a sugerir o catálogo no autocomplete.
  - Fonte: **[SpoolmanDB](https://github.com/Donkie/SpoolmanDB)** (licença MIT). Os dados são **vendorados** num snapshot no próprio app (`spoolman_catalog.json`, atualizado por `deploy/vendor-spoolmandb.sh`) — **sem download em runtime/deploy**, preservando o deploy à prova de falhas, o CSP e a operação offline.
  - **Fail-safe:** se o catálogo faltar/corromper, o app sobe normal e o recurso só fica oculto — nada quebra. Ver `docs/spoolmandb.md`.

## [1.26.1] — 2026-06-07

### Changed
- **Conclui a blindagem da autoatualização (v1.26.0).** Release de transição: ao atualizar para ela, o `update-lxc.sh` da v1.26.0 roda e **finaliza o novo mecanismo** em cada instalação — instala o observador `systemd .path`, instala o comando `update` (`/usr/local/bin/update`) e **remove o grant `sudoers` legado** (`/etc/sudoers.d/spool-update`). A partir daqui o botão "Atualizar" funciona pelo flag-file + vigia root, sem nenhum `sudo` do app. Sem mudança de telas/banco.

## [1.26.0] — 2026-06-07

### Security
- **Autoatualização sem privilégio para o app.** Antes, o botão "Atualizar" fazia o app (não-root) chamar `sudo` para disparar o update como root — ou seja, uma sessão de admin conseguia acionar execução de código root. Agora o app apenas **escreve um arquivo de pedido** (`data/.update-requested`) e um observador `systemd .path` (root) detecta e executa o update via inotify (instantâneo). O grant `sudo` legado (`/etc/sudoers.d/spool-update`) é **removido**. A aresta admin→root deixa de existir pelo caminho web.
- **Transição automática e sem console:** durante a migração, o app também tenta o disparo `sudo` legado como fallback (`sudo -n`, ignorado se falhar), então o botão **nunca quebra**. A blindagem total (remoção do sudoers + observador `.path`) se completa sozinha na **próxima atualização** de cada instalação — sem ninguém precisar rodar nada no servidor.

### Added
- **Comando `update` no console** (padrão Proxmox Helper Scripts): no shell do LXC (root), `update` atualiza para a última release. Caminho de atualização padrão e seguro (root no próprio shell), além do botão web.
- **Notificação de conclusão:** ao terminar a atualização, a página mostra um **toast** "Atualizado para a v{versão} com sucesso".

## [1.25.1] — 2026-06-07

### Changed
- **`app.py` reorganizado em módulos por assunto** (Release 2 do code review). As rotas saíram do `app.py` (que tinha ~1570 linhas) para o pacote `routes/` — `main`, `filaments`, `spool_models`, `spools`, `label_queue`, `reports`, `admin`, `api`. O `app.py` virou o "núcleo" (~580 linhas: app, segurança, helpers, decorators, login/logout, error handlers) e importa os módulos no final. Os módulos compartilham o mesmo objeto `app` e **mantêm os nomes de endpoint idênticos** — nenhum `url_for()` de template mudou, nenhuma URL mudou. Refactor interno puro: **sem mudança de comportamento, telas ou banco**. Cobertura de testes ampliada (13 testes, incluindo renderização de todas as páginas) para garantir a equivalência.

## [1.25.0] — 2026-06-07

### Added
- **Suíte de testes automatizados (`tests/`).** Testes de fumaça com `pytest` cobrindo os fluxos principais — login (senha certa/errada + registro de falha), cadastro de filamento, pesagem (peso líquido correto e recusa de bruto < tara), proteção das rotas de admin (anônimo e não-admin) e a nova política de senha mínima. Rede de segurança: pega regressões antes da release, não na máquina do usuário. Rodam contra um banco SQLite temporário (`SPOOL_DB_PATH`), sem tocar nos dados reais. Deps de teste isoladas em `requirements-dev.txt` (não vão para o servidor).

### Security
- **Senha mínima de 8 caracteres** no cadastro e na troca de senha de usuário (`MIN_PASSWORD_LEN`). Complementa o rate-limit de login: barra senhas triviais na origem.

### Changed
- **`database.py` blindado contra vazamento de conexão.** Todas as funções passaram a usar `contextlib.closing` — a conexão SQLite é fechada **mesmo se a query lançar exceção** (antes, um erro pulava o `db.close()` e vazava a conexão, podendo travar a escrita em WAL). Sem mudança de comportamento nem de schema. Novo `SPOOL_DB_PATH` (opcional) permite apontar o banco para outro arquivo (usado pelos testes).
- Limpeza de lint: removido o `as e` em `except` onde a exceção não era usada.

## [1.24.3] — 2026-06-07

### Fixed
- **Impressão Niimbot na B1 Pro/M2-H no macOS (correção definitiva).** Driver re-vendorado para **v1.3.4** (`fix(macos): pace unacked writes`). O macOS descarta escritas BLE não confirmadas (`writeValueWithoutResponse`) numa rajada densa: numa etiqueta com QR (~200 linhas) a impressora recebia só ~150, a imagem chegava truncada e a página nunca concluía (`PageEnd`/`0xe3` sem `0xe4`, contador em 0%). No Windows o stack BLE segura a rajada; etiquetas leves (poucas linhas) passavam mesmo no Mac, o que mascarava o bug. Agora o driver detecta o macOS (`IS_MAC`) e **paceia** as escritas dos modelos "fast" (B1 Pro/M2-H) — uma pausa curta entre linhas evita o descarte. `Niimbot.PACE_MS` é ajustável em runtime. (A v1.24.2 / driver 1.3.3 só desligou o bundling, o que sozinho **não** resolvia.)

## [1.24.2] — 2026-06-07

### Fixed
- Driver Niimbot re-vendorado para **v1.3.3** (`fix(b1pro): per-model frame bundling`) — bundling de frames BLE passou a ser por modelo. Não resolveu sozinho o travamento da B1 Pro no macOS; ver **1.24.3**.

## [1.24.1] — 2026-06-07

### Changed
- "Ver novidades" (box inline): o renderer passou a suportar **sub-listas (bullets aninhados)** e blocos de citação (`>`), além de títulos, **negrito**, `código`, links e tabelas.

## [1.24.0] — 2026-06-07

### Added
- **Novidades da atualização exibidas no próprio site.** Na página `/admin/update`, o "Ver novidades" agora **expande um box inline** com as notas da última release (renderizadas a partir do Markdown do GitHub), em vez de abrir um link externo. Renderer Markdown→HTML próprio e seguro (escapa tudo antes de formatar; sem nova dependência). Fallback para o link do GitHub se a API não trouxer o texto.

### Changed
- Driver Niimbot re-vendorado para **v1.3.1** (upstream removeu o `_untested` obsoleto do tamanho da M2-H, agora validada).
- Ao recusar uma impressora não suportada, a conexão BLE é encerrada (`disconnect`) para a próxima tentativa re-listar os dispositivos.

### Fixed
- Representante do tamanho físico agora é **estável** (a variante do modelo padrão), evitando que o item do dropdown "pule" quando há duas variantes de mesmo DPI (ex.: B1 Pro e M2-H a 300 dpi).

## [1.23.3] — 2026-06-07

### Changed
- **Seletor de impressora Niimbot virou um item só** ("Niimbot B1 / B1 Pro / M2-H") — o usuário escolhe apenas o tamanho físico. Na conexão, o modelo exato é identificado e a resolução resolvida sozinha (B1, B1 Pro e M2-H validados).
- **Só modelos validados são aceitos:** a impressão prossegue apenas se o `model id` for um dos validados (B1 4096, B1 Pro 4097, M2-H 4608); qualquer outra impressora é **recusada com aviso** — evita imprimir errado numa Niimbot não suportada.
- `docs/niimbot.md`: tabela de **modelos + tamanhos validados em hardware** (com pixels) no topo.

## [1.23.2] — 2026-06-07

### Added
- **Suporte à impressora Niimbot M2-H** (300 dpi). Driver re-vendorado para **v1.3.0** (M2-H validada no upstream). Como anuncia outro nome BLE ("M2…"), aparece como um **item de família próprio** ("Niimbot M2-H") no seletor — mesmo padrão da B1/B1 Pro: escolhe-se a família + o tamanho físico, e a impressora exata/DPI são detectados na conexão.

### Changed
- Resolução da variante de pixel agora usa o **modelo dono** (`SIZE_MODEL`), não só o DPI — B1 Pro e M2-H são ambos 300 dpi, mas com larguras diferentes (584 vs 567 px), então o DPI sozinho era ambíguo.
- `LABEL_SIZES` passa a incluir **todas** as variantes concretas (resolução interna por impressora detectada); só o dropdown de tamanho **físico** filtra `_untested`.
- `deploy/vendor-niimbot.sh`: parsing das respostas da API GitHub via Python (em vez de `curl | grep -m1`, que fechava o pipe cedo e derrubava o `curl` sob `pipefail`); seleção automática de `python3`/`py`/`python`.

## [1.23.1] — 2026-06-07

### Changed
- Configurações Niimbot: o seletor de impressora voltou, agora com **B1 e B1 Pro num único item** ("Niimbot B1 / B1 Pro") — as famílias são derivadas agrupando os modelos pelo prefixo BLE. A detecção continua escolhendo o modelo exato (e o DPI) dentro da família na hora de imprimir. O seletor de tamanho mantém **um único** item (50 × 30 mm). Deixa espaço para outras famílias/tamanhos no futuro.

## [1.23.0] — 2026-06-07

### Changed
- **Impressão Niimbot agora se adapta sozinha à impressora.** A etiqueta física é a mesma (50 × 30 mm) na B1 e na B1 Pro — só muda o DPI. O app **identifica a impressora na conexão** e resolve internamente o modelo (por `id`/`task`) e a resolução em pixels; o usuário escolhe **só o tamanho físico**.
  - Configurações: removido o seletor "Modelo da impressora" e as variantes de tamanho por impressora; sobra um único "Tamanho da etiqueta" físico.
  - `static/niimbot-spool.js`: fluxo `identify` → resolve modelo+variante → pede `label.png` na resolução certa (`?size=`).
- **Mensagens da impressão Niimbot traduzidas** (PT/EN/ES). O driver vendorado é só em inglês; as strings visíveis (alertas, status, "impressora não reconhecida") agora vêm do servidor no idioma da sessão (campo `i18n` do registro) — corrige o alerta que aparecia em inglês.
- **Layout da etiqueta:** campo *Local* maior e em **negrito**, legível também na menor resolução (B1, 203 dpi). Função única de geração (sem variante por impressora).

## [1.22.0] — 2026-06-07

### Added
- **Suporte à impressora Niimbot B1** (e B1 SE) na impressão direta via Web Bluetooth, ao lado da B1 Pro. O driver identifica a impressora na conexão (B1 e B1 Pro anunciam o mesmo nome BLE) e recusa um par modelo/tamanho incompatível antes de imprimir.
  - Novo tamanho de etiqueta `50 × 30 mm (B1)` (384 × 240 px @ 203 dpi); a B1 Pro segue em 584 × 354 px @ 300 dpi.
  - Driver atualizado para v1.2.0 (variante de task `b1`/protocolo 3, streaming contínuo, cópias, frame bundling, auto-identificação).
- `deploy/vendor-niimbot.sh` — re-vendora driver + `registry.json` do repo upstream público numa **tag fixa** (pinned), carimbando tag/commit. Sem download em runtime/deploy nem CDN.

### Changed
- Sourcing do driver Niimbot: o repo upstream [`iscarelli/niimbot-web-bluetooth`](https://github.com/iscarelli/niimbot-web-bluetooth) agora é **público**. O registro `registry.json` passou a ser **vendorado** e carregado por `niimbot_registry.py` (fonte única para JS e Python) — acaba o espelhamento manual.
- M2-H presente no registro mas **oculto** (`_untested`) até validação em hardware; entradas `_untested` não aparecem nos dropdowns nem na API.
- Hint nas Configurações: parear modelo e tamanho de mesma resolução (i18n PT/EN/ES).

## [1.21.0] — 2026-06-06

### Added
- `deploy/proxmox-helper/` — scripts no formato community-scripts/ProxmoxVE para futura submissão ao catálogo público (requisitos: 6 meses + 600 stars)
  - `ct/spool-control.sh` — criação de container com update_script() usando fetch_and_deploy_gh_release + backup de spool.env e data/
  - `install/spool-control-install.sh` — instalação dentro do LXC, compatível com framework ou standalone (define stubs quando $FUNCTIONS_FILE_PATH ausente)
  - `json/spool-control.json` — metadados para o site community-scripts.org
- README: seção "Proxmox Helper Scripts" e estrutura atualizada

## [1.20.3] — 2026-06-06

### Fixed
- `VERSION` não estava sendo atualizado nos patches 1.20.1–1.20.3

### Changed
- Seed demo expandido para 15 filamentos e 40 spools
- Reset diário atualiza automaticamente para a última release
- Senha `admin/demo` garantida a cada reset

---

## [1.20.0] — 2026-06-06

### Added
- **Modo demo** (`DEMO_MODE=1` em `spool.env`): bloqueia troca de senha, criação/deleção de usuários, alteração de configurações e restore de backup; banner informativo exibido em todas as páginas
- `deploy/seed-demo-data.py`: popula o banco com 12 filamentos, 6 marcas, 3 modelos de carretel e 14 spools de demonstração com histórico de pesagens
- `deploy/reset-demo.sh`: reinicia o banco e reaplicar o seed
- `deploy/spool-demo-reset.service` + `.timer`: reset diário automático via systemd às 00:00 UTC

---

## [1.19.2] — 2026-06-05

### Changed
- **Nova Marca**: modal de criação agora inclui campo opcional de domínio. Se preenchido, busca e salva o logo automaticamente ao adicionar a marca — sem precisar de uma segunda ação no card.

## [1.19.1] — 2026-06-05

### Changed
- **Busca de logos**: cadeia de fallback com 3 fontes — Clearbit Logo API → Google Favicon API → DuckDuckGo Favicon. Aumenta a taxa de sucesso para marcas que não têm favicon no Google mas têm em outras fontes.

## [1.19.0] — 2026-06-05

### Added
- **Admin > Marcas**: botão "+ Nova Marca" abre modal para adicionar uma marca manualmente (sem precisar criar filamento antes).
- **Admin > Marcas**: botão "Remover" (lixeira) em marcas sem filamentos vinculados.

## [1.18.5] — 2026-06-05

### Fixed
- **Migration automática do schema de `brands`**: bancos antigos não tinham as colunas `domain` e `updated_at` — `CREATE TABLE IF NOT EXISTS` não as adicionava. O `init_db()` agora roda `ALTER TABLE brands ADD COLUMN` com try/except para garantir compatibilidade. Corrige o `seed_brands.py` falhando silenciosamente no update e a lista de marcas ficando vazia.

## [1.18.4] — 2026-06-05

### Changed
- `static/brands/`: logos das 26 marcas conhecidas commitados no repositório — instalações e updates não dependem mais da API do Google Favicon estando online.
- `deploy/update-lxc.sh`: executa `seed_brands.py` a cada deploy para manter logos atualizados e baixar novas marcas adicionadas ao script.
- `deploy/setup-inside.sh`: idem (introduzido na v1.18.3).

## [1.18.3] — 2026-06-05

### Changed
- `deploy/setup-inside.sh`: executa `seed_brands.py` automaticamente ao final da instalação — logos das 29 marcas conhecidas são baixados via Google Favicon API sem intervenção manual.

## [1.18.2] — 2026-06-05

### Changed
- Version bump to validate auto-update flow via `/admin/update`.

## [1.18.1] — 2026-06-05

### Fixed
- **Inline scripts bloqueados pelo CSP**: 9 templates com `<script>` sem nonce passaram a receber `nonce="{{ nonce }}"` — corrige botão "Atualizar agora", filtros, formulários e todos os handlers JS das páginas afetadas pela CSP introduzida na v1.17.0.

## [1.18.0] — 2026-06-05

### Security
- **Exception info disclosure — flash messages**: 6 handlers (`filaments_new/edit`, `spool_models_new/edit`, `spools_new/edit`) trocaram `flash(f"{t('Erro')}: {e}")` por mensagem genérica — SQLite constraint names e detalhes internos não chegam mais ao browser.
- **Exception info disclosure — weigh API**: `ValueError` no endpoint `/spools/<id>/weigh` retornava `str(e)` (com o valor bruto do usuário) no JSON; agora retorna `"invalid_input"` e loga o detalhe internamente.
- **Health endpoint info leak**: `str(e)` no check de DB (caminho do filesystem em erros SQLite) substituído por `"error"` fixo — endpoint não requer autenticação.

## [1.17.0] — 2026-06-05

### Security
- **XSS (Stored) — confirm() dialogs**: 7 templates trocaram `onsubmit="return confirm('{{ var }}')"` por `data-sc-confirm="{{ var }}"` lido via `dataset` em JS — Jinja2 escapa o atributo HTML corretamente; o JS nunca recebe string injetada.
- **CSP sem `unsafe-inline`**: script CSRF movido para `static/csrf.js`; toast + theme toggle movidos para `static/spool.js`; único script inline restante (anti-flash de tema) recebe nonce por request — `script-src` usa `'nonce-{n}'` em vez de `'unsafe-inline'`.
- **Open redirect**: helper `_safe_next()` valida que o parâmetro `next` começa com `/` e não com `//` — aplicado em `filaments_edit`, `label_queue_add/remove/add-all/remove-all`.
- **Credencial admin padrão**: fallback `admin123` removido. Quando `ADMIN_DEFAULT_PASS` não está definido no env, gera senha aleatória (`secrets.token_urlsafe(12)`) e a loga em `WARNING` no startup — nunca usa senha conhecida.

### Added
- `static/csrf.js`: CSRF token injection (forms + fetch) extraído de `base.html`.

## [1.16.1] — 2026-06-05

### Fixed
- **API key fechado por padrão**: `SPOOL_API_KEY` ausente agora retorna 401 (antes abria sem auth). `update-lxc.sh` passa a gerar a chave no `spool.env` de fallback.
- **Timing attack**: comparação da API key migrada para `secrets.compare_digest()`.

## [1.16.0] — 2026-06-05

### Added
- **Structured JSON logging** (`structlog`): every log line is a JSON object with `event`, `level`, `logger`, `timestamp`, `request_id`, `method`, `path`, `ip`, `user`, and `duration_ms`. Captured by journald and parseable by Loki/ELK.
- **Request ID middleware**: each HTTP request generates an 8-char `X-Request-ID` header (returned to the client and bound to every log line in that request).
- **Data masking**: fields named `password`, `token`, `secret`, `api_key`, `authorization`, `cookie`, `spool_api_key`, and `password_hash` are replaced with `***` before any log is written.
- **Gunicorn config file** (`deploy/gunicorn.conf.py`): all gunicorn parameters migrated from the service file; access log now emits JSON.
- **Enhanced `/health` endpoint**: checks DB connectivity and data directory; returns `{"status":"ok"|"degraded","version":"...","checks":{...}}` with HTTP 503 on failure.
- **Missing HTTP error handlers**: 400, 422, 500, and a catch-all `Exception` handler — all log at the appropriate level and return JSON for API requests.

### Fixed
- 8 silent `except Exception: pass` blocks replaced with `log.warning/error(exc_info=True)` so no failure goes unnoticed.
- `is_valid_backup_db` now logs the exception detail before returning `False`.
- Logo rendering failures in PDF and PNG labels now log a warning instead of silently degrading.

## [1.15.0] — 2026-06-05

### Added
- **Language selector on the login page**: the PT/EN/ES flag dropdown (same as the main nav) now sits in the top-right corner of the login screen, so the language can be switched before signing in. Works logged-out and returns to the login page.
- **Prominent label-queue shortcut in the main menu**: when the print queue has items, a highlighted **yellow** entry (matching the spools page "print" action) appears in the navbar right after **Reports**, with the item count. It disappears automatically once the queue is emptied. The queue was moved out of the Reports dropdown into this conditional top-level shortcut.

## [1.14.0] — 2026-06-05

### Added
- **"Keep me signed in" on the login page**: a checkbox that controls session persistence. **Unchecked (default)** the session is a browser cookie that ends when the browser closes; **checked** it persists for **30 days**. Translated (PT/EN/ES). Previously every login was forced to a fixed 12 h with no choice. Cookie hardening unchanged (`HttpOnly`, `SameSite=Lax`, `Secure` via `SECURE_COOKIES`).

## [1.13.1] — 2026-06-04

### Fixed
- **Broken clean install** (`setup-inside.sh`): the script copied a **fixed list** of files and `niimbot_registry.py` was missing from it — a fresh install came up with `ModuleNotFoundError: No module named 'niimbot_registry'`. It now copies the **entire versioned tree** via `git archive` (same mechanism as `update-lxc.sh`), with no list to maintain. (Production via `update-lxc.sh` was never affected.) Caught while validating a clean install on a temporary LXC.

## [1.13.0] — 2026-06-04

### Added
- **New label layout** (60×40mm PDF + Niimbot thermal PNG): top with **logo + brand name** on the left and the **spool code** on the right; thick horizontal divider; left block with **Material** (large), **Family**, **Color** (name classified from the hex) and **Local:** anchored at the bottom; **larger QR on the right**. The color name is **translated** to the session language (PT/EN/ES). The brand logo is included on the thermal label too (flattened onto white for 1-bit). `get_spool` now returns `brand_logo`.
- **Automatic weighing station API**: `POST /api/weigh` (`{spool_id, gross_weight_g}`) and `GET /api/spools/<id>` (read-only, for the OLED to confirm before recording). Machine-to-machine: CSRF-exempt, authenticated by `X-API-Key` (== `SPOOL_API_KEY`), `recorded_by="estação"`, JSON responses with 400/401/404/422. Foundation for the ESP32 + serial reader station (see `docs/estudo_balanca_qrcode.md`).
- **`tools/validate_qr_autoweigh.py`** — validates, without hardware, the QR round-trip (generate → decode → extract the id anchored on `/spools/(\d+)`) and the weighing arithmetic, with small and large codes; optional live (read-only) check against the API.

### Changed
- **Public URL guaranteed at install time** (each user runs on their own server): new `public_base_url()` uses the DB setting and falls back to the `APP_BASE_URL` env var when it is empty/`localhost`; the setting is now **seeded from the environment** in `init_db`. The installers (`setup-inside.sh`/`proxmox-deploy.sh`) **no longer** default to a third-party domain — without a domain they use the **internal IP** with a **"local network only" warning** and generate `SPOOL_API_KEY` in `spool.env`. The **Settings** screen pre-fills the effective URL (saving applies everywhere).

### Security
- `POST /api/weigh` requires `X-API-Key` when `SPOOL_API_KEY` is set (generated by default at install). With no key configured the API is open — dev/LAN only.

## [1.12.0] — 2026-06-04

### Added
- **Spanish (ES) language** — third language, with a **100%** translated UI. Language-selector flags became **SVG** (`static/flags/`), since flag emojis don't render on Windows.
- **100% i18n** — every visible string (templates + server flash/error messages) now goes through translation (`_()` in templates, `t()` helper in `app.py`). `translations.py` with complete `_EN`/`_ES` and `_PT` overrides only. "How to add a language" documented in `CLAUDE.md`.
- **Inventory report** (`/reports/inventory`) — visual grid with one donut per physical spool, instant filter and a detail modal on click (logo, material, color, remaining, diameter, location, notes, **QR** and link). New endpoint `GET /spools/<id>/qr.png`.
- **Statistics report** (`/reports/stats`) — horizontal bars by **Brand**, **Material** and **Color**. Color is classified from the hex (`classify_color`, groups all greens/reds/etc.). Each bar is **clickable** and leads to the filtered list (`?q=` for brand/material, `?color=` for color).
- Color **hex code** shown on the spool detail (below the family, with the color dot before it).
- **Print** button on the spool list (next to "All", when there are items in the queue).

### Changed
- **PT-BR: "Spool" → "Rolo(s)"** across the UI (keeping the "SP-" code; EN stays "Spool", ES "Bobina").
- In the label queue, **"Print All" → "Print PDF"**, matching the "Print Niimbot" visual style.

---

## [1.11.3] — 2026-06-03

### Fixed
- **Availability donut now shows on the spool detail page** (`/spools/<id>`). It only existed in the listing before; the detail showed just the family color dot. The donut (% remaining, in the filament color) was added to the header, next to `SP-XXXX`, with the same logic and tooltip as the listing.

### Changed (internal)
- `donut` macro extracted to the shared partial `templates/spools/_macros.html` and imported in the listing and the detail (single source).

---

## [1.11.2] — 2026-06-03

### Fixed (deploy robustness)
- **`update-lxc.sh` no longer takes the service down due to a missing file.** Cause of the crash loop / random 404: the script copied `.py` files by name, and forgetting a new module (it happened with `niimbot_registry.py`) made `app.py` fail to import and the service restart in a loop. Two layers of fix:
  1. **Applies the whole versioned tree via `git archive`** — no file list to forget; whatever is in git gets applied. Does not delete items outside git (`data/`, `spool.env`, `.venv`, `static/brands/`).
  2. **Smoke test (`import app`) before restarting** — if the new code doesn't import (missing module, syntax error, etc.), the deploy **aborts and keeps the current service running** instead of restarting into a crash loop.

---

## [1.11.1] — 2026-06-03

### Fixed
- The Niimbot label divider line (between family and ID) was almost invisible in thermal printing — now it is **thicker** (proportional to the height).

### Changed (internal)
- Web Bluetooth driver extracted to the dedicated **private** repository `iscarelli/niimbot` (generic driver + V4 protocol docs + registry + standalone demo). spool-control now **vendors** a copy of the driver (`static/niimbot.js`) and adds the adapter `static/niimbot-spool.js` (fetches the registry + wires the buttons). No behavior change.
- New usage docs: `docs/niimbot.md`.

---

## [1.11.0] — 2026-06-03

### Added
- **Direct Niimbot printing from the browser** (Web Bluetooth): new **Print Niimbot** button on the spool detail page and the label queue, next to the PDF. Prints on a **Niimbot B1 Pro** (300 dpi, V4 protocol) with no intermediary app — protocol ported from the ESP32-Telemetria-Suite firmware.
- Label rendered server-side as a **1-bit PNG** (`GET /spools/<id>/label.png`); the browser only thresholds and sends over Bluetooth. Same layout as the PDF (QR + brand/material/family/ID).
- **Extensible registry** of printer models and label sizes (`niimbot_registry.py`, exposed at `GET /api/niimbot/registry`). Today: B1 Pro + 50×30 mm label.
- Settings (Admin): selection of **printer model** and **label size** for direct printing.

### Notes
- Requires **Chrome or Edge over HTTPS** (or localhost) — Web Bluetooth doesn't exist in Firefox/Safari. The PDF remains available as before.

---

## [1.10.4] — 2026-06-03

### Documentation
- Added a screenshot of the statistics screen (`stats.png`) to the docs.

---

## [1.10.3] — 2026-06-03

### Fixed
- "Blue background" on the tab favicon: it came from the PNG/`.ico` (the browser uses the raster, not the SVG). The tab favicons (`favicon-16x16`, `favicon-32x32`, `favicon.ico`) are now **transparent** — a cut-out blue spool, no tile — visible on light and dark tabs. The full-bleed blue tile was kept only on `apple-touch-icon` and the PWA icons (`android-chrome-*`), which need a background. Note: favicons are heavily cached — you may need a hard reload or to reopen the tab.

---

## [1.10.2] — 2026-06-03

### Changed
- The tab SVG favicon (`spool-icon.svg`) is now fully transparent (background and holes) and the spool color follows the browser scheme via `prefers-color-scheme` (dark on light tabs, light on dark tabs) instead of a fixed color — visible in both cases using the browser color. The blue `.ico`/PNG remains a fallback for browsers without SVG favicon support.

---

## [1.10.1] — 2026-06-03

### Fixed
- Tab favicon: removed the tile rounding (`rx`) — the transparent corners showed white on light tab bars — and the spool now fills the whole tile (it was small before, with too much padding). Favicon/PWA set regenerated from the square, full-bleed `app-icon.svg`.

---

## [1.10.0] — 2026-06-03

### Added
- New visual identity: redesigned spool icon (thicker flange with holes) and a "Spool Control" wordmark logo, both *themeable* (inline SVG via `currentColor`). Applied to the navbar (`base.html`) and the login screen.
- Full favicon set + PWA support: `favicon.ico`, 16/32 PNGs, 180×180 `apple-touch-icon`, 192/512 icons, `site.webmanifest` (`display: standalone`, `theme_color #0d6efd`) and `theme-color` in the `<head>`. Master in `static/icons/app-icon.svg`.

### Fixed
- UTC timestamps ending in `Z` (e.g. weighing logs) were shown as raw ISO strings, with seconds and the wrong mask, in both languages. `_parse_dt` now strips the `Z` suffix before parsing; `localdt`/`localdate` format correctly again on the dashboard, weight history and spool detail.

---

## [1.9.1] — 2026-06-03

### Added
- Dates shown in the selected language format (`localdt`/`localdate` filters): PT `dd/mm/yyyy`, EN `mm/dd/yyyy`. Applied on the dashboard, weight history, spool detail and user list.

### Fixed
- Rounded white corner at the top of tables inside cards with a header (e.g. "Recent Weighings"). Root cause: `.card .table-responsive { border-radius:10px }` rounded all 4 corners; now the top only rounds when the table is the first child of the card (no header).

---

## [1.9.0] — 2026-06-03

### Added
- Material and Brand in the filament form are now **searchable fields** (`input` + `datalist`): filter as you type and still accept a new value (replaces the select + "— New…" option).
- Flags (🇧🇷/🇺🇸) in the language selector.

### Changed
- Dashboard fully translated (cards, Low Stock and Recent Weighings tables); filament form translated.
- Top-right items (search, theme, language, logout) with the same height (`2rem`).

### Fixed
- Rounded corners of tables inside cards (dashboard and users): `overflow-hidden` on the card removes the "hairline" at the corners.

---

## [1.8.4] — 2026-06-02

### Fixed
- Dashboard: the 4th card (buttons) was taller than the others. The four cards now have the same height (`h-100`) with content vertically centered.

---

## [1.8.3] — 2026-06-02

### Changed
- Dashboard: the "Spool" and "Filament" buttons now have the same width.
- Spool list: "View finished"/"Active only" and the printer button ("All") no longer wrap (`text-nowrap`); the header controls (Filter, View finished, All, + Spool) all got the same height (`2rem`).

---

## [1.8.2] — 2026-06-02

### Changed
- The two creation buttons that **already existed** in the dashboard card (`+ New Spool` / `+ Filament`) now use the internal pages' "pill primary" style.

### Fixed
- Reverted the two extra buttons that 1.8.1 mistakenly added to the dashboard header (the intent was to change the existing ones, not duplicate them).

---

## [1.8.1] — 2026-06-02

### Added
- "+ Spool" and "+ Filament" buttons in the dashboard header, in the same style as the internal pages (shortcut to create without navigating to the lists).

---

## [1.8.0] — 2026-06-02

### Added
- **Backup and restore from the web UI** (`Admin → Backup`, `/admin/backup`, admin only):
  - **Download backup**: generates a `.zip` with the database (`spool.db`, consistent snapshot via the SQLite Online Backup API — includes the WAL) and the brand logos (`static/brands/`).
  - **Restore backup**: uploads the `.zip`, **validates** the database before applying and replaces all data; logos restored with sanitization (basename + image extension only, anti zip-slip). No root and no service restart needed.
  - Designed to reinstall and recover everything. `spool.env` (secrets) is **not** in the backup — after reinstalling, just log in again (passwords come from the DB).

### Changed
- `MAX_CONTENT_LENGTH` 4 MB → 64 MB (headroom for the restore zip upload).

---

## [1.7.2] — 2026-06-02

### Added
- `proxmox-deploy.sh` now asks **where to store the template** (vztmpl storage) via a radiolist when there's more than one option — same behavior as the rootfs storage selection. Auto-selects if there's only one; falls back to `local` if none.

### Changed
- README: "Future updates" highlights the web UI update (`/admin/update`) as recommended; CLI becomes the alternative/recovery path.

---

## [1.7.1] — 2026-06-02

### Changed
- Version bump to validate the web UI self-update (`/admin/update`) end to end. No functional change.

---

## [1.7.0] — 2026-06-02

### Added
- **Self-update from the web UI** (`/admin/update`, admin only): shows the current version vs. the latest GitHub release and updates with one click. A badge in the Admin menu signals a new version. The page tracks progress (polling `/admin/update/status`) and reloads on completion.
  - Isolated privileged execution: the app (user `spool`, non-root) only triggers `sudo systemctl start --no-block spool-update.service` — **a fixed command, no browser-supplied arguments**. The oneshot runs as root and calls `update-lxc.sh --latest-release`, which resolves the latest tag **on the server**. Minimal `sudoers` rule in `/etc/sudoers.d/spool-update`.
  - New files: `deploy/spool-update.service`, `deploy/sudoers-spool-update`.
- `update-lxc.sh --latest-release`: resolves and installs the latest published release (aborts if the GitHub API fails, without falling back to `main`).

### Changed
- `setup-inside.sh` and `update-lxc.sh` provision the oneshot + sudoers (idempotent) and install the `sudo` package.

---

## [1.6.3] — 2026-06-02

### Fixed
- **Root cause** of the install returning to the prompt: the `pick_template_storage` function ended with `[ -z "$TMPL_STORAGE" ] && TMPL_STORAGE="local"`. When the storage **was found** (success path) the test returned 1, the function returned 1, and `set -e` aborted the script — right after the domain step. Replaced with an `if`. Same pattern fixed in `pick_storage` (`&& die` on the last line).

---

## [1.6.2] — 2026-06-02

### Fixed
- `proxmox-deploy.sh` died silently (returned to the prompt with no message) when any command failed under `set -e`. There's now a global error handler (`set -E` + `trap ... ERR`) that prints **the failing line and command** and offers to destroy a half-created container. This makes the cause visible for diagnosis.

---

## [1.6.1] — 2026-06-02

### Fixed
- `proxmox-deploy.sh` aborted silently right after the host checks (returned to the prompt) when run via `curl ... | bash`: `stdin` was the script pipe and the first `whiptail` dialog failed under `set -e`. It now reconnects `stdin` to `/dev/tty` when available, working both with `bash -c "$(curl ...)"` and `curl ... | bash`.

### Changed
- `proxmox-deploy.sh` translated to English (comments, `whiptail` dialogs, messages and final summary). Logic unchanged.

---

## [1.6.0] — 2026-06-02

### Added
- **Proxmox installer** (`deploy/proxmox-deploy.sh`) in the Proxmox Helper Scripts style: runs on the PVE host, asks CTID/hostname/network/resources/URL via whiptail, creates the Debian 12 LXC (unprivileged, nesting) and installs everything. One-liner:
  ```bash
  bash -c "$(curl -fsSL https://raw.githubusercontent.com/iscarelli/spool-control/main/deploy/proxmox-deploy.sh)"
  ```
  No domain → direct access `http://IP:8001` (`SECURE_COOKIES=0`); with a domain → `SECURE_COOKIES=1`.

### Fixed
- `setup-inside.sh` didn't copy `VERSION` or `translations.py` — a fresh install broke at boot (`app.py` reads both). Now it copies the full set (same as `update-lxc.sh`).

### Changed
- `setup-inside.sh` parameterizable by environment: `DOMAIN`, `APP_BASE_URL`, `SECURE_COOKIES`, `USE_BR_MIRROR`, `ADMIN_DEFAULT_PASS`. Can run via `bash <(curl -fsSL .../setup-inside.sh)`.
- README: deploy rewritten around the automatic installer; GitHub token references removed.

---

## [1.5.0] — 2026-06-02

### Security (hardening for internet exposure)
- **CSRF**: global protection (Flask-WTF) on all POSTs. Token delivered via `<meta>`/hidden input and the `X-CSRFToken` header in fetch.
- **SECRET_KEY required**: the app refuses to start in production without `SECRET_KEY` (prevents session forgery with a default key).
- **Spool detail now requires login** (`/spools/<id>`): it was public before and, with sequential IDs, allowed enumerating the whole stock (prices, locations, history). The QR redirects to login when needed.
- **Login throttle**: per-IP block after 10 failures in 15 min (anti brute-force), with a `login_failures` table.
- **Security headers**: Content-Security-Policy, X-Frame-Options, X-Content-Type-Options, Referrer-Policy and HSTS (over HTTPS).
- **ProxyFix**: real client IP behind Traefik (correct auditing/throttling).
- **MAX_CONTENT_LENGTH** of 4 MB and SVG removed from logo uploads (prevents stored XSS).
- **Open redirect protection** on the login `next` parameter.

### Infrastructure
- Deploy without a GitHub token — the repository is public, anonymous clone; `.gh_token` removed from the server.
- Firewall (nftables) on the LXC: port `:8001` reachable only by Traefik and locally (no longer exposed on the LAN over plain HTTP).
- VMID 117 added to the CasaMMD1 node backup job.

---

## [1.4.8] — 2026-06-02

### Fixed
- Queue message uses correct singular/plural: "1 spool added" vs "N spools added/removed".

---

## [1.4.7] — 2026-06-02

### Added
- The "All" button on the spool list becomes a toggle: if all visible ones are already queued, remove all; otherwise add all.
- Success flash now shows as a top-center toast that auto-dismisses in 3 seconds.

---

## [1.4.6] — 2026-06-02

### Added
- "New material..." option in the filament form's material dropdown — allows registering types not listed (same pattern already used for brands).

---

## [1.4.1] — 2026-06-02

### Fixed
- The navbar spool icon disappeared in light mode — replaced the inline `filter:invert(0.9)` with a `.brand-icon` class controlled by theme via CSS.
- Even thicker donuts: stroke-width 15, viewBox 50×50, cx/cy 25 — inner hole ~36% of the outer diameter, closer to the visual reference.

---

## [1.4.0] — 2026-06-02

### Added
- **Dark/Light mode**: navbar toggle, preference saved in localStorage, no flash on load.
- **i18n PT/BR → EN**: translation infrastructure in `translations.py`, PT|EN switcher in the navbar, `/lang/pt` and `/lang/en` routes, navigation and list strings translated.
- CSS design tokens for light mode (`[data-bs-theme="light"]`).

### Changed
- Even thicker donuts: stroke-width 9, viewBox 44×44, cx/cy 22 — outer diameter kept.
- Donut track adapts to the theme via the `.donut-track` class and `var(--sc-border)`.
- "+ New Filament" and "+ New Spool" buttons: `btn-outline-primary` (outlined green) — more subtle.
- Inline weighing button: `btn-outline-secondary` instead of `btn-outline-dark`.
- Reusable Jinja donut macro across the 3 main templates.

---

## [1.3.1] — 2026-06-02

### Added
- Stock donut in the filament detail page title (`/filaments/<id>`).
- Per-spool donuts in the spool listing within the filament detail.
- Clicking anywhere on the row opens the detail (filaments and spools).
- Inline weighing modal in the spool listing: records weight without leaving the page, updates the donut and weight instantly.
- "Queue: All" button in the spool listing: adds all visible spools to the print queue.
- `POST /label-queue/add-all` route to enqueue multiple spools at once.
- AJAX support on the weighing endpoint (`X-Requested-With: XMLHttpRequest` → JSON response).

### Changed
- Removed the aggregate donut from the filament listing title (now shown on each filament's detail).
- Donuts with thicker stroke (stroke-width 6, viewBox 40×40) — outer diameter kept.
- Removed the progress bar from the spool listing in the filament detail (replaced by a donut).

---

## [1.3.0] — 2026-06-02

### Added
- Full design system: native Bootstrap 5.3 dark mode (`data-bs-theme="dark"`) with a slate/green palette.
- Inter font (Google Fonts) for the whole UI; Fira Code for the version badge.
- CSS design tokens (`--sc-bg`, `--sc-surface`, `--sc-accent`, etc.) as the theming base.
- Navbar with an active-page indicator (`.sc-active`) per Flask endpoint.

### Changed
- Navbar: refined layout, gap between items, dropdowns with rounded borders and shadow.
- Tables: header with uppercase 0.7rem typography + letter-spacing; `#111827` background.
- Buttons: revised palette — green primary, slate secondary, subtle danger/warning.
- Alerts: translucent colored background instead of solid.
- Cards: `#1E293B` surface, `#334155` border, 10px border-radius.
- Version badge: monospaced, fixed at the bottom-right corner.
- "+ New Filament" and "+ New Spool" buttons: `btn-primary` (green) instead of `btn-dark`.

---

## [1.2.1] — 2026-06-02

### Changed
- Label QR code: ECC raised from M (15%) to Q (25%) — more robust scanning for the future physical station with the GM861-LED.

---

## [1.2.0] — 2026-06-02

### Added
- Donut chart (SVG) in the filament list: shows remaining vs. nominal stock across all active spools, using the filament color.
- Aggregate donut in the filament list title, showing the total available-stock percentage across all filaments.
- Donut chart (SVG) in the spool list: shows each spool's remaining ratio, using the filament color.
- The deploy script (`update-lxc.sh`) now copies `CHANGELOG.md` to the server on each update.

### Changed
- Filament list: removed the color swatch before Family (replaced by the donut).
- Spool list: removed the color swatch and progress bar (replaced by the donut).

---

## [1.1.0] — 2026-06-02

### Added
- Global navbar search (`/search`) + instant client-side filter on the filament and spool lists.
- Sortable columns on the lists (click the header, ⇅/↑/↓ icon).
- Label print queue: add/remove spools, count badge in the menu, print all to PDF, clear queue.
- Automatic queue prompt when creating a spool or changing location.
- Quick weigh (`/weigh`): SP-XXXX code + gross weight → net computed automatically.
- Brand logos: download via the Google Favicon API + manual upload (Admin → Brands).
- Brand dropdown in the filament form ordered by usage (in-use first, then others, + new brand).
- Configurable label size (width × height mm) in Admin → Settings.
- Color preview + direct "Edit color / filament" link in the spool edit form.
- The filament can be changed when editing a spool (changes material, color, brand).
- Filament list: Material, Brand and Family are links that filter the spool list.
- Spool list: print-queue button (shows state) + inline edit button.
- Duplicate-filament button (copies fields only, no spools, opens editing).
- Remove-filament button (enabled only with no spools; tooltip explains when disabled).
- `?next=` flow in filament editing: saving the color returns to the spool screen.
- SP-XXXX code shown in the spool edit form title.
- Custom kitchen-scale SVG icon (Bootstrap Icons has no scale).
- Spool SVG icon as favicon and navbar logo.
- Version badge fixed at the bottom-right corner.

### Fixed
- `bi-balance-scale` doesn't exist in Bootstrap Icons 1.11.3 — replaced with a custom SVG.
- `cp -r templates` created `templates/templates/` in update-lxc.sh — fixed to `cp -r templates/.`.
- Tooltip on a `disabled` button — the native `title` doesn't fire; replaced with a Bootstrap tooltip (`data-bs-toggle`).
- `d-flex` in `<td>` caused a white bar in the filament list — removed.
- `--preload` added to gunicorn to avoid a bootstrap race condition with 2 workers.
- `INSERT OR IGNORE` in the admin bootstrap to avoid errors with multiple workers.
- Sort icons invisible in the dark header — `color:inherit` instead of `text-muted`.

## [1.0.0] — 2026-06-02

First production release.

### Features
- Filament registry (material, brand, family, color, diameter).
- Brand dropdown with automatic logos (Google Favicon API) and manual upload.
- Expanded material list (~45 types), ordered by the ones registered in the system.
- Multiple spools per filament with tare by spool model or custom.
- Weighing workflow: gross − tare = net, with history.
- Quick weigh (`/weigh`): SP-XXXX code + gross weight, without navigating to the spool.
- 60×40mm thermal PDF labels with QR code (no weight printed).
- Batch label print queue with a count badge in the menu.
- Automatic queue prompt when creating a spool or changing location.
- Reports: by material, by location, low stock, weight history.
- Instant client-side filter and sortable columns on listings.
- Global navbar search (`/search`).
- Flask authentication with admin/viewer roles.
- Public per-spool page (`/spools/<id>`) — QR code target, no login.
- Admin: users, brands/logos, settings (base URL, stock thresholds).

### Deploy
- Debian 12 LXC on Proxmox.
- Gunicorn with `--preload` (2 workers, avoids a bootstrap race condition).
- Traefik via the Proxmox Provider (LXC Notes) + Let's Encrypt DNS challenge.
- Scripts: `setup-inside.sh` (install), `update-lxc.sh` (update), `seed_brands.py` (logos).
