# STEMEd+ Commons brand files

The logo, board icons, typeface, and colors used by [STEMEd+ Commons](https://stemedplus.org) and its
boards. For more about STEMEd+ Commons, visit **https://stemedplus.org**.

## What's here

| Folder | Contents |
|---|---|
| `logo/` | `stemedplus-commons-logo.png` (for light backgrounds) and `stemedplus-commons-logo-white.png` (for dark backgrounds), 703 × 243 px |
| `icons/` | One icon per board, 192 × 192 px: jobs, funding, conferences, deadlines, digest, programs, collaborators, professional development |
| `fonts/` | `manrope.woff` (Manrope, the STEMEd+ typeface) and its license, `OFL.txt` |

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
