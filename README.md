# STEMEd+ Commons brand files

The logo, board icons, HuMeta icons, typeface, and colors used by [STEMEd+ Commons](https://stemedplus.org),
its boards, and HuMeta. For more about STEMEd+ Commons, visit **https://stemedplus.org**.

## What's here

| Folder | Contents |
|---|---|
| `logo/` | `stemedplus-commons-logo.png` (for light backgrounds) and `stemedplus-commons-logo-white.png` (for dark backgrounds), 703 × 243 px; `stemedplus-icon-512.png` and `stemedplus-icon-64.png`, the S+ app and browser-tab icon |
| `icons/` | One icon per board, 192 × 192 px: jobs, funding, conferences, deadlines, digest, programs, collaborators, professional development |
| `icons/humeta/` | HuMeta icons, 192 × 192 px (see below) |
| `fonts/` | `manrope.woff` (Manrope, the STEMEd+ typeface) and its license, `OFL.txt` |
| `scripts/` | `humeta_icons.py`, which draws the HuMeta profile, code and researcher icons |

## HuMeta icons

| File | Stands for | First used |
|---|---|---|
| `humeta-portal.png` | The HuMeta Portal | STEMEd+ start-here page |
| `humeta-library-catalogue.png` | The HuMeta library catalogue | STEMEd+ start-here page |
| `humeta-profile.png` | The HuMeta profile (metadata fields and vocabularies) | HuMeta ecosystem figure |
| `humeta-code.png` | HuMeta's code repository | HuMeta ecosystem figure |
| `humeta-researcher.png` | A researcher using HuMeta | HuMeta ecosystem figure |

They share one style: a soft green background with two pale circles, a dark green outline, and red,
sage and gold accents. Draw new HuMeta icons in the same style.

## Adding a new icon

**Every new logo or icon goes here**, for STEMEd+ Commons, its boards, or HuMeta, in the same pull
request as the page that first uses it or right after:

1. Add the PNG to the right folder (`icons/` for a board, `icons/humeta/` for HuMeta, `logo/` for
   a logo), 192 × 192 px for icons, named `stemedplus-<board>.png` or `humeta-<thing>.png`.
2. If a script draws it, put or update the script in `scripts/`, so it can be drawn again.
3. Add a row to the table above saying what it stands for and where it is first used.
4. Pages and sites copy icons from here; when an icon changes, update it here first.

## Using the logo

* **Don't stretch, squash, crop, or recolor it.** Resize it only in proportion.
* Use `stemedplus-commons-logo.png` on light backgrounds and
  `stemedplus-commons-logo-white.png` on dark backgrounds, such as the STEMEd+ green.
* Give it the alt text **"STEMEd+ Commons logo"**:

  ```html
  <img src="stemedplus-commons-logo.png" alt="STEMEd+ Commons logo">
  ```

## Colors

| Color | Hex |
|---|---|
| Green | `#014704` |
| Dark green | `#013303` |
| Body text | `#33402f` |
| Muted | `#4a564a` |
| Soft green | `#e9f2e9` |
| Line | `#c6dcc7` |
| Rust | `#993319` |

## Typeface

STEMEd+ uses [Manrope](https://github.com/googlefonts/manrope). To use the copy here on a web page:

```css
@font-face {
  font-family: "Manrope";
  src: url("manrope.woff") format("woff");
}
body { font-family: "Manrope", sans-serif; }
```

## License

The logo and icons are © 2026 STEMEd+ Commons. You may use them to refer to
STEMEd+ Commons, but not to suggest that STEMEd+ Commons endorses you or your work. Manrope is
licensed under the SIL Open Font License 1.1. See [LICENSE](LICENSE).
