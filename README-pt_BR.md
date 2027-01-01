# Criando interfaces gráficas com Python (PyGObject) e GTK

![Criando interfaces gráficas com Python (PyGObject) e GTK](./docs/images/py-gtk.png "Criando interfaces gráficas com Python (PyGObject) e GTK")

[![natorsc - py-gtk](https://img.shields.io/static/v1?label=natorsc&message=py-gtk&color=blue&logo=github)](https://github.com/natorsc/py-gtk)
[![stars - py-gtk](https://img.shields.io/github/stars/natorsc/py-gtk?style=social)](https://github.com/natorsc/py-gtk)
[![forks - py-gtk](https://img.shields.io/github/forks/natorsc/py-gtk?style=social)](https://github.com/natorsc/py-gtk)
[![License MIT](https://img.shields.io/static/v1?label=Licença&message=MIT&color=blue)](./LICENSE)

- [🇺🇸](./README.md)
- [🇧🇷](./README-pt_BR.md)

## ✨ Sobre este projeto

Este repositório é o seu guia completo para construir interfaces gráficas modernas e elegantes com Python (PyGObject) e GTK. Seja você iniciante ou desenvolvedor experiente, aqui encontrará tutoriais práticos, dicas e exemplos de código reais para elevar o nível dos seus projetos.

Se este conteúdo ajudou você, considere fazer uma doação. Seu apoio faz toda a diferença e ajuda o projeto a crescer! 💙

## 🛠 Tecnologias utilizadas

[![Python](https://img.shields.io/badge/-Python-blue?logo=python&logoColor=white)](https://www.python.org/)
[![GTK](https://img.shields.io/badge/-GTK-blue?logo=gtk&logoColor=white)](https://www.gtk.org/)
[![uv](https://img.shields.io/endpoint?url=https://raw.githubusercontent.com/astral-sh/uv/main/assets/badge/v0.json)](https://github.com/astral-sh/uv)

## 👨‍💻 Autor

Criado com 💙 por Renato Cruz. Tem dúvidas ou feedback? Entre em contato a qualquer momento!

[![Email](https://img.shields.io/badge/-Email-blueviolet?logo=gmail&logoColor=white)](mailto:natorsc@gmail.com)

O que estou ouvindo enquanto programo ou estudo 😎🎵:

[![Spotify](https://img.shields.io/badge/-Spotify-darkgreen?logo=spotify&logoColor=white)](https://open.spotify.com/playlist/1xf3u29puXlnrWO7MsaHL5)

## 💝 Apoie este projeto

Sua doação mantém este projeto vivo e me ajuda a continuar criando e compartilhando conteúdo útil.

### GitHub sponsors

[https://github.com/sponsors/natorsc/](https://github.com/sponsors/natorsc/).

### Pix (Brasil)

`b1839493-2afe-484d-9272-82a3e402b36f`.

---

## Uv

[Site oficial](https://github.com/astral-sh/uv).

### Verificar atualizações:

```bash
uv tree --outdated --depth=1
uv lock --upgrade-package nome_do_pacote
uv sync
```

## 📑 Tutoriais

Documentação online: [https://natorsc.github.io/py-gtk/pt-BR/](https://natorsc.github.io/py-gtk/pt-BR/).

- [Instalar Python e GTK no ChromeOS](./docs/install-gtk-chromeos.pt-BR.md).
- [Instalar Python e GTK no Linux](./docs/install-gtk-linux.pt-BR.md).
- [Instalar Python e GTK no macOS](./docs/install-gtk-macos.pt-BR.md).
- [Instalar Python e GTK no Microsoft Windows](./docs/install-gtk-windows.pt-BR.md).
- [Instalar Python e GTK no Microsoft Windows WSL 2](./docs/install-gtk-windows-wsl2.pt-BR.md).
- [Instalar a linguagem de marcação Blueprint](./docs/install-blueprint-markup-language.pt-BR.md).
- [Configurar a linguagem de marcação Blueprint no Gnome Builder](./docs/setup-blueprint-gnome-builder.pt-BR.md).
- [Empacotar aplicativo Python e GTK 4 em AppImage](./docs/package-gtk-appimage.pt-BR.md).
- [Criar executável (`.exe`) no Microsoft Windows com Python e GTK 4](./docs/package-gtk-windows-exe.pt-BR.md).

## 💡 Extra

### GTK

- [Documentation GTK 3](https://docs.gtk.org/gtk3/).
- [Documentation GTK 4](https://docs.gtk.org/gtk4/).

### Libadwaita

- [Documentation 1.x](https://gnome.pages.gitlab.gnome.org/libadwaita/doc/1-latest/).

### GNOME

- [Official website](https://www.gnome.org/).
- [Blog](https://blogs.gnome.org/).
- [GNOME Human Interface Guidelines (HIG)](https://developer.gnome.org/hig/).

### Ferramentas de Desenvolvimento

- [GNOME Builder](https://apps.gnome.org/pt-BR/app/org.gnome.Builder/).
- [Workbench](https://apps.gnome.org/pt-BR/app/re.sonny.Workbench/).
- [Cambalache](https://flathub.org/pt-BR/apps/ar.xjuan.Cambalache).
- [Icon Library](https://flathub.org/apps/details/org.gnome.design.IconLibrary).
- [Typography](https://flathub.org/apps/details/org.gnome.design.Typography).
- [App Icon Preview](https://flathub.org/apps/details/org.gnome.design.AppIconPreview).
- [Symbolic Preview](https://flathub.org/apps/details/org.gnome.design.SymbolicPreview).
- [Color Palette](https://flathub.org/apps/details/org.gnome.design.Palette).
- [Gnome icon library online](https://teams.pages.gitlab.gnome.org/Design/icon-development-kit-www/).

### Softwares

- [GNOME Apps](https://apps.gnome.org/pt-BR/).
- [GNOME circle](https://circle.gnome.org/).
- [Awesome GTK](https://github.com/valpackett/awesome-gtk).

### Flatpak

- [Official website](https://www.flatpak.org/).
- [Flathub](https://flathub.org/).

### Visual Studio Code

- [Gnome Magic (bedsteler20)](https://marketplace.visualstudio.com/items?itemName=bedsteler20.gnome-magic).
- [GTK Blueprint (Bodil Stokke)](https://marketplace.visualstudio.com/items?itemName=bodil.blueprint-gtk).
- [Flatpak (Bilal Elmoussaoui)](https://marketplace.visualstudio.com/items?itemName=bilelmoussaoui.flatpak-vscode).

---

## Widgets

### GTK

#### Gtk.ActionBar

![Gtk.ActionBar](./docs/images/gtk-widgets/actionbar.png "Gtk.ActionBar")

- [Python](./src/gtk-widgets/actionbar/MainWindow.py).
- [GTK Blueprint](./src/gtk-widgets/actionbar/ui/MainWindow.blp).

---

#### Gtk.ApplicationWindow

![Gtk.ApplicationWindow](./docs/images/gtk-widgets/application-window.png "Gtk.ApplicationWindow")

- [Python](./src/gtk-widgets/application-window/MainWindow.py).
- [GTK Blueprint](./src/gtk-widgets/application-window/ui).

---

#### Gtk.Box (horizontal)

![Gtk.Box (horizontal)](./docs/images/gtk-widgets/box-horizontal.png "Gtk.Box (horizontal)")

- [Python](./src/gtk-widgets/box-horizontal/MainWindow.py).
- [GTK Blueprint](./src/gtk-widgets/box-horizontal/ui).

---

#### Gtk.Box (vertical)

![Gtk.Box (vertical)](./docs/images/gtk-widgets/box-vertical.png "Gtk.Box (vertical)")

- [Python](./src/gtk-widgets/box-vertical/MainWindow.py).
- [GTK Blueprint](./src/gtk-widgets/box-vertical/ui).

---

#### Gtk.Button

![Gtk.Button](./docs/images/gtk-widgets/button.png "Gtk.Button")

- [Python](./src/gtk-widgets/button/MainWindow.py).
- [GTK Blueprint](./src/gtk-widgets/button/ui).

---

#### Gtk.Calendar

![Gtk.Calendar](./docs/images/gtk-widgets/calendar.png "Gtk.Calendar")

- [Python](./src/gtk-widgets/calendar/MainWindow.py).
- [GTK Blueprint](./src/gtk-widgets/calendar/ui).

---

#### Gtk.CheckButton

![Gtk.CheckButton](./docs/images/gtk-widgets/check-button.png "Gtk.CheckButton")

- [Python](./src/gtk-widgets/check-button/MainWindow.py).
- [GTK Blueprint](./src/gtk-widgets/check-button/ui).

---

#### Gtk.CheckButton (radio)

![Gtk.CheckButton (radio)](./docs/images/gtk-widgets/check-button-radio.png "Gtk.CheckButton (radio)")

- [Python](./src/gtk-widgets/check-button-radio/MainWindow.py).
- [GTK Blueprint](./src/gtk-widgets/check-button-radio/ui).

---

#### Gtk.ColorDialogButton

![Gtk.ColorDialogButton](./docs/images/gtk-widgets/color-dialog-button.png "Gtk.ColorDialogButton")

- [Python](./src/gtk-widgets/color-dialog-button/MainWindow.py).
- [GTK Blueprint](./src/gtk-widgets/color-dialog-button/ui).

---

#### Gtk.CssProvider

![Gtk.CssProvider](./docs/images/gtk-widgets/css-provider.png "Gtk.CssProvider")

- [Python](./src/gtk-widgets/css-provider/MainWindow.py).
- [GTK Blueprint](./src/gtk-widgets/css-provider/ui).

---

#### Gtk drag and drop data

![Gtk drag and drop data](./docs/images/gtk-widgets/drag-and-drop-data.png "Gtk drag and drop data")

- [Python](./src/gtk-widgets/drag-and-drop-data/MainWindow.py).
- [GTK Blueprint](./src/gtk-widgets/drag-and-drop-data/ui).

---

#### Gtk drag and drop widget

![Gtk drag and drop widget](./docs/images/gtk-widgets/drag-and-drop-widget.png "Gtk drag and drop widget")

- [Python](./src/gtk-widgets/drag-and-drop-widget/MainWindow.py).
- [GTK Blueprint](./src/gtk-widgets/drag-and-drop-widget/ui).

---

#### Gtk.DropDown

![Gtk.DropDown](./docs/images/gtk-widgets/drop-down.png "Gtk.DropDown")

- [Python](./src/gtk-widgets/drop-down/MainWindow.py).
- [GTK Blueprint](./src/gtk-widgets/drop-down/ui).

---

#### Gtk.Entry

![Gtk.Entry](./docs/images/gtk-widgets/entry.png "Gtk.Entry")

- [Python](./src/gtk-widgets/entry/MainWindow.py).
- [GTK Blueprint](./src/gtk-widgets/entry/ui).

---

#### Gtk.FileDialog (folder)

![Gtk.FileDialog (folder)](./docs/images/gtk-widgets/file-dialog-folder.png "Gtk.FileDialog (folder)")

- [Python](./src/gtk-widgets/file-dialog-folder/MainWindow.py).
- [GTK Blueprint](./src/gtk-widgets/file-dialog-folder/ui).

---

#### Gtk.FileDialog (open)

![Gtk.FileDialog (open)](./docs/images/gtk-widgets/file-dialog-open.png "Gtk.FileDialog (open)")

- [Python](./src/gtk-widgets/file-dialog-open/MainWindow.py).
- [GTK Blueprint](./src/gtk-widgets/file-dialog-open/ui).

---

#### Gtk.FileDialog (save)

![Gtk.FileDialog (save)](./docs/images/gtk-widgets/file-dialog-save.png "Gtk.FileDialog (save)")

- [Python](./src/gtk-widgets/file-dialog-save/MainWindow.py).
- [GTK Blueprint](./src/gtk-widgets/file-dialog-save/ui).

---

#### Gtk.Fixed

![Gtk.Fixed](./docs/images/gtk-widgets/fixed.png "Gtk.Fixed")

- [Python](./src/gtk-widgets/fixed/MainWindow.py).
- [GTK Blueprint](./src/gtk-widgets/fixed/ui).

---

#### Gtk.FlowBox

![Gtk.FlowBox](./docs/images/gtk-widgets/flow-box.png "Gtk.FlowBox")

- [Python](./src/gtk-widgets/flow-box/MainWindow.py).
- [GTK Blueprint](./src/gtk-widgets/flow-box/ui).

---

#### Gtk.Grid

![Gtk.Grid](./docs/images/gtk-widgets/grid.png "Gtk.Grid")

- [Python](./src/gtk-widgets/grid/MainWindow.py).
- [GTK Blueprint](./src/gtk-widgets/grid/ui).

---

#### Gtk.HeaderBar

![Gtk.HeaderBar](./docs/images/gtk-widgets/header-bar.png "Gtk.HeaderBar")

- [Python](./src/gtk-widgets/header-bar/MainWindow.py).
- [GTK Blueprint](./src/gtk-widgets/header-bar/ui).

---

#### Gtk.Image

![Gtk.Image](./docs/images/gtk-widgets/image.png "Gtk.Image")

- [Python](./src/gtk-widgets/image/MainWindow.py).
- [GTK Blueprint](./src/gtk-widgets/image/ui).

---

#### Gtk.ListBox

![Gtk.ListBox](./docs/images/gtk-widgets/list-box.png "Gtk.ListBox")

- [Python](./src/gtk-widgets/list-box/MainWindow.py).
- [GTK Blueprint](./src/gtk-widgets/list-box/ui).

---

#### Gtk.ListView

![Gtk.ListView](./docs/images/gtk-widgets/list-view.png "Gtk.ListView")

- [Python](./src/gtk-widgets/list-view/MainWindow.py).
- [GTK Blueprint](./src/gtk-widgets/list-view/ui).

---

#### Gtk.MenuButton

![Gtk.MenuButton](./docs/images/gtk-widgets/menu-button.png "Gtk.MenuButton")

- [Python](./src/gtk-widgets/menu-button/MainWindow.py).
- [GTK Blueprint](./src/gtk-widgets/menu-button/ui).

---

#### Gtk.Overlay

![Gtk.Overlay](./docs/images/gtk-widgets/overlay.png "Gtk.Overlay")

- [Python](./src/gtk-widgets/overlay/MainWindow.py).
- [GTK Blueprint](./src/gtk-widgets/overlay/ui).

---

#### Pango tags

![Gtk.Pango tags](./docs/images/gtk-widgets/pango-tags.png "Gtk.Pango tags")

- [Python](./src/gtk-widgets/pango-tags/MainWindow.py).
- [GTK Blueprint](./src/gtk-widgets/pango-tags/ui).

---

#### Gtk.Picture

![Gtk.Picture](./docs/images/gtk-widgets/picture.png "Gtk.Picture")

- [Python](./src/gtk-widgets/picture/MainWindow.py).
- [GTK Blueprint](./src/gtk-widgets/picture/ui).

---

#### Gtk.PrintOperation

![Gtk.PrintOperation](./docs/images/gtk-widgets/print-operation.png "Gtk.PrintOperation")

- [Python](./src/gtk-widgets/print-operation/MainWindow.py).
- [GTK Blueprint](./src/gtk-widgets/print-operation/ui).

---

#### Gtk.SearchBar

![Gtk.SearchBar](./docs/images/gtk-widgets/search-bar.png "Gtk.SearchBar")

- [Python](./src/gtk-widgets/search-bar/MainWindow.py).
- [GTK Blueprint](./src/gtk-widgets/search-bar/ui).

---

#### Gtk.StackSidebar

![Gtk.StackSidebar](./docs/images/gtk-widgets/stack-sidebar.png "Gtk.StackSidebar")

- [Python](./src/gtk-widgets/stack-sidebar/MainWindow.py).
- [GTK Blueprint](./src/gtk-widgets/stack-sidebar/ui).

---

#### Gtk.StackSwitcher

![Gtk.StackSwitcher](./docs/images/gtk-widgets/stack-switcher.png "Gtk.StackSwitcher")

- [Python](./src/gtk-widgets/stack-switcher/MainWindow.py).
- [GTK Blueprint](./src/gtk-widgets/stack-switcher/ui).

---

#### Gtk.Switch

![Gtk.Switch](./docs/images/gtk-widgets/switch.png "Gtk.Switch")

- [Python](./src/gtk-widgets/switch/MainWindow.py).
- [GTK Blueprint](./src/gtk-widgets/switch/ui).

---

#### Translation (gettext)

![Gtk Translation (gettext)](./docs/images/gtk-widgets/translation-gettext.png "Gtk translation (gettext)")

- [Python](./src/gtk-widgets/translation-gettext/MainWindow.py).
- [GTK Blueprint](./src/gtk-widgets/translation-gettext/ui).

---

#### Gtk.Video

![Gtk.Video](./docs/images/gtk-widgets/video.png "Gtk.Video")

- [Python](./src/gtk-widgets/video/MainWindow.py).
- [GTK Blueprint](./src/gtk-widgets/video/ui).

---

#### Gtk.Window

![Gtk.Window](./docs/images/gtk-widgets/window.png "Gtk.Window")

- [Python](./src/gtk-widgets/window/MainWindow.py).
- [GTK Blueprint](./src/gtk-widgets/window/ui).

---

<br>

### Libadwaita

#### Adw.AboutDialog

![Adw.AboutDialog](./docs/images/libadwaita-widgets/about-dialog.png "Adw.AboutDialog")

- [Python](./src/libadwaita-widgets/about-dialog/MainWindow.py).
- [GTK Blueprint](./src/libadwaita-widgets/about-dialog/ui).

---

#### Adw.ActionRow

![Adw.ActionRow](./docs/images/libadwaita-widgets/action-row.png "Adw.ActionRow")

- [Python](./src/libadwaita-widgets/action-row/MainWindow.py).
- [GTK Blueprint](./src/libadwaita-widgets/action-row/ui).

---

#### Adw.AlertDialog

![Adw.AlertDialog](./docs/images/libadwaita-widgets/alert-dialog.png "Adw.AlertDialog")

- [Python](./src/libadwaita-widgets/alert-dialog/MainWindow.py).
- [GTK Blueprint](./src/libadwaita-widgets/alert-dialog/ui).

---

#### Adw.ApplicationWindow

![Adw.ApplicationWindow](./docs/images/libadwaita-widgets/application-window.png "Adw.ApplicationWindow")

- [Python](./src/libadwaita-widgets/application-window/MainWindow.py).
- [GTK Blueprint](./src/libadwaita-widgets/application-window/ui).

---

#### Adw.Avatar

![Adw.Avatar](./docs/images/libadwaita-widgets/avatar.png "Adw.Avatar")

- [Python](./src/libadwaita-widgets/avatar/MainWindow.py).
- [GTK Blueprint](./src/libadwaita-widgets/avatar/ui).

---

#### Adw.Banner

![Adw.Banner](./docs/images/libadwaita-widgets/banner.png "Adw.Banner")

- [Python](./src/libadwaita-widgets/banner/MainWindow.py).
- [GTK Blueprint](./src/libadwaita-widgets/banner/ui).

---

#### Adw.Bin

![Adw.Bin](./docs/images/libadwaita-widgets/bin.png "Adw.Bin")

- [Python](./src/libadwaita-widgets/bin/MainWindow.py).
- [GTK Blueprint](./src/libadwaita-widgets/bin/ui).

---

#### Adw.BottomSheet

![Adw.BottomSheet](./docs/images/libadwaita-widgets/bottom-sheet.png "Adw.BottomSheet")

- [YouTube](https://youtu.be/csuINl9zBMs).
- [Python](./src/libadwaita-widgets/bottom-sheet/MainWindow.py).
- [GTK Blueprint](./src/libadwaita-widgets/bottom-sheet/ui).

---

#### Adw.Breakpoint

![Adw.Breakpoint](./docs/images/libadwaita-widgets/breakpoint.png "Adw.Breakpoint")

- [Python](./src/libadwaita-widgets/breakpoint/MainWindow.py).
- [GTK Blueprint](./src/libadwaita-widgets/breakpoint/ui).

---

#### Adw.BreakpointBin

![Adw.BreakpointBin](./docs/images/libadwaita-widgets/breakpoint-bin.png "Adw.BreakpointBin")

- [Python](./src/libadwaita-widgets/breakpoint-bin/MainWindow.py).
- [GTK Blueprint](./src/libadwaita-widgets/breakpoint-bin/ui).

---

#### Adw.ButtonContent

![Adw.ButtonContent](./docs/images/libadwaita-widgets/button-content.png "Adw.ButtonContent")

- [Python](./src/libadwaita-widgets/button-content/MainWindow.py).
- [GTK Blueprint](./src/libadwaita-widgets/button-content/ui).

---

#### Adw.ButtonRow

![Adw.ButtonRow](./docs/images/libadwaita-widgets/button-row.png "Adw.ButtonRow")

- [Python](./src/libadwaita-widgets/button-row/MainWindow.py).
- [GTK Blueprint](./src/libadwaita-widgets/button-row/ui).

---

#### Adw.Carousel

![Adw.Carousel](./docs/images/libadwaita-widgets/carousel.png "Adw.Carousel")

- [Python](./src/libadwaita-widgets/carousel/MainWindow.py).
- [GTK Blueprint](./src/libadwaita-widgets/carousel/ui).

---

#### Adw.CarouselIndicatorDots

![Adw.CarouselIndicatorDots](./docs/images/libadwaita-widgets/carousel-indicator-dots.png "Adw.CarouselIndicatorDots")

- [Python](./src/libadwaita-widgets/carousel-indicator-dots/MainWindow.py).
- [GTK Blueprint](./src/libadwaita-widgets/carousel-indicator-dots/ui).

---

#### Adw.CarouselIndicatorLines

![Adw.CarouselIndicatorLines](./docs/images/libadwaita-widgets/carousel-indicator-lines.png "Adw.CarouselIndicatorLines")

- [Python](./src/libadwaita-widgets/carousel-indicator-lines/MainWindow.py).
- [GTK Blueprint](./src/libadwaita-widgets/carousel-indicator-lines/ui).

---

#### Adw.Clamp

![Adw.Clamp](./docs/images/libadwaita-widgets/clamp.png "Adw.Clamp")

- [Python](./src/libadwaita-widgets/clamp/MainWindow.py).
- [GTK Blueprint](./src/libadwaita-widgets/clamp/ui).

---

#### Adw.ClampScrollable

![Adw.ClampScrollable](./docs/images/libadwaita-widgets/clamp-scrollable.png "Adw.ClampScrollable")

- [Python](./src/libadwaita-widgets/clamp-scrollable/MainWindow.py).
- [GTK Blueprint](./src/libadwaita-widgets/clamp-scrollable/ui).

---

#### Adw.ComboRow

![Adw.ComboRow](./docs/images/libadwaita-widgets/combo-row.png "Adw.ComboRow")

- [Python](./src/libadwaita-widgets/combo-row/MainWindow.py).
- [GTK Blueprint](./src/libadwaita-widgets/combo-row/ui).

---

#### Adw.Dialog

![Adw.Dialog](./docs/images/libadwaita-widgets/dialog.png "Adw.Dialog")

- [Python](./src/libadwaita-widgets/dialog/MainWindow.py).
- [GTK Blueprint](./src/libadwaita-widgets/dialog/ui).

---

#### Adw.EntryRow

![Adw.EntryRow](./docs/images/libadwaita-widgets/entry-row.png "Adw.EntryRow")

- [Python](./src/libadwaita-widgets/entry-row/MainWindow.py).
- [GTK Blueprint](./src/libadwaita-widgets/entry-row/ui).

---

#### Adw.ExpanderRow

![Adw.ExpanderRow](./docs/images/libadwaita-widgets/expander-row.png "Adw.ExpanderRow")

- [Python](./src/libadwaita-widgets/expander-row/MainWindow.py).
- [GTK Blueprint](./src/libadwaita-widgets/expander-row/ui).

---

#### Adw.HeaderBar

![Adw.HeaderBar](./docs/images/libadwaita-widgets/header-bar.png "Adw.HeaderBar")

- [Python](./src/libadwaita-widgets/header-bar/MainWindow.py).
- [GTK Blueprint](./src/libadwaita-widgets/header-bar/ui).

---

#### Adw.InlineViewSwitcher

![Adw.InlineViewSwitcher](./docs/images/libadwaita-widgets/inline-view-switcher.png "Adw.InlineViewSwitcher")

- [Python](./src/libadwaita-widgets/inline-view-switcher/MainWindow.py).
- [GTK Blueprint](./src/libadwaita-widgets/inline-view-switcher/ui).

---

#### Adw.MultiLayoutView

![Adw.MultiLayoutView](./docs/images/libadwaita-widgets/multi-layout-view.png "Adw.MultiLayoutView")

- [YouTube](https://youtu.be/vaahn-hVICk).
- [Python](./src/libadwaita-widgets/multi-layout-view/MainWindow.py).
- [GTK Blueprint](./src/libadwaita-widgets/multi-layout-view/ui).

---

#### Adw.NavigationPage

![Adw.NavigationPage](./docs/images/libadwaita-widgets/navigation-page.png "Adw.NavigationPage")

- [Python](./src/libadwaita-widgets/navigation-page/MainWindow.py).
- [GTK Blueprint](./src/libadwaita-widgets/navigation-page/ui).

---

#### Adw.NavigationSplitView

![Adw.NavigationSplitView](./docs/images/libadwaita-widgets/navigation-split-view.png "Adw.NavigationSplitView")

- [Python](./src/libadwaita-widgets/navigation-split-view/MainWindow.py).
- [GTK Blueprint](./src/libadwaita-widgets/navigation-split-view/ui).

---

#### Adw.NavigationView

![Adw.NavigationView](./docs/images/libadwaita-widgets/navigation-view.png "Adw.NavigationView")

- [Python](./src/libadwaita-widgets/navigation-view/MainWindow.py).
- [GTK Blueprint](./src/libadwaita-widgets/navigation-view/ui).

---

#### Adw.OverlaySplitView

![Adw.OverlaySplitView](./docs/images/libadwaita-widgets/overlay-split-view.png "Adw.OverlaySplitView")

- [Python](./src/libadwaita-widgets/overlay-split-view/MainWindow.py).
- [GTK Blueprint](./src/libadwaita-widgets/overlay-split-view/ui).

---

#### Adw.PasswordEntryRow

![Adw.PasswordEntryRow](./docs/images/libadwaita-widgets/password-entry-row.png "Adw.PasswordEntryRow")

- [Python](./src/libadwaita-widgets/password-entry-row/MainWindow.py).
- [GTK Blueprint](./src/libadwaita-widgets/password-entry-row/ui).

---

#### Adw.PreferencesDialog

![Adw.PreferencesDialog](./docs/images/libadwaita-widgets/preferences-dialog.png "Adw.PreferencesDialog")

- [Python](./src/libadwaita-widgets/preferences-dialog/MainWindow.py).
- [GTK Blueprint](./src/libadwaita-widgets/preferences-dialog/ui).

---

#### Adw.PreferencesGroup

![Adw.PreferencesGroup](./docs/images/libadwaita-widgets/preferences-group.png "Adw.PreferencesGroup")

- [Python](./src/libadwaita-widgets/preferences-group/MainWindow.py).
- [GTK Blueprint](./src/libadwaita-widgets/preferences-group/ui).

---

#### Adw.PreferencesPage

![Adw.PreferencesPage](./docs/images/libadwaita-widgets/preferences-page.png "Adw.PreferencesPage")

- [Python](./src/libadwaita-widgets/preferences-page/MainWindow.py).
- [GTK Blueprint](./src/libadwaita-widgets/preferences-page/ui).

---

#### Adw.PreferencesRow

![Adw.PreferencesRow](./docs/images/libadwaita-widgets/preferences-row.png "Adw.PreferencesRow")

- [Python](./src/libadwaita-widgets/preferences-row/MainWindow.py).
- [GTK Blueprint](./src/libadwaita-widgets/preferences-row/ui).

---

#### Adw.ShortcutLabel

![Adw.ShortcutLabel](./docs/images/libadwaita-widgets/shortcut-label.png "Adw.ShortcutLabel")

- [Python](./src/libadwaita-widgets/shortcut-label/MainWindow.py).
- [GTK Blueprint](./src/libadwaita-widgets/shortcut-label/ui).

---

#### Adw.ShortcutsDialog

![Adw.ShortcutsDialog](./docs/images/libadwaita-widgets/shortcuts-dialog.png "Adw.ShortcutsDialog")

- [Python](./src/libadwaita-widgets/shortcuts-dialog/MainWindow.py).
- [GTK Blueprint](./src/libadwaita-widgets/shortcuts-dialog/ui).

---

#### Adw.Sidebar

![Adw.Sidebar](./docs/images/libadwaita-widgets/sidebar.png "Adw.Sidebar")

- [Python](./src/libadwaita-widgets/sidebar/MainWindow.py).
- [GTK Blueprint](./src/libadwaita-widgets/sidebar/ui). ToDo.

---

#### Adw.SidebarItem

![Adw.SidebarItem](./docs/images/libadwaita-widgets/sidebar.png "Adw.SidebarItem")

- [Python](./src/libadwaita-widgets/sidebar-item/MainWindow.py).
- [GTK Blueprint](./src/libadwaita-widgets/sidebar-item/ui). ToDo.

---

#### Adw.SidebarSection

![Adw.SidebarSection](./docs/images/libadwaita-widgets/sidebar.png "Adw.SidebarSection")

- [Python](./src/libadwaita-widgets/sidebar-section/MainWindow.py).
- [GTK Blueprint](./src/libadwaita-widgets/sidebar-section/ui). ToDo.

---

#### Adw.Spinner

![Adw.Spinner](./docs/images/libadwaita-widgets/spinner.png "Adw.Spinner")

- [Python](./src/libadwaita-widgets/spinner/MainWindow.py).
- [GTK Blueprint](./src/libadwaita-widgets/spinner/ui).

---

#### Adw.SpinRow

![Adw.SpinRow](./docs/images/libadwaita-widgets/spin-row.png "Adw.SpinRow")

- [Python](./src/libadwaita-widgets/spin-row/MainWindow.py).
- [GTK Blueprint](./src/libadwaita-widgets/spin-row/ui).

---

#### Adw.SplitButton

![Adw.SplitButton](./docs/images/libadwaita-widgets/split-button.png "Adw.SplitButton")

- [Python](./src/libadwaita-widgets/split-button/MainWindow.py).
- [GTK Blueprint](./src/libadwaita-widgets/split-button/ui).

---

#### Adw.StatusPage

![Adw.StatusPage](./docs/images/libadwaita-widgets/status-page.png "Adw.StatusPage")

- [Python](./src/libadwaita-widgets/status-page/MainWindow.py).
- [GTK Blueprint](./src/libadwaita-widgets/status-page/ui).

---

#### Adw.SwitchRow

![Adw.SwitchRow](./docs/images/libadwaita-widgets/switch-row.png "Adw.SwitchRow")

- [Python](./src/libadwaita-widgets/switch-row/MainWindow.py).
- [GTK Blueprint](./src/libadwaita-widgets/switch-row/ui).

---

#### Adw.TabBar

![Adw.TabBar](./docs/images/libadwaita-widgets/tab-bar.png "Adw.TabBar")

- [Python](./src/libadwaita-widgets/tab-bar/MainWindow.py).
- [GTK Blueprint](./src/libadwaita-widgets/tab-bar/ui).

---

#### Adw.TabButton

![Adw.TabButton](./docs/images/libadwaita-widgets/tab-button.png "Adw.TabButton")

- [Python](./src/libadwaita-widgets/tab-button/MainWindow.py).
- [GTK Blueprint](./src/libadwaita-widgets/tab-button/ui).

---

#### Adw.TabOverview

![Adw.TabOverview](./docs/images/libadwaita-widgets/tab-overview.png "Adw.TabOverview")

- [Python](./src/libadwaita-widgets/tab-overview/MainWindow.py).
- [GTK Blueprint](./src/libadwaita-widgets/tab-overview/ui).

---

#### Adw.TabView

![Adw.TabView](./docs/images/libadwaita-widgets/tab-view.png "Adw.TabView")

- [Python](./src/libadwaita-widgets/tab-view/MainWindow.py).
- [GTK Blueprint](./src/libadwaita-widgets/tab-view/ui).

---

#### Adw.ToastOverlay

![Adw.ToastOverlay](./docs/images/libadwaita-widgets/toast-overlay.png "Adw.ToastOverlay")

- [Python](./src/libadwaita-widgets/toast-overlay/MainWindow.py).
- [GTK Blueprint](./src/libadwaita-widgets/toast-overlay/ui).

---

#### Adw.ToggleGroup

![Adw.ToggleGroup](./docs/images/libadwaita-widgets/toggle-group.png "Adw.ToggleGroup")

- [Python](./src/libadwaita-widgets/toggle-group/MainWindow.py).
- [GTK Blueprint](./src/libadwaita-widgets/toggle-group/ui).

---

#### Adw.ToolbarView

![Adw.ToolbarView](./docs/images/libadwaita-widgets/toolbar-view.png "Adw.ToolbarView")

- [Python](./src/libadwaita-widgets/toolbar-view/MainWindow.py).
- [GTK Blueprint](./src/libadwaita-widgets/toolbar-view/ui).

---

#### Adw.ViewStack

![Adw.ViewStack](./docs/images/libadwaita-widgets/view-stack.png "Adw.ViewStack")

- [Python](./src/libadwaita-widgets/view-stack/MainWindow.py).
- [GTK Blueprint](./src/libadwaita-widgets/view-stack/ui).

---

#### Adw.ViewStackPage

![Adw.ViewStackPage](./docs/images/libadwaita-widgets/view-stack.png "Adw.ViewStackPage")

- [Python](./src/libadwaita-widgets/view-stack-page/MainWindow.py).
- [GTK Blueprint](./src/libadwaita-widgets/view-stack-page/ui).

---

#### Adw.ViewSwitcher

![Adw.ViewSwitcher](./docs/images/libadwaita-widgets/view-stack.png "Adw.ViewSwitcher")

- [Python](./src/libadwaita-widgets/view-switcher/MainWindow.py).
- [GTK Blueprint](./src/libadwaita-widgets/view-switcher/ui).

---

#### Adw.ViewSwitcherBar

![Adw.ViewSwitcherBar](./docs/images/libadwaita-widgets/view-switcher-bar.png "Adw.ViewSwitcherBar")

- [Python](./src/libadwaita-widgets/view-switcher-bar/MainWindow.py).
- [GTK Blueprint](./src/libadwaita-widgets/view-switcher-bar/ui).

---

#### Adw.ViewSwitcherSidebar

![Adw.ViewSwitcherSidebar](./docs/images/libadwaita-widgets/view-switcher-sidebar.png "Adw.ViewSwitcherSidebar")

- [Python](./src/libadwaita-widgets/view-switcher-sidebar/MainWindow.py).
- [GTK Blueprint](./src/libadwaita-widgets/view-switcher-sidebar/ui). ToDo.

---

#### Adw.Window

![Adw.Window](./docs/images/libadwaita-widgets/window.png "Adw.Window")

- [Python](./src/libadwaita-widgets/window/MainWindow.py).
- [GTK Blueprint](./src/libadwaita-widgets/window/ui).

---

#### Adw.WindowTitle

![Adw.WindowTitle](./docs/images/libadwaita-widgets/window-title.png "Adw.WindowTitle")

- [Python](./src/libadwaita-widgets/window-title/MainWindow.py).
- [GTK Blueprint](./src/libadwaita-widgets/window-title/ui).

---

#### Adw.WrapBox

![Adw.WrapBox](./docs/images/libadwaita-widgets/wrap-box.png "Adw.WrapBox")

- [Python](./src/libadwaita-widgets/wrap-box/MainWindow.py).
- [GTK Blueprint](./src/libadwaita-widgets/wrap-box/ui).
