# Python GTK

![Creating graphical interfaces with Python (PyGObject) and GTK](images/py-gtk.png "Creating graphical interfaces with Python (PyGObject) and GTK")

Welcome to the **Python GTK** documentation! This project is a practical guide to building modern, native graphical user interfaces with **Python (PyGObject)**, **GTK 4**, **libadwaita**, and **Blueprint**.

Whether you are getting started with desktop development or looking for ready-to-run widget examples and packaging workflows, this documentation covers environment setup, UI design with Blueprint, and application distribution across platforms.

## Getting Started

### 1. Install Python and GTK

Choose your operating system to set up Python, PyGObject, GTK 4, and libadwaita:

- [Linux](install-gtk-linux.en.md)
- [Windows (MSYS2)](install-gtk-windows.en.md)
- [Windows (WSL 2)](install-gtk-windows-wsl2.en.md)
- [macOS](install-gtk-macos.en.md)
- [ChromeOS](install-gtk-chromeos.en.md)

### 2. Learn Blueprint

[Blueprint](https://jwestman.pages.gitlab.gnome.org/blueprint-compiler/) is a modern markup language for GTK 4 and libadwaita user interfaces that compiles to standard GtkBuilder XML:

- [Install Blueprint Markup Language](install-blueprint-markup-language.en.md)
- [Set up Blueprint in GNOME Builder](setup-blueprint-gnome-builder.en.md)

### 3. Package Your Application

Distribute your Python + GTK 4 application to end users:

- [Package as an AppImage (Linux)](package-gtk-appimage.en.md)
- [Create a Windows Executable (`.exe`)](package-gtk-windows-exe.en.md)

## Widget Examples

The [GitHub repository](https://github.com/natorsc/py-gtk) includes standalone, runnable examples pairing Python (`PyGObject`) with Blueprint (`.blp`) UI definitions:

- **GTK 4 Widgets** (`src/gtk-widgets/`) — Examples covering core widgets such as `Gtk.ApplicationWindow`, `Gtk.Box`, `Gtk.Button`, `Gtk.Entry`, `Gtk.DropDown`, `Gtk.FileDialog`, `Gtk.Calendar`, drag-and-drop, CSS styling, and more.
- **libadwaita Widgets** (`src/libadwaita-widgets/`) — Examples for modern GNOME/Adwaita components including `Adw.ApplicationWindow`, `Adw.ActionRow`, `Adw.AlertDialog`, `Adw.BottomSheet`, `Adw.Breakpoint`, `Adw.Carousel`, `Adw.Clamp`, `Adw.ComboRow`, and more.

!!! note "Requirements"
    The repository targets **Python >= 3.13** with **PyGObject >= 3.58.2** and uses [uv](https://docs.astral.sh/uv/) for dependency management.

## Useful Resources

- [GTK 4 Documentation](https://docs.gtk.org/gtk4/)
- [libadwaita Documentation](https://gnome.pages.gitlab.gnome.org/libadwaita/doc/1-latest/)
- [GNOME Human Interface Guidelines (HIG)](https://developer.gnome.org/hig/)
- [GNOME Builder](https://apps.gnome.org/Builder/) · [Workbench](https://apps.gnome.org/Workbench/) · [Cambalache](https://flathub.org/apps/ar.xjuan.Cambalache)

## License & Author

Created by [Renato Cruz](https://github.com/natorsc) and licensed under the [MIT License](https://github.com/natorsc/py-gtk/blob/main/LICENSE).
