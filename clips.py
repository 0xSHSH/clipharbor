"""Local conversion jobs. Only create new output files."""
import math
from pathlib import Path
import subprocess

MODES = ("Trim MP4", "Mute MP4", "GIF", "Audio only", "Poster PNG")


def job(source, mode, start, length, destination):
    start, length = float(start), float(length)
    if not math.isfinite(start) or not math.isfinite(length) or start < 0 or length <= 0:
        raise ValueError("Choose a non-negative start and positive length.")
    args = ["ffmpeg", "-nostdin", "-loglevel", "error", "-n", "-ss", str(start),
            "-i", str(Path(source).resolve()), "-t", str(length)]
    if mode == "GIF":
        args += ["-vf", "fps=12,scale='min(iw,720)':-2:flags=lanczos,split[a][b];[a]palettegen[p];[b][p]paletteuse", "-loop", "0"]
    elif mode == "Audio only":
        args += ["-vn", "-c:a", "aac"]
    elif mode == "Poster PNG":
        args += ["-frames:v", "1", "-update", "1"]
    elif mode in MODES[:2]:
        args += ["-c:v", "libx264", "-preset", "veryfast", "-pix_fmt", "yuv420p",
                 "-vf", "pad=ceil(iw/2)*2:ceil(ih/2)*2", "-movflags", "+faststart"]
        args += ["-an"] if mode == "Mute MP4" else ["-c:a", "aac"]
    else:
        raise ValueError("Unsupported format")
    return args + [str(Path(destination).resolve())]


def export(source, mode, start, length, destination):
    if Path(destination).exists() or Path(destination).is_symlink():
        raise ValueError("Choose a new output file.")
    result = subprocess.run(job(source, mode, start, length, destination),
                            capture_output=True, text=True, errors="replace")
    if result.returncode:
        raise ValueError(result.stderr[-350:] or "Export failed")
    if not Path(destination).stat().st_size:
        raise ValueError("Empty export. Check the start time.")


def studio():
    import gi
    import threading
    gi.require_version("Gtk", "3.0")
    from gi.repository import Gtk, Gdk, GLib
    style = Gtk.CssProvider()
    style.load_from_data(b"""
    window { font-family: "Inter", "Cantarell", sans-serif; font-size: 14px; background: #0f1012; }
    label { color: #eeeeef; font-size: 14px; }
    .hero { font-size: 30px; letter-spacing:-1px; font-weight:600; color:#fafaff; }
    .muted { color: #b7b8c5; font-size: 13px; }
    button, entry, spinbutton { background: #1d1e22; color: #edf4ff; text-shadow:none;
      box-shadow:none; border:1px solid #34353e; border-radius:10px; padding:8px; }
    button:hover { background:#30313b; }
    button.go, button.go label {background:#5956d4; color:#ffffff; font-weight:bold;}
    button.go:disabled {background:#30445c;}
    menu { background:#1d1e22; } menu label {color:#efefff;} .kicker {color:#bab6ff; font-size:11px; letter-spacing:1.5px; font-weight:600;} button.go:hover, button.go:hover label {background:#6965e5;}
    """)
    Gtk.StyleContext.add_provider_for_screen(Gdk.Screen.get_default(),style,700)
    window = Gtk.Window(title="ClipHarbor • Clip tools")
    window.set_border_width(26)
    window.set_default_size(520, -1)
    window.connect("destroy", Gtk.main_quit)
    grid = Gtk.Grid(column_spacing=14,row_spacing=15)
    window.add(grid)

    def label(text,x,y,width=2,css="muted"):
        item = Gtk.Label(label=text,xalign=0)
        item.get_style_context().add_class(css)
        grid.attach(item,x,y,width,1)
        return item

    label("CLIPHARBOR    /    LOCAL EXPORT",0,0,css="kicker")
    label("Clip tools",0,1,css="hero")
    label("Choose a recording and export a separate copy.",0,2)
    source = Gtk.FileChooserButton(title="Choose a recording")
    grid.attach(source,0,3,2,1)
    label("Start · seconds",0,4,1)
    label("Length · seconds",1,4,1)
    start = Gtk.SpinButton.new_with_range(0,86400,.1)
    length = Gtk.SpinButton.new_with_range(.1,86400,.1)
    length.set_value(15)
    for i,spin in enumerate((start,length)):
        spin.set_hexpand(True)
        grid.attach(spin,i,5,1,1)
    label("Output",0,6)
    mode = Gtk.ComboBoxText()
    for item in MODES:
        mode.append_text(item)
    mode.set_active(0)
    mode.connect('changed',lambda c:length.set_sensitive(c.get_active()!=4))
    grid.attach(mode,0,7,2,1)
    go = Gtk.Button(label="Export a copy…")
    go.get_style_context().add_class("go")
    grid.attach(go,0,8,2,1)
    status = label("Choose a recording to begin.",0,9)
    status.set_line_wrap(True)
    status.set_max_width_chars(52)
    label("Shanmukh Sharma   ·   ClipHarbor",0,10)
    busy = [False]
    window.connect('delete-event',lambda *_:busy[0])

    def done(message):
        busy[0]=False
        go.set_sensitive(True)
        status.set_text(message)
        return False

    def save(_):
        path=source.get_filename()
        if not path:
            status.set_text("Select a local video first.")
            return
        ext=('mp4','mp4','gif','m4a','png')[mode.get_active()]
        dialog=Gtk.FileChooserDialog(title="Export to a new file",transient_for=window,
                                     action=Gtk.FileChooserAction.SAVE)
        dialog.add_buttons("Cancel",Gtk.ResponseType.CANCEL,"Export",Gtk.ResponseType.OK)
        dialog.set_current_name(Path(path).stem+'-clip.'+ext)
        dest=dialog.get_filename() if dialog.run()==Gtk.ResponseType.OK else None
        dialog.destroy()
        if not dest:
            return
        if not dest.lower().endswith('.'+ext):
            dest+='.'+ext
        if Path(dest).exists():
            status.set_text("Choose a new name. Existing files are protected.")
            return
        args=(path,mode.get_active_text(),start.get_value(),length.get_value(),dest)
        busy[0]=True
        go.set_sensitive(False)
        status.set_text("Exporting… Keep this window open.")
        def run():
            try:
                export(*args)
                message="Saved "+dest
            except (ValueError,OSError) as error:
                message=str(error)
            GLib.idle_add(done,message)
        threading.Thread(target=run).start()
    go.connect("clicked",save)
    window.show_all()
    Gtk.main()


if __name__ == "__main__":
    studio()
