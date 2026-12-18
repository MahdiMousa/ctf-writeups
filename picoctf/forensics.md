# picoCTF: Forensics

Flags are shown as `picoCTF{...}`.

---

## information
**Challenge:** A JPG "with something hidden".

```bash
exiftool cat.jpg
```
The `License` field holds a base64 string:

```bash
echo '<license-value>' | base64 -d
```
**Learned:** metadata (EXIF) is one of the first places to look.

## Glory of the Garden
**Challenge:** A garden image.

```bash
strings garden.jpg | grep picoCTF
# or: xxd garden.jpg | tail
```
The flag is appended after the end of the JPEG data.

**Learned:** image viewers ignore bytes after the end-of-image marker, so data can hide there.

## extensions
**Challenge:** A `.txt` file that isn't text.

```bash
file flag.txt          # PNG image data
mv flag.txt flag.png
```
**Learned:** extensions lie; magic bytes don't.

## Matryoshka doll
**Challenge:** An image containing an image containing an image...

```bash
binwalk -e dolls.jpg
cd _dolls.jpg.extracted/base_images/
binwalk -e 2_c.jpg
# repeat until flag.txt appears
```
**Learned:** `binwalk` finds and extracts files embedded inside other files.

## Wireshark doo dooo do doo
**Challenge:** A packet capture (`.pcapng`).

**Approach:** Open in Wireshark → right-click a TCP packet → *Follow → TCP Stream*. One stream contains text like `Gur synt vf cvpbPGS{...}`, which is ROT13.

**Learned:** following TCP streams rebuilds whole conversations from packets.

## tunn3l v1s10n
**Challenge:** A file that won't open as an image.

**Approach:** `xxd` shows a `BM` header, so it's a BMP with broken header fields. Fixing the data offset (to `0x36`) and raising the image height in a hex editor reveals the hidden part of the picture with the flag.

**Learned:** knowing file format headers lets you repair "corrupted" files by hand.
