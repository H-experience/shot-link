# shot-link

ShareX-style screenshots for Linux (Xfce, X11): press a key, drag a region, and a link to the picture is in your clipboard. No account needed.

It is one small Python script around `xfce4-screenshooter` and `curl`.

> **Screenshots are uploaded to a public file host.** Anyone who has the link can open the picture. Don't use it for anything private.

## Install

Debian, Ubuntu, Mint:

```sh
sudo apt install xfce4-screenshooter curl python3-gi gir1.2-gtk-3.0 libnotify-bin
git clone https://github.com/H-experience/shot-link.git
install -Dm755 shot-link/shot-link ~/.local/bin/shot-link
```

Then give it a key. In Xfce: **Settings > Keyboard > Application Shortcuts > Add**, enter the full path (for example `/home/you/.local/bin/shot-link`) and press the keys you want, such as Ctrl+Shift+4.

## Use

```sh
shot-link             # drag a region, Esc cancels
shot-link picture.png # upload an existing picture
```

- The link is copied to the clipboard and shown in a notification.
- Every screenshot also stays on your PC in `~/Pictures/Screenshots`. The links are listed in `links.txt` there.
- If the upload fails, the picture itself is copied to the clipboard instead.

## How long links live

The default is 72 hours. To change it, write one of `1h`, `12h`, `24h`, `72h` or `forever` into the settings file:

```sh
mkdir -p ~/.config/shot-link
echo 24h > ~/.config/shot-link/keep
```

For a single screenshot: `SHOT_KEEP=1h shot-link`

- `1h` to `72h` use [Litterbox](https://litterbox.catbox.moe), which deletes the picture by itself.
- `forever` uses [Catbox](https://catbox.moe). Uploads made without an account **can't be deleted by you** afterwards.

Both are run by Catbox, not by this project. Their rules apply to what you upload.

## Limits

- Made for and used on Xfce with X11. It isn't made for Wayland.
- Pictures only, no video or GIF recording.

## License

MIT
