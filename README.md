# shot-link

ShareX-style screenshots for Linux (Xfce, X11): press a key, drag a region, and the **file path** is in your clipboard, ready to paste into a terminal, an editor or a chat with an AI. Nothing leaves your PC.

When you do want to share one, the **Screenshots** window shows your recent pictures and uploads only the ones you pick. No account needed.

![The Screenshots window, with demo pictures](docs/window.png)

## Install

Debian, Ubuntu, Mint:

```sh
sudo apt install xfce4-screenshooter curl python3-gi gir1.2-gtk-3.0 libnotify-bin
git clone https://github.com/H-experience/shot-link.git
cd shot-link && ./install.sh
```

Then give it a key: **Settings > Keyboard > Application Shortcuts > Add**, enter the full path (for example `/home/you/.local/bin/shot-link`) and press the keys you want, such as Ctrl+Shift+4. The window is in the menu as **Screenshots**.

`./install.sh --remove` takes it out again and leaves your pictures alone.

> **Updating from the first version?** The key used to upload every screenshot straight away. Now it only saves it and copies the path. `shot-link FILE` is now `shot-link --upload FILE`.

## The Screenshots window

| Button | Key | What it does |
|---|---|---|
| New screenshot | Ctrl+N | hides the window and lets you drag a region |
| Upload | Ctrl+U | uploads the selected pictures and copies the links |
| Copy link | Ctrl+L | copies links that still work |
| Copy path | Ctrl+C | copies the file path |
| Copy picture | Ctrl+Shift+C | copies the picture itself |
| Open | Enter | opens it in your picture viewer |
| Delete | Del | moves it to the Trash |

If you close the window during an upload, it finishes in the background and copies the link.

You can also drag pictures from the window straight into a chat or a folder.

## In a terminal

```sh
shot-link                      # drag a region, Esc cancels
shot-link --app                # the window
shot-link --upload picture.png # upload, link in the clipboard
shot-link --copy picture.png   # copy the picture itself
```

## Where uploads go

> **Anyone who has the link can open the picture.** Don't upload anything private.

You choose in the window:

| Service | Link works for | |
|---|---|---|
| [Litterbox](https://litterbox.catbox.moe) | 1 hour, 12 hours, 1 day or 3 days | deletes the picture by itself; 3 days is the default |
| [tmpfiles.org](https://tmpfiles.org) | 2 days | deletes the picture by itself; the link opens a page with the picture |
| [Catbox](https://catbox.moe) | forever | **you can't delete it** afterwards |

They are not run by this project, and their rules apply to what you upload. The file's own name is not sent.

The choice is stored in `~/.config/shot-link/keep` as `1h`, `12h`, `24h`, `72h`, `tmpfiles` or `forever`. For a single upload: `SHOT_KEEP=1h shot-link --upload picture.png`

Pictures are kept in `~/Pictures/Screenshots`. The links are listed in `links.txt` there.

## Limits

- Made for and used on Xfce with X11. It isn't made for Wayland.
- Pictures only, no video or GIF recording.
- WebP pictures only show a preview if your system can read them. Uploading them works either way.

## License

MIT
