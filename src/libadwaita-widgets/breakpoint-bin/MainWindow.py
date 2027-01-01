# -*- coding: utf-8 -*-
"""Python - PyGObject - GTK."""

import gi

gi.require_version(namespace="Gtk", version="4.0")
gi.require_version(namespace="Adw", version="1")

from gi.repository import Adw, Gio, Gtk

Adw.init()


class ExampleWindow(Adw.ApplicationWindow):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.set_title(title="Python - PyGObject - GTK")
        self.set_default_size(width=683, height=384)

        adw_toolbar_view = Adw.ToolbarView.new()
        self.set_content(content=adw_toolbar_view)

        adw_header_bar = Adw.HeaderBar.new()
        adw_toolbar_view.add_top_bar(widget=adw_header_bar)

        adw_breakpoint_bin = Adw.BreakpointBin.new()
        adw_breakpoint_bin.set_size_request(width=200, height=200)
        adw_toolbar_view.set_content(content=adw_breakpoint_bin)

        adw_status_page = Adw.StatusPage.new()
        adw_status_page.set_icon_name(icon_name="view-fullscreen-symbolic")
        adw_status_page.set_title(title="Wide Layout")
        adw_status_page.set_description(
            description="Resize the window below 500sp to trigger the breakpoint.",
        )
        adw_breakpoint_bin.set_child(child=adw_status_page)

        condition = Adw.BreakpointCondition.new_length(
            type=Adw.BreakpointConditionLengthType.MAX_WIDTH,
            value=500,
            unit=Adw.LengthUnit.SP,
        )
        adw_breakpoint = Adw.Breakpoint.new(condition=condition)
        adw_breakpoint.add_setters(
            objects=[adw_status_page, adw_status_page],
            names=["icon-name", "title"],
            values=["view-restore-symbolic", "Narrow Layout"],
        )
        adw_breakpoint_bin.add_breakpoint(breakpoint=adw_breakpoint)


class ExampleApplication(Adw.Application):
    def __init__(self):
        super().__init__(
            application_id="br.com.justcode.Gtk",
            flags=Gio.ApplicationFlags.DEFAULT_FLAGS,
        )

        self.create_action("quit", self.exit_app, ["<primary>q"])

    def do_activate(self):
        win = self.props.active_window
        if not win:
            win = ExampleWindow(application=self)
        win.present()

    def do_startup(self):
        Adw.Application.do_startup(self)

    def do_shutdown(self):
        Adw.Application.do_shutdown(self)

    def exit_app(self, action, param):
        self.quit()

    def create_action(self, name, callback, shortcuts=None):
        action = Gio.SimpleAction.new(name=name, parameter_type=None)
        action.connect("activate", callback)
        self.add_action(action=action)
        if shortcuts:
            self.set_accels_for_action(
                detailed_action_name=f"app.{name}",
                accels=shortcuts,
            )


if __name__ == "__main__":
    import sys

    app = ExampleApplication()
    app.run(sys.argv)
