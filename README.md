<img src="https://raw.githubusercontent.com/slgobinath/safeeyes/master/safeeyes/platform/icons/hicolor/64x64/apps/io.github.slgobinath.SafeEyes.png" align="left">

# Safe Eyes (Personal Fork)

This is my personal fork of [Safe Eyes](https://github.com/slgobinath/safeeyes), a break reminder application designed to help reduce eye strain, originally created by Gobinath Loganathan and developed by its contributors.

I'm adapting Safe Eyes to my own daily routine while continuing to incorporate fixes and improvements from upstream. I maintain this fork primarily for my personal use and have no plans for a wider release or separate packaged distribution. I've made the repository public so anyone interested can explore the changes, clone the fork, and adapt it to their own needs.

The customized version lives on the `personal` branch, while `master` mirrors the original project. Use the following command to clone the customized version.

```bash
git clone --branch personal https://github.com/InvictusNavarchus/safeeyes.git
```

For daily use, follow the [personal fork installation guide](docs/personal-fork.md#building-and-installing-the-personal-fork). The [maintenance guide](docs/personal-fork.md) also describes how I maintain compatibility with upstream.

The About dialog and `safeeyes --version` show the installed personal Git version and its upstream baseline.

To use only short breaks, turn off **Enable long breaks** in the **Long Breaks** section of Settings and apply the change. You can turn long breaks back on later with your configured exercises intact.

## Upstream Safe Eyes

The badges, package sources, and project information below refer to the original Safe Eyes project. For official releases and general Safe Eyes information, visit the [upstream repository](https://github.com/slgobinath/safeeyes).

[![Release](https://img.shields.io/github/v/release/slgobinath/safeeyes)](https://github.com/slgobinath/safeeyes/releases)
[![PyPI version](https://badge.fury.io/py/safeeyes.svg)](https://badge.fury.io/py/safeeyes)
[![Debian](https://badges.debian.net/badges/debian/unstable/safeeyes/version.svg)](https://packages.debian.org/unstable/safeeyes)
[![AUR](https://img.shields.io/aur/version/safeeyes)](https://aur.archlinux.org/packages/safeeyes)
[![Flathub](https://img.shields.io/flathub/v/io.github.slgobinath.SafeEyes)](https://flathub.org/apps/details/io.github.slgobinath.SafeEyes)
[![Translation status](https://hosted.weblate.org/widgets/safe-eyes/-/translations/svg-badge.svg)](https://hosted.weblate.org/engage/safe-eyes/?utm_source=widget)
[![Awesome Humane Tech](https://raw.githubusercontent.com/humanetech-community/awesome-humane-tech/main/humane-tech-badge.svg?sanitize=true)](https://github.com/humanetech-community/awesome-humane-tech)

Protect your eyes from eye strain using this simple and beautiful, yet extensible break reminder.

[![Star History Chart](https://star-history.dera.page/svg?repos=slgobinath/safeeyes&type=date&legend=top-left)](https://star-history.dera.page/#slgobinath/safeeyes&type=date&legend=top-left)

Visit the official site: https://slgobinath.github.io/safeeyes/ for more details.

## Safe Eyes command-line arguments

```text
Usage:
  safeeyes [OPTION…]

Help Options:
  -h, --help                 Show help options
  --help-all                 Show all help options
  --help-gapplication        Show GApplication options

Application Options:
  -a, --about                show the about dialog
  -s, --settings             show the settings dialog
  -t, --take-break           take a break now
  -b, --short-break          take a short break now
  -l, --long-break           take a long break now
  -d, --disable              disable the currently running Safe Eyes instance
  -e, --enable               enable the currently running Safe Eyes instance
  -q, --quit                 quit the running Safe Eyes instance and exit
  --status                   print the status of running Safe Eyes instance and exit
  --debug                    start Safe Eyes in debug mode
  --version                  show program's version number and exit
```

## Installation guide

To install or update this personal fork, follow the [local installation procedure](docs/personal-fork.md#building-and-installing-the-personal-fork). The packaged installation options below provide upstream Safe Eyes.

Safe Eyes is available on the official repositories of many popular the distributions.

<a href="https://repology.org/project/safeeyes/versions">
    <img src="https://repology.org/badge/vertical-allrepos/safeeyes.svg" alt="Packaging status" align="right">
</a>

It is also available in Ubuntu PPA, Arch AUR and Python PyPI. You can choose any installation source and install on any Linux system with Python 3.


### Ubuntu, Linux Mint and other Ubuntu Derivatives

The [Official PPA for Safe Eyes](https://launchpad.net/~safeeyes-team/+archive/ubuntu/safeeyes) hosts the latest (as much as allowed by dependencies) version of Safe Eyes **for Ubuntu 22.04 and above**. 
```bash
sudo add-apt-repository ppa:safeeyes-team/safeeyes
sudo apt update
sudo apt install safeeyes
```

On older versions of Ubuntu, an older version of Safe Eyes is available on the official repositories.
```bash
sudo apt install safeeyes
```

### Arch

```bash
yay -S safeeyes
```

### Gentoo

```bash
sudo emerge -av x11-misc/safeeyes
```

### Debian

```bash
sudo apt-get install safeeyes
```
Since the version on the official Debian repository is outdated, please consider downloading and manually installing the latest .deb package from [GitHub Releases](https://github.com/slgobinath/safeeyes/releases/latest).

### Fedora

The [official COPR build](https://copr.fedorainfracloud.org/coprs/apandada1/safeeyes/) for safeeyes hosts the latest version.
```
sudo dnf copr enable apandada1/safeeyes
sudo dnf install safeeyes
```

Alternatively, you can download the prebuilt RPM package from [GitHub Releases](https://github.com/slgobinath/safeeyes/releases/latest).

For smart pause plugin in X11, you may have to install the latest xprintidle from: [alonid/xprintidle](https://copr.fedorainfracloud.org/coprs/alonid/xprintidle/). This is not required for Wayland.

### OpenSUSE Tumbleweed

```bash
sudo zypper refresh
sudo zypper install safeeyes
```

### Alpine Linux

```bash
sudo apk add safeeyes
```

### Chrome OS
[Enable the Linux container](https://support.google.com/chromebook/answer/9145439?hl=en) (which is actually Debian), and install Safe Eyes with
```
sudo apt install safeeyes
```
Since the version on the official Debian repository is outdated, please consider downloading and manually installing the latest .deb package from [GitHub Releases](https://github.com/slgobinath/safeeyes/releases/latest).

While no tray icon is available, if you run the app, it will function in the background and will show breaks as usual. You can also change the settings by clicking on the Safe Eyes icon from the menu while the app is running, or by running the command `safeeyes -s`.

### Flatpak
**Warning**: Many plugins and features don't work well in the flatpak. We recommend that you use one of the native packages listed above. Flatpak-only bugs should be reported at https://github.com/flathub/io.github.slgobinath.SafeEyes.
```bash
flatpak install flathub io.github.slgobinath.SafeEyes
```

### Other Linux & Run from source

Ensure to meet the following dependencies:

- `gir1.2-notify-0.7`
- `gir1.2-gtk-4.0`
- `ffmpeg` or `pipewire` (any of them works)
- `python3` (>= 3.11.0)
- `python3-gi`
- `python3-babel`
- `python3-croniter`
- `python3-packaging`
- `python3-xlib` (required on x11)
- **Optional**: Either `python3-pywayland` (provides smartpause in Wayland) or `xprintidle` (provides smartpause in x11).

**To install Safe Eyes from PyPI:**

```bash
sudo pip3 install safeeyes
```

After installation, restart your system to update the icons,

**To run from source:**

```bash
git clone https://github.com/slgobinath/safeeyes.git
cd SafeEyes
python3 -m safeeyes
```

Safe Eyes installers install the required icons to `/usr/share/icons/hicolor`. When you run Safe Eyes from source without, some icons may not appear.

Note that on Wayland, this may still not be enough to get window icons working properly, as Wayland requires the .desktop file to match the running application, which is hard to do when running from source. If at all possible, prefer using an installed package.


### Install in a virtual environment

Some Linux systems like CentOS do not have matching dependencies available in their repository (of course you can use the flatpak there). In such systems, you can install and use Safe Eyes in a Python virtual environment.

1. Install the necessary dependencies for CentOS 7

    ```bash
    sudo yum install python3-devel cairo cairo-devel cairomm-devel libjpeg-turbo-devel pango pango-devel pangomm pangomm-devel gobject-introspection-devel cairo-gobject-devel
    ```

2. Create a virtual environment in your home folder

    ```bash
    mkdir ~/safeeyes
    cd ~/safeeyes/

    python3 -m venv venv
    source venv/bin/activate
    pip3 install safeeyes
    ```

3. Start Safe Eyes from the terminal

    ```bash
    cd ~/safeeyes & source venv/bin/activate
    python3 -m safeeyes
    ```

For more details, please check the issue: [#329](https://github.com/slgobinath/safeeyes/issues/329)

This method has the same caveats about icons/window icons as running from source.

## Features

- Remind you to take breaks with exercises to reduce RSI
- Optionally remember the next exercise, consecutive skipped breaks and health statistics between restarts
- Disable keyboard during breaks
- Persistent preparation countdown with a progress bar, a collapsible timer, a **Take a break now** action, and a **Postpone** action when postponement is allowed. On KDE Plasma and other supported Wayland desktops, installing GTK4 Layer Shell enables a floating, always-on-top overlay that does not take keyboard focus. Otherwise the countdown appears in a regular window. **Prepare for a break now** in the tray menu starts the next break's preparation period manually.
- Smart pause if system is idle
- Multi-screen support
- Customizable user interface
- Select **Take a break now** in the tray menu to start a short break immediately. If only long breaks are available, it starts a long break.
- Middle-click the tray icon to start a short break
- Command-line arguments to control the running instance
- Customizable using plug-ins

## Third-party Plugins

Thirdparty plugins are available at another GitHub repository: [safeeyes-plugins](https://github.com/slgobinath/safeeyes-plugins). More details about how to write your own plugin and how to install third-party plugin are available there.

## Local development

When adding new translatable strings in the source code, make sure to run `python validate_po.py --extract` to add them to the translation template. You will need to install `python3-polib` for this.

Examples for translatable strings are `_("This is a string")` in Python code, or `<property name="label" translatable="yes">This is a label</property>` in Glade/xml files.

To ensure the new strings are well-formed, you can use `python validate_po.py --validate`.

To ensure that the coding and formatting guidelines are followed, install [ruff](https://docs.astral.sh/ruff/) and run `ruff check` and `ruff format --check` to check for issues, as well as `ruff check --fix` and `ruff format` to autofix them.

To ensure that any types are correct, install [mypy](https://github.com/python/mypy) and run `mypy safeeyes`.

To ensure that the tests still pass, install [pytest](https://docs.pytest.org/en/stable/) and run `pytest`.

The last four checks are also run in CI, so a PR must pass all the tests for it to be mmerged.

It is also possible to use dependency groups to install the needed dependencies. When using a new enough version of pip, run `pip install --group types` to install all dependencies to run the type check.
The available dependency groups can be found in the `pyproject.toml` file.

## How to Release?

The following is the original project's release process, retained for reference. Upstream synchronization for this fork is described in the [personal fork maintenance guide](docs/personal-fork.md).

0. Run `update-po.sh` to generate new translation files (which will be eventually updated by translators). Commit and push the changes to the master branch.
1. Checkout the latest commits from the `master` branch
2. Run `python3 -m safeeyes` to make sure nothing is broken
3. Update the Safe Eyes version. Run `./update-version.sh "version.number.number" "New version with shiny new feature"`. 
To manually change the version number, update the following places (Open the project in VSCode and search for the current version):
    - [pyproject.toml](https://github.com/slgobinath/safeeyes/blob/master/pyproject.toml#L4)
    - [pyproject.toml](https://github.com/slgobinath/safeeyes/blob/master/pyproject.toml#L35)
    - [io.github.slgobinath.SafeEyes.metainfo.xml](https://github.com/slgobinath/safeeyes/blob/master/safeeyes/platform/io.github.slgobinath.SafeEyes.metainfo.xml#L56)
4. Update the [changelog](https://github.com/slgobinath/safeeyes/blob/master/debian/changelog) (for Ubuntu PPA release). *This is automated* if you use the `./update-version.sh` script mentioned above, but you may want to manually add more lines to describe what's new in this release.
5. Commit the changes to `master`
6. Create a pull-request from `master` to `release`
7. Merge the PR to release **with merge commit** (Important to merge with merge commit)

## How you can help improving translation of Safe Eyes

First check if translations for your language are already available on [Weblate](https://hosted.weblate.org/engage/safe-eyes/), which is the cloud based translation platform we use. 

<a href="https://hosted.weblate.org/engage/safe-eyes/"><img src="https://hosted.weblate.org/widget/safe-eyes/horizontal-auto.svg" alt="Translation status"></a>

- If the language is already there, feel free to add new translations or improve the existing ones.
- If it is not there, please [open an issue](https://github.com/slgobinath/safeeyes/issues) in Github so that we can add your language to Weblate.

## License

GNU General Public License v3
