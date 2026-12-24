# How to Create a Windows Executable (`.exe`) with Python and GTK 4

This guide explains how to package an application built with [Python](https://www.python.org/) ([PyGObject](https://pypi.org/project/PyGObject/)), [GTK 4](https://www.gtk.org/), and [libadwaita](https://gnome.pages.gitlab.gnome.org/libadwaita/) into a `.exe` executable on Microsoft Windows using [MSYS2](https://www.msys2.org/) (`UCRT64`) and [PyInstaller](https://pyinstaller.org/).

## Prerequisites

Before proceeding, make sure you have followed the Microsoft Windows installation guide with **MSYS2 (`UCRT64`)** and that Python, `PyGObject`, `GTK 4`, and `libadwaita` are working properly.

Open the **`MSYS2 UCRT64`** terminal (`C:\msys64\ucrt64.exe`) and install PyInstaller via `pacman`:

```bash
pacman -S mingw-w64-ucrt-x86_64-python-pyinstaller
```

> ℹ️ Installing PyInstaller via MSYS2 `pacman` ensures compatibility with the `UCRT64` environment and with the hooks that automatically collect GTK 4 DLLs, GObject Introspection typelibs (`GI`), GLib schemas, and `GdkPixbuf` loaders.

## Project Structure

Assume a simple project in your working folder:

```text
my-app/
├── main.py
└── app.ico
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

        label = Gtk.Label.new('GTK 4 application packaged as .exe!')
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

## Building the `.exe` with PyInstaller

In the **`MSYS2 UCRT64`** terminal, navigate to your project folder and choose one of the options below:

### Option 1: Portable folder (`--onedir` — Recommended)

Generates a folder containing the `.exe` alongside all required DLLs and assets. Startup is much faster, and it is the ideal format for distributing as a `.zip` archive or wrapping in an installer (such as [Inno Setup](https://jrsoftware.org/isinfo.php)):

```bash
pyinstaller \
  --noconfirm \
  --clean \
  --windowed \
  --name ExampleApp \
  --icon app.ico \
  main.py
```

### Option 2: Single executable (`--onefile`)

Bundles everything into a single `.exe` file (on launch, it extracts files into a temporary directory before starting, which makes initial startup slower):

```bash
pyinstaller \
  --noconfirm \
  --clean \
  --onefile \
  --windowed \
  --name ExampleApp \
  --icon app.ico \
  main.py
```

### Understanding the flags

* `--windowed` (or `--noconsole`): hides the black console window when launching the GUI application.
* `--name ExampleApp`: sets the output executable name (`ExampleApp.exe`).
* `--icon app.ico`: sets the `.exe` icon (omit this flag if you don't have an `.ico` file yet).
* `--noconfirm --clean`: clears previous build caches and overwrites the `dist/` folder without prompting.

> ℹ️ If your application uses extra assets (such as compiled `.ui` files, images, or translations), include them with `--add-data "source/path;dest/path"` (on Windows, the separator is `;`).

## Testing Outside MSYS2

Once the command finishes, the output will be inside the `dist/` folder:

* In `--onedir` mode: `dist\ExampleApp\ExampleApp.exe`
* In `--onefile` mode: `dist\ExampleApp.exe`

To make sure all dependencies were bundled and the app does not rely on the MSYS2 `PATH`, **close the MSYS2 terminal** and run the `.exe` directly from **File Explorer** or **PowerShell**:

```powershell
.\dist\ExampleApp\ExampleApp.exe
```

If the window opens normally without errors, your executable is ready for distribution 🚀.

> 💡 **Debugging tip**: if the application closes silently due to `--windowed`, temporarily build without `--windowed` (or run from PowerShell) to inspect the error traceback in the console.
