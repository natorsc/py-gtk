# How to Package a Python and GTK 4 Application as an AppImage

This guide explains how to package an application built with [Python](https://www.python.org/) ([PyGObject](https://pypi.org/project/PyGObject/)), [GTK 4](https://www.gtk.org/), and [libadwaita](https://gnome.pages.gitlab.gnome.org/libadwaita/) into an [AppImage](https://appimage.org/).

> ℹ️ In the GNOME/GTK 4 ecosystem, [Flatpak](https://flatpak.org/) remains the officially recommended distribution format, as its runtimes already ship GTK 4, libadwaita, and PyGObject out of the box. AppImage is a useful alternative when you want to distribute a single portable executable without requiring Flatpak on the host system.

> ⚠️ **glibc compatibility**: build your AppImage on the **oldest** Linux distribution you intend to support (for example, Ubuntu 22.04 LTS), since binaries compiled against newer `glibc` versions will not run on systems with older versions.

## Prerequisites

Make sure your development environment already has Python, PyGObject, GTK 4, and libadwaita installed (see the Linux installation guide).

You will also need `wget` (or `curl`), `patchelf`, and `libglib2.0-dev-bin` (for `glib-compile-schemas`). On Ubuntu/Debian:

```bash
sudo apt install \
wget \
patchelf \
libglib2.0-dev-bin
```

Download [linuxdeploy](https://github.com/linuxdeploy/linuxdeploy/releases) (to automatically resolve `.so` dependencies) and [appimagetool](https://github.com/AppImage/appimagetool/releases) (to build the final AppImage):

```bash
wget -O linuxdeploy-x86_64.AppImage \
https://github.com/linuxdeploy/linuxdeploy/releases/download/continuous/linuxdeploy-x86_64.AppImage

wget -O appimagetool-x86_64.AppImage \
https://github.com/AppImage/appimagetool/releases/download/continuous/appimagetool-x86_64.AppImage

chmod +x linuxdeploy-x86_64.AppImage appimagetool-x86_64.AppImage
```

> ⚠️ The official `linuxdeploy-plugin-gtk` only supports GTK 2 and GTK 3. For **GTK 4 + libadwaita**, we assemble the `AppDir` manually and use `linuxdeploy` only to collect the shared libraries.

## Project Structure

Assume a simple project with the following files at the root:

```text
my-app/
├── main.py
├── br.com.justcode.Example.desktop
└── br.com.justcode.Example.png
```

### `main.py`

```python
# -*- coding: utf-8 -*-
"""Python - PyGObject - GTK."""

import sys
import gi

gi.require_version(namespace='Gtk', version='4.0')
gi.require_version(namespace='Adw', version='1')

from gi.repository import Adw, Gio, Gtk


class ExampleWindow(Gtk.ApplicationWindow):

    def __init__(self, **kwargs):
        super().__init__(**kwargs)

        self.set_title(title='Python - PyGObject - GTK')
        self.set_default_size(width=683, height=384)

        headerbar = Gtk.HeaderBar.new()
        self.set_titlebar(titlebar=headerbar)

        label = Gtk.Label.new('AppImage with Python, GTK 4, and libadwaita!')
        self.set_child(child=label)


class ExampleApplication(Adw.Application):

    def __init__(self):
        super().__init__(application_id='br.com.justcode.Example',
                         flags=Gio.ApplicationFlags.DEFAULT_FLAGS)

    def do_activate(self):
        win = self.props.active_window
        if not win:
            win = ExampleWindow(application=self)
        win.present()


if __name__ == '__main__':
    app = ExampleApplication()
    app.run(sys.argv)
```

### `br.com.justcode.Example.desktop`

```ini
[Desktop Entry]
Type=Application
Name=Example App
Comment=Example Python application with GTK 4 and libadwaita
Exec=AppRun
Icon=br.com.justcode.Example
Categories=Utility;
Terminal=false
```

> ℹ️ Use a PNG icon (for example, `256x256`) or SVG named `br.com.justcode.Example.png` (without the file extension in the `.desktop` `Icon=` field).

## Building the `AppDir`

### 1. Create the directory layout

```bash
mkdir -p AppDir/app
mkdir -p AppDir/usr/bin
mkdir -p AppDir/usr/lib/girepository-1.0
mkdir -p AppDir/usr/share/applications
mkdir -p AppDir/usr/share/icons/hicolor/256x256/apps
mkdir -p AppDir/usr/share/glib-2.0/schemas
```

### 2. Copy the application, `.desktop` file, and icon

```bash
cp main.py AppDir/app/
cp br.com.justcode.Example.desktop AppDir/usr/share/applications/
cp br.com.justcode.Example.desktop AppDir/
cp br.com.justcode.Example.png AppDir/usr/share/icons/hicolor/256x256/apps/
cp br.com.justcode.Example.png AppDir/
```

### 3. Prepare the isolated Python environment

Create a virtual environment inside `AppDir/usr` (or install your dependencies into it) with `PyGObject`:

```bash
python3 -m venv AppDir/usr/venv
source AppDir/usr/venv/bin/activate
python -m pip install --upgrade pip
pip install pygobject
deactivate
```

> ℹ️ If you distribute to machines that may not have the same system Python version installed, use a portable build such as [python-build-standalone](https://github.com/astral-sh/python-build-standalone) inside `AppDir/usr/` instead of a `venv` linked to the host Python.

### 4. Copy GObject Introspection typelibs and GLib schemas

On Ubuntu/Debian (`x86_64`), `.typelib` files are located in `/usr/lib/x86_64-linux-gnu/girepository-1.0` (on distributions such as Arch/Fedora, check `/usr/lib64/girepository-1.0` or `/usr/lib/girepository-1.0`):

```bash
GI_DIR="/usr/lib/x86_64-linux-gnu/girepository-1.0"
cp "$GI_DIR"/*.typelib AppDir/usr/lib/girepository-1.0/
```

Copy and compile the GLib/GTK 4 schemas:

```bash
cp /usr/share/glib-2.0/schemas/*.xml AppDir/usr/share/glib-2.0/schemas/
glib-compile-schemas AppDir/usr/share/glib-2.0/schemas/
```

It is also recommended to include the Adwaita symbolic icons:

```bash
mkdir -p AppDir/usr/share/icons
cp -r /usr/share/icons/Adwaita AppDir/usr/share/icons/
```

### 5. Bundle shared libraries (`.so`) with `linuxdeploy`

Run `linuxdeploy` pointing to the core GTK 4, libadwaita, and PyGObject `gi` libraries so that all transitive C dependencies are copied into `AppDir/usr/lib`:

```bash
GI_SO=$(find AppDir/usr/venv -name "_gi*.so" | head -n 1)

./linuxdeploy-x86_64.AppImage \
  --appdir AppDir \
  --library /usr/lib/x86_64-linux-gnu/libgtk-4.so.1 \
  --library /usr/lib/x86_64-linux-gnu/libadwaita-1.so.0 \
  --library "$GI_SO"
```

> ℹ️ On other distributions (Fedora, Arch), adjust `/usr/lib/x86_64-linux-gnu/` to `/usr/lib64/` or `/usr/lib/`.

### 6. Create the `AppRun` script

`AppRun` sets the environment variables required for Python, `PyGObject`, `GTK 4`, and `libadwaita` to locate their bundled libraries, typelibs, schemas, and icons inside the AppImage:

```bash
cat << 'EOF' > AppDir/AppRun
#!/usr/bin/env bash
set -e

HERE="$(dirname "$(readlink -f "${0}")")"

export LD_LIBRARY_PATH="${HERE}/usr/lib:${HERE}/usr/lib/x86_64-linux-gnu:${LD_LIBRARY_PATH}"
export GI_TYPELIB_PATH="${HERE}/usr/lib/girepository-1.0"
export GSETTINGS_SCHEMA_DIR="${HERE}/usr/share/glib-2.0/schemas"
export XDG_DATA_DIRS="${HERE}/usr/share:${XDG_DATA_DIRS:-/usr/local/share:/usr/share}"
export PYTHONPATH="${HERE}/app:${PYTHONPATH}"

exec "${HERE}/usr/venv/bin/python3" "${HERE}/app/main.py" "$@"
EOF

chmod +x AppDir/AppRun
```

## Generating the AppImage

With `AppDir` ready, generate the `.AppImage` file using `appimagetool`:

```bash
ARCH=x86_64 ./appimagetool-x86_64.AppImage AppDir
```

Once finished, a file such as `Example_App-x86_64.AppImage` will be created in the current directory 🚀.

## Testing

Make the file executable and run it in your terminal:

```bash
chmod +x Example_App-x86_64.AppImage
./Example_App-x86_64.AppImage
```

> 💡 **Debugging tip**: if a library or typelib is missing when testing on another machine, you can extract the AppImage contents with `./Example_App-x86_64.AppImage --appimage-extract` and inspect the files inside `squashfs-root/`.
