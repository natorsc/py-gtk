# Como empacotar um aplicativo Python e GTK 4 em AppImage

Este guia descreve como empacotar um aplicativo criado com [Python](https://www.python.org/) ([PyGObject](https://pypi.org/project/PyGObject/)), [GTK 4](https://www.gtk.org/) e [libadwaita](https://gnome.pages.gitlab.gnome.org/libadwaita/) no formato [AppImage](https://appimage.org/).

> ℹ️ No ecossistema GNOME/GTK 4, o formato oficialmente recomendado para distribuição continua sendo o [Flatpak](https://flatpak.org/), pois os runtimes já incluem GTK 4, libadwaita e PyGObject prontos. O AppImage é uma alternativa útil quando você precisa distribuir um único arquivo executável portátil sem depender do Flatpak instalado.

> ⚠️ **Compatibilidade de glibc**: gere o AppImage na distribuição Linux **mais antiga** que você pretende suportar (por exemplo, Ubuntu 22.04 LTS), pois binários compilados com versões mais novas da `glibc` não executam em sistemas com versões anteriores.

## Pré-requisitos

Certifique-se de que o ambiente de desenvolvimento já possua Python, PyGObject, GTK 4 e libadwaita instalados (veja o guia de instalação no Linux).

Você também precisará das ferramentas `wget` (ou `curl`), `patchelf` e `libglib2.0-dev-bin` (para o `glib-compile-schemas`). No Ubuntu/Debian:

```bash
sudo apt install \
wget \
patchelf \
libglib2.0-dev-bin
```

Baixe o [linuxdeploy](https://github.com/linuxdeploy/linuxdeploy/releases) (para resolver automaticamente as dependências `.so`) e o [appimagetool](https://github.com/AppImage/appimagetool/releases) (para gerar o arquivo final):

```bash
wget -O linuxdeploy-x86_64.AppImage \
https://github.com/linuxdeploy/linuxdeploy/releases/download/continuous/linuxdeploy-x86_64.AppImage

wget -O appimagetool-x86_64.AppImage \
https://github.com/AppImage/appimagetool/releases/download/continuous/appimagetool-x86_64.AppImage

chmod +x linuxdeploy-x86_64.AppImage appimagetool-x86_64.AppImage
```

> ⚠️ O `linuxdeploy-plugin-gtk` oficial oferece suporte apenas ao GTK 2 e GTK 3. Para **GTK 4 + libadwaita**, montamos o `AppDir` manualmente e usamos o `linuxdeploy` apenas para coletar as bibliotecas compartilhadas.

## Estrutura do Projeto

Considere um projeto simples com os seguintes arquivos na raiz:

```text
meu-app/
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

        label = Gtk.Label.new('AppImage com Python, GTK 4 e libadwaita!')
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
Comment=Exemplo de aplicativo Python com GTK 4 e libadwaita
Exec=AppRun
Icon=br.com.justcode.Example
Categories=Utility;
Terminal=false
```

> ℹ️ Utilize um ícone PNG (por exemplo, `256x256`) ou SVG chamado `br.com.justcode.Example.png` (sem a extensão no campo `Icon=` do `.desktop`).

## Montando o `AppDir`

### 1. Criar a estrutura de diretórios

```bash
mkdir -p AppDir/app
mkdir -p AppDir/usr/bin
mkdir -p AppDir/usr/lib/girepository-1.0
mkdir -p AppDir/usr/share/applications
mkdir -p AppDir/usr/share/icons/hicolor/256x256/apps
mkdir -p AppDir/usr/share/glib-2.0/schemas
```

### 2. Copiar o aplicativo, `.desktop` e ícone

```bash
cp main.py AppDir/app/
cp br.com.justcode.Example.desktop AppDir/usr/share/applications/
cp br.com.justcode.Example.desktop AppDir/
cp br.com.justcode.Example.png AppDir/usr/share/icons/hicolor/256x256/apps/
cp br.com.justcode.Example.png AppDir/
```

### 3. Preparar o ambiente Python isolado

Crie um ambiente virtual dentro de `AppDir/usr` (ou instale suas dependências nele) e copie o interpretador Python e o `PyGObject`:

```bash
python3 -m venv AppDir/usr/venv
source AppDir/usr/venv/bin/activate
python -m pip install --upgrade pip
pip install pygobject
deactivate
```

> ℹ️ Se você distribui para máquinas que podem não ter a mesma versão do Python instalada no sistema, utilize uma build portátil como o [python-build-standalone](https://github.com/astral-sh/python-build-standalone) dentro de `AppDir/usr/` em vez do `venv` ligado ao Python do sistema.

### 4. Copiar os *typelibs* (GObject Introspection) e *schemas* do GLib

No Ubuntu/Debian (`x86_64`), os arquivos `.typelib` ficam em `/usr/lib/x86_64-linux-gnu/girepository-1.0` (em distros como Arch/Fedora, ficam em `/usr/lib64/girepository-1.0` ou `/usr/lib/girepository-1.0`):

```bash
GI_DIR="/usr/lib/x86_64-linux-gnu/girepository-1.0"
cp "$GI_DIR"/*.typelib AppDir/usr/lib/girepository-1.0/
```

Copie e compile os *schemas* do GLib/GTK 4:

```bash
cp /usr/share/glib-2.0/schemas/*.xml AppDir/usr/share/glib-2.0/schemas/
glib-compile-schemas AppDir/usr/share/glib-2.0/schemas/
```

Também é recomendável incluir os ícones simbólicos do tema Adwaita:

```bash
mkdir -p AppDir/usr/share/icons
cp -r /usr/share/icons/Adwaita AppDir/usr/share/icons/
```

### 5. Coletar as bibliotecas compartilhadas (`.so`) com o `linuxdeploy`

Execute o `linuxdeploy` apontando para as bibliotecas principais do GTK 4, libadwaita e do módulo `gi` do PyGObject para que todas as dependências C transitivas sejam copiadas para `AppDir/usr/lib`:

```bash
GI_SO=$(find AppDir/usr/venv -name "_gi*.so" | head -n 1)

./linuxdeploy-x86_64.AppImage \
  --appdir AppDir \
  --library /usr/lib/x86_64-linux-gnu/libgtk-4.so.1 \
  --library /usr/lib/x86_64-linux-gnu/libadwaita-1.so.0 \
  --library "$GI_SO"
```

> ℹ️ Em outras distribuições (Fedora, Arch), ajuste o caminho `/usr/lib/x86_64-linux-gnu/` para `/usr/lib64/` ou `/usr/lib/`.

### 6. Criar o script `AppRun`

O `AppRun` configura as variáveis de ambiente necessárias para que o Python, o `PyGObject`, o `GTK 4` e a `libadwaita` encontrem suas bibliotecas, *typelibs*, *schemas* e ícones dentro do AppImage:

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

## Gerando o AppImage

Com o `AppDir` pronto, gere o arquivo `.AppImage` usando o `appimagetool`:

```bash
ARCH=x86_64 ./appimagetool-x86_64.AppImage AppDir
```

Ao finalizar, um arquivo como `Example_App-x86_64.AppImage` será criado na pasta atual 🚀.

## Testando

Torne o arquivo executável e rode-o no terminal:

```bash
chmod +x Example_App-x86_64.AppImage
./Example_App-x86_64.AppImage
```

> 💡 **Dica de depuração**: caso falte alguma biblioteca ou *typelib* ao testar em outra máquina, você pode extrair o conteúdo do AppImage com `./Example_App-x86_64.AppImage --appimage-extract` e inspecionar os arquivos dentro de `squashfs-root/`.
