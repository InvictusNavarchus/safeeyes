# Personal fork maintenance

The personal fork exists to adapt Safe Eyes to individual needs while continuing to benefit from upstream bug fixes, patches, and new features. Keeping the differences small and well documented reduces the effort required for future updates.

## Repository and branches

| Remote | Repository | Purpose |
| --- | --- | --- |
| `upstream` | [slgobinath/safeeyes](https://github.com/slgobinath/safeeyes) | Original project |
| `origin` | [InvictusNavarchus/safeeyes](https://github.com/InvictusNavarchus/safeeyes) | Personal fork |

| Branch | Purpose | Tracking branch |
| --- | --- | --- |
| `master` | Clean mirror of upstream development | `upstream/master` |
| `personal` | Customized, daily-use version | `origin/personal` |
| `feature/*` | Optional temporary branches for substantial customizations | Corresponding branch on `origin`, if published |
| `sync/*` | Temporary branches for integrating and testing upstream updates | Optional |

The mirror and personal branches have already been set up. Maintain the following repository-local Git configuration when setting up another checkout.

```bash
git config --local remote.pushDefault origin
git branch --set-upstream-to=upstream/master master
git branch --set-upstream-to=origin/personal personal
```

By default, `git fetch` and `git pull` follow the current branch's tracking remote. They use `upstream` on `master` and `origin` on `personal`. `git push` defaults to `origin`, assuming the usual `push.default=simple` configuration. Fetch upstream explicitly when planning an update from `personal`.

Keep personal commits off `master`. Preserve integration history by merging upstream into `personal`. Rebasing a growing stack of personal commits can replay conflicts at multiple commits and rewrites published history. A merge retains the previous integration as an ancestor, giving Git a more recent common base on subsequent updates.

## Building and installing the personal fork

Use uv to install Safe Eyes from the local checkout into its own persistent Python environment. This is the recommended daily-use installation on Fedora and replaces an existing uv-managed Safe Eyes installation.

### Prerequisites

Install Git, uv, Python 3.11 or newer, and the native libraries and build tools required by Safe Eyes. On Fedora, install the system dependencies if needed.

```bash
sudo dnf install gcc gobject-introspection-devel cairo-gobject-devel \
  pkgconf-pkg-config python3-devel gtk4 libnotify gettext
```

These packages provide GTK, the native dependencies for building PyGObject and Pycairo, desktop notifications, and `msgfmt` for compiling Safe Eyes' translations. uv installs the Python package dependencies automatically. For other distributions, see the [PyGObject installation instructions](https://pygobject.gnome.org/getting_started.html).

For the persistent preparation overlay on KDE Plasma Wayland, install the native [GTK4 Layer Shell](https://github.com/wmww/gtk4-layer-shell) runtime and introspection package:

```bash
sudo dnf install gtk4-layer-shell
```

The countdown also works in a regular GTK window when the library or the compositor's layer-shell protocol is unavailable.

### Install or update

Run the following commands from the repository root to select the daily-use branch and install its current source. If Safe Eyes is running, quit it first from the tray menu or with `safeeyes --quit`.

```bash
git switch personal
uv tool install .
```

The `.` selects the local checkout. uv builds and installs the package, replacing the previous uv-managed installation as needed. uv selects a compatible Python interpreter automatically. The `safeeyes` executable is available at `~/.local/bin/safeeyes` with the default uv configuration. If that directory is missing from your `PATH`, run `uv tool update-shell` and open a new terminal.

Repeat the installation command after making and verifying changes or integrating an upstream update. uv rebuilds local source directories explicitly passed on the command line, even when the application version is unchanged. Normal reinstalls retain the user's settings and data in `$XDG_CONFIG_HOME/safeeyes` (usually `~/.config/safeeyes`). See the [uv caching documentation](https://docs.astral.sh/uv/concepts/cache/).

For the optional Wayland Smart Pause and Health Stats dependencies, use `uv tool install '.[wayland,healthstats]'` in place of the installation command. Include the same extras on subsequent reinstalls. Some optional plugins also need native dependencies, such as `wayland-devel` when building PyWayland on Fedora or `ffplay` or `pw-play` for audible alerts.

### Verify the installation

```bash
git rev-parse --short HEAD
command -v safeeyes
uv tool list
safeeyes --version
```

For an installed build, `safeeyes --version` and the About dialog show the personal version captured during packaging, along with the upstream application version. Compare the installed revision with the checkout to verify the installation.

Start Safe Eyes with `safeeyes` or from the application launcher. The application registers its desktop entries and icons when launched. Open Settings and verify that **Enable long breaks** is available in the **Long Breaks** section. Confirm that disabling it leaves only short breaks scheduled.

### Roll back to a known-good revision

Use a previously verified personal tag to restore an earlier version. Before rolling back across configuration changes, back up the user settings and data. With a clean checkout, quit Safe Eyes and run the following commands, replacing `personal/v0.1.0` with an existing known-good tag.

```bash
git switch --detach personal/v0.1.0
uv tool install .
```

Include any optional extras you normally install. After installation succeeds, run `git switch personal` to return the development checkout to the latest local customizations. The installed package remains at the restored revision. Launch Safe Eyes and verify the restored behavior.

## Personal versioning and tags

The fork uses independent [Semantic Versioning](https://semver.org/) with annotated Git tags named `personal/vMAJOR.MINOR.PATCH`. Start with `personal/v0.1.0` for the first meaningful, tested personal customization. Move to `personal/v1.0.0` when the personal workflow is sufficiently stable.

| Version increment | Personal fork changes |
| --- | --- |
| Major | Breaking changes to established behavior or configuration once the fork is stable |
| Minor | New features and enhancements |
| Patch | Bug fixes and maintenance updates |

During initial development (`0.y.z`), behavior and configuration may still evolve between minor versions. Choose version increments according to the impact on the personal fork, including when integrating upstream changes. Upstream updates are selective and may be skipped when they offer little benefit to the personal workflow.

Preserve upstream release tags such as `v3.7.0` and retain upstream application version metadata, including the version in `pyproject.toml`. The personal tag records the fork's own version independently of its upstream baseline. Git history records which upstream changes have been integrated. The `personal/` prefix prevents collisions between personal and upstream tags, which share the same Git tag namespace across branches.

The build captures `git describe --tags --match 'personal/v*' --dirty` in the installed package. A build at a personal tag displays its version, an untagged commit includes the commit count and abbreviated hash, and tracked changes add `-dirty`. Builds without Git or a reachable personal tag display the upstream version. Reinstall after changing the checkout or creating a personal tag to update the displayed version.

Tag committed, verified milestones after meaningful customizations or upstream integrations, or before a substantial change when the current version is worth preserving as a rollback point. Routine commits, documentation updates, and experimental work generally need no tag. Publish selected personal tags to `origin` so known-good revisions are accessible from another checkout.

After verifying the commit at the tip of `personal` is ready for the first milestone, create and publish the tag.

```bash
git tag -a personal/v0.1.0 personal -m "First stable personal milestone"
git push origin refs/tags/personal/v0.1.0
```

Push specific tags to avoid publishing all fetched upstream tags via `git push --tags`. Keep published tag references stable. GitHub Releases, public packages, and binary distribution are unnecessary for the fork's personal-use goals. The inherited release workflow is intended for upstream releases and should remain separate from personal tagging.

## Designing customizations

Choose the simplest extension mechanism that satisfies the actual requirements.

| Approach | Relative risk of Git merge conflicts |
| --- | --- |
| Existing application settings | None |
| User CSS overrides | None |
| Independent user plugins | None |
| New, isolated Python modules with small integration points | Low |
| Changes to upstream application functions | Moderate |
| Rewriting or extensively refactoring upstream components | High |

Settings, CSS, and plugins can still encounter runtime compatibility problems after an upgrade. Keep them backed up or versioned separately when they live outside the fork.

### Safe Eyes extension mechanisms

Safe Eyes uses `$XDG_CONFIG_HOME/safeeyes`, defaulting to `~/.config/safeeyes`, as its user configuration directory.

- Settings are stored in `safeeyes.json` under that directory. Prefer user settings over changes to bundled defaults where appropriate.
- A custom stylesheet can be placed at `style/safeeyes_custom_style.css`. Safe Eyes loads it at a higher GTK style-provider priority than the bundled stylesheet. See [utility.py](../safeeyes/utility.py) and [safeeyes.py](../safeeyes/safeeyes.py).
- User plugins live under `plugins/` in the configuration directory. Each plugin needs a unique ID and its own `plugin.py` and `config.json`. Bundled plugins take precedence over user plugins with the same ID. See [plugin_manager.py](../safeeyes/plugin_manager.py) and the [upstream plugin repository](https://github.com/slgobinath/safeeyes-plugins).
- The plugin manager exposes lifecycle callbacks such as `on_pre_break`, `on_start_break`, `on_stop_break`, `on_countdown`, and `update_next_break`. It also supports break-screen widgets through `get_widget_title` and `get_widget_content`. Verify the current interface as needed.

When a change requires modifying core behavior, consider placing substantial personal logic in its own module and calling it through a small change to the relevant upstream code. For example, a custom scheduling policy could live in a dedicated module with a narrow integration point in `core.py`. Introduce modules only when the implementation benefits from that separation.

Historically, `safeeyes.py`, `utility.py`, `ui/settings_dialog.py`, and `ui/break_screen.py` within the `safeeyes/` package have received recurring upstream changes. Be particularly careful around the break lifecycle, native display integration, keyboard handling, configuration migrations, and plugin loading. Release `v3.7.0`, for example, includes an X11 keyboard-release fix that a rewritten break screen would need to preserve.

## Preparing for conflicts

Keep one reason for change per commit. Document the purpose of personal behavior and its upstream integration points. Avoid broad formatting changes, unnecessary renames, and unrelated dependency upgrades while implementing features. If upstream later provides equivalent functionality, consider retiring the corresponding personal patch.

Enable Git's recorded conflict resolution locally to help with repeated conflicts.

```bash
git config --local rerere.enabled true
git config --local rerere.autoupdate false
```

Git can reuse a previous resolution when it encounters the same conflict. Leaving automatic staging disabled allows each reused resolution to be inspected. The `zdiff3` conflict style, already configured on the development machine, includes the common ancestor in conflict markers to help identify the intent of each side. Set it locally on another machine if desired.

```bash
git config --local merge.conflictStyle zdiff3
```

Resolve conflicts by understanding both versions and the common ancestor. Preserve relevant upstream changes, adapt personal behavior to the new implementation, and review automatic resolutions. Avoid blanket acceptance of either side. See the [Git rerere documentation](https://git-scm.com/docs/git-rerere) and [Git merge documentation](https://git-scm.com/docs/git-merge).

## Integrating an upstream release

Prefer stable upstream releases for the daily-use version. Consider unreleased changes when a specific fix or feature justifies the extra testing. Start with a clean working tree and committed personal changes.

### 1. Fetch and update the clean mirror

```bash
git fetch upstream --tags
git switch master
git merge --ff-only upstream/master
git push origin master
```

The fast-forward requirement prevents an accidental merge into the clean mirror. Investigate any divergence before proceeding.

### 2. Select an update and preview conflicts

Set `release_tag` to the chosen upstream release tag (replace `vX.Y.Z` with a real tag from upstream).

```bash
release_tag=vX.Y.Z
git log --oneline "personal..$release_tag"
git merge-tree --write-tree --name-only personal "$release_tag"
```

`git merge-tree` previews the merge without changing the working tree or index. Exit status 0 indicates a clean merge, 1 indicates conflicts, and other values indicate errors. A clean merge can still introduce behavior changes that require testing. See the [Git merge-tree documentation](https://git-scm.com/docs/git-merge-tree).

### 3. Merge on a temporary integration branch

```bash
git switch personal
git switch -c "sync/$release_tag"
git merge --no-ff --no-commit "$release_tag"
```

Resolve conflicts and stage the resolved files explicitly. If the update needs to be abandoned during the merge, run `git merge --abort`.

### 4. Review and verify

Once the merge is staged, compare the proposed version with the upstream release and check for unresolved problems.

```bash
git status
git diff --cached "$release_tag"
git diff --cached --check
```

The diff against the release shows the differences that the personal version would retain. Review it against the customization record below. An ordinary Git merge cannot detect semantic conflicts, such as an upstream scheduling change that invalidates a personal postponement policy without touching the same lines.

Run the existing pytest suite under `safeeyes/tests/` after installing the appropriate development and system dependencies. Follow the [upstream development instructions](../README.md#local-development) and relevant CI workflows for linting and type checking. Exercise affected application behavior manually when appropriate, including the relevant X11 or Wayland environment. Personal regression tests should cover meaningful changes that upstream tests do not exercise.

### 5. Promote the verified integration

Commit the completed merge on the synchronization branch with an explanation of any non-obvious conflict resolutions or retired personal patches. Then promote the verified result.

```bash
git switch personal
git merge --ff-only "sync/$release_tag"
git push origin personal
```

If `personal` has advanced during testing, reconcile those changes and verify the resulting integration before promoting it. The temporary branch can be deleted after promotion when it is no longer needed.

## Customization record

The fork started at upstream `v3.7.0`. As meaningful personal customizations are added, record their purpose, implementation location, upstream integration points, and relevant tests or manual verification steps here. During synchronization, check each entry for compatibility with the new upstream version and whether upstream has made the personal change unnecessary.

### Installed personal version

- `setup.py` embeds the personal Git description in the built package.
- `safeeyes/safeeyes.py` uses the embedded description for About and `--version`, with the upstream version available to plugins through their existing context.
- Verify a local installation against `git describe --tags --match 'personal/v*' --dirty` and check both version displays.

### Optional long breaks

The `long_breaks_enabled` setting defaults to `true`, including for older configurations that lack the key. Turning it off in Settings disables the long-break queue without deleting the configured exercises. The interval and duration controls are insensitive while long breaks are disabled.

- `safeeyes/model.py` omits the long-break queue when the setting is off, reusing the existing short-only scheduling behavior.
- `safeeyes/ui/settings_dialog.py` and `safeeyes/glade/settings_dialog.glade` expose the switch through the existing Apply, OK, Cancel, and Reset workflow.
- `safeeyes/core.py` and `safeeyes/plugins/trayicon/plugin.py` prevent manual requests for unavailable break types when long breaks are disabled.
- Regression tests in `safeeyes/tests/test_model.py` and `safeeyes/tests/test_core.py` cover disabling and restoring long breaks and manual requests while disabled.

### One-click manual breaks

**Take a break now** in the tray menu starts a short break without opening a submenu. If only long breaks are available, it starts a long break. Middle-click remains a short-break shortcut. The preparation overlay still starts the pending exercise.

### Persistent break preparation overlay

The Notification plugin displays a live countdown during **Time to prepare for a break**. It offers a progress bar, a compact view that can be expanded again, and a **Take a break now** action. The scheduler automatically starts the break when preparation expires.

When postponement is allowed, the expanded overlay also shows a **Postpone** button with the configured duration. Selecting it immediately ends preparation, waits for the configured postponement interval, and prepares for the same exercise again, consistent with postponing from the break screen. The consecutive skipping limit applies to postponements made from either screen.

- `safeeyes/ui/preparation_overlay.py` renders both views from the scheduler's monotonic timeout, using an anchored, non-keyboard-interactive layer-shell window on supported Wayland desktops. The fallback is an ordinary GTK window with desktop-managed placement and stacking.
- `safeeyes/layer_shell.py` and `safeeyes/__main__.py` preload the optional runtime before GTK so the Wayland shim can create a layer surface.
- `safeeyes/plugins/notification/plugin.py` waits for all pre-break plugin checks and the timeout to be armed before displaying the countdown. It closes the window and cancels refresh callbacks as the break lifecycle advances.
- `safeeyes/context.py` exposes the scheduler's preparation deadline and a request to start the pending break. `safeeyes/core.py` reads the actual GLib source ready time and wakes the existing preparation timer through the normal break-start path, including the configured plugin checks.
- `safeeyes/core.py` cancels the preparation timeout and reuses the scheduler's postponed-break path. The `on_postpone_preparation` plugin event closes the overlay, restores normal tray and idle-monitor behavior, and records the postponement in Limit Consecutive Skipping. The break-start and break-stop hooks are reserved for the actual break. Break-stop dispatch honors per-exercise plugin settings so the consecutive postponement count can reset when the required break completes.
- **Prepare for a break now** in the tray menu triggers the next scheduled break's preparation period early through the regular scheduler. It uses the configured notification duration and action, and the actual break follows the normal lifecycle.
- Regression tests cover the timeout deadline, countdown display, collapse and restore, early starts, expiry, cancellation, stale overlay actions, postponement, and the consecutive postponement limit. On KDE Plasma, verify a 60-second countdown appears at the bottom-right of the screen without stealing focus, remains visible in its compact state, expands, and closes when the scheduled break starts early or expires. Enable postponement and verify the duration label, immediate closure, and a fresh countdown for the same exercise after the delay.

### Remember break activity between restarts

The setting formerly called **Persist the internal state** retains the next exercise and activity stored by enabled plugins, including consecutive skips and health statistics. The settings dialog explains this behavior in a tooltip. It uses the existing `persist_state` configuration key and session file format.

- `safeeyes/model.py` restores the pending exercise by its saved name before initializing a fresh break sequence. Removed exercises fall back to the regular schedule. Break timing starts fresh, with a restored long break due by the next short break when short breaks are enabled.
- Regression tests in `safeeyes/tests/test_model.py` cover restoring short and long exercises, randomized order, and unavailable exercises.
- `safeeyes/plugins/healthstats/plugin.py` fills missing statistics with defaults and retains saved counters. If the saved reset time passed while Safe Eyes was closed, it rolls the previous counters into the historical totals. Regression tests in `safeeyes/tests/test_healthstats.py` cover restoration and reset behavior.
