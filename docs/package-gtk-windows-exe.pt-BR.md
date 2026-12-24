# Como criar um executável (`.exe`) no Microsoft Windows com Python e GTK 4

Este guia descreve como empacotar um aplicativo criado com [Python](https://www.python.org/) ([PyGObject](https://pypi.org/project/PyGObject/)), [GTK 4](https://www.gtk.org/) e [libadwaita](https://gnome.pages.gitlab.gnome.org/libadwaita/) em um executável `.exe` no Microsoft Windows utilizando o [MSYS2](https://www.msys2.org/) (`UCRT64`) e o [PyInstaller](https://pyinstaller.org/).

## Pré-requisitos

Antes de continuar, certifique-se de ter seguido o guia de instalação no Microsoft Windows com **MSYS2 (`UCRT64`)** e de que o Python, o `PyGObject`, o `GTK 4` e a `libadwaita` estejam funcionando corretamente.

Abra o terminal **`MSYS2 UCRT64`** (`C:\msys64\ucrt64.exe`) e instale o PyInstaller pelo `pacman`:

```bash
pacman -S mingw-w64-ucrt-x86_64-python-pyinstaller
```

> ℹ️ Instalar o PyInstaller pelo `pacman` do MSYS2 garante compatibilidade com o ambiente `UCRT64` e com os *hooks* que coletam automaticamente as DLLs do GTK 4, *typelibs* (`GI`), *schemas* do GLib e carregadores do `GdkPixbuf`.

## Estrutura do Projeto

Considere um projeto simples na sua pasta de trabalho:

```text
meu-app/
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

        label = Gtk.Label.new('Aplicativo GTK 4 empacotado em .exe!')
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

## Gerando o `.exe` com PyInstaller

No terminal **`MSYS2 UCRT64`**, navegue até a pasta do projeto e escolha uma das opções abaixo:

### Opção 1: Pasta portátil (`--onedir` — Recomendado)

Gera uma pasta contendo o `.exe` e todas as DLLs e recursos ao lado dele. A inicialização é muito mais rápida e é o formato ideal para distribuir em um arquivo `.zip` ou criar um instalador (como o [Inno Setup](https://jrsoftware.org/isinfo.php)):

```bash
pyinstaller \
  --noconfirm \
  --clean \
  --windowed \
  --name ExampleApp \
  --icon app.ico \
  main.py
```

### Opção 2: Executável único (`--onefile`)

Empacota tudo em um único arquivo `.exe` (ao abrir, ele extrai os arquivos em uma pasta temporária antes de iniciar, o que torna a abertura inicial mais lenta):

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

### Entendendo as opções usadas

* `--windowed` (ou `--noconsole`): oculta a janela preta do terminal ao abrir o aplicativo gráfico.
* `--name ExampleApp`: define o nome do executável (`ExampleApp.exe`).
* `--icon app.ico`: define o ícone do executável `.exe` (remova esta flag caso ainda não tenha um arquivo `.ico`).
* `--noconfirm --clean`: limpa o cache de builds anteriores e sobrescreve a pasta `dist/` sem pedir confirmação.

> ℹ️ Se o seu aplicativo usar arquivos extras (como interfaces `.ui` compiladas, imagens ou traduções), adicione-os com `--add-data "caminho/origem;caminho/destino"` (no Windows o separador é `;`).

## Testando fora do MSYS2

Após o término do comando, o resultado estará na pasta `dist/`:

* No modo `--onedir`: `dist\ExampleApp\ExampleApp.exe`
* No modo `--onefile`: `dist\ExampleApp.exe`

Para garantir que todas as dependências foram empacotadas e que o aplicativo não depende do `PATH` do MSYS2, **feche o terminal do MSYS2** e execute o `.exe` diretamente pelo **Explorador de Arquivos** ou pelo **PowerShell**:

```powershell
.\dist\ExampleApp\ExampleApp.exe
```

Se a janela abrir normalmente sem erros, seu executável está pronto para distribuição 🚀.

> 💡 **Dica de depuração**: se o aplicativo fechar sem exibir mensagem por causa do `--windowed`, gere temporariamente sem `--windowed` (ou rode pelo PowerShell) para visualizar o *traceback* de erro no terminal.
