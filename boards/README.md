# Sheetbase boards

Design reference exports imported on 25 October 2026. These snapshots describe design proposals; they do not establish implemented or accepted product behavior.

- [Browse the HTML boards](html/index.html): 152 boards with links between screens and light/dark controls. Bundled components and fonts remain alongside the export so its relative paths work.
- [Light screenshots](screenshots/light/): 152 PNGs grouped into the original 17 numbered sections.
- [Dark screenshots](screenshots/dark/): the same 152 boards in dark mode, with matching names and sections.

To browse locally, run this from the repository root:

```sh
python3 -m http.server 8000 --directory boards/html
```

Then open <http://localhost:8000>.

The supplied Help Centre page has four broken links to `HelpRecords.dc.html` anchors. These were preserved from the original export.

## Source archives

- `sheetbase-boards (1).zip` supplied the screenshots.
- `sheetbase-boards-html.zip` supplied the HTML, components, and fonts.

The original archives remain in Downloads. Extracted file contents were verified against the ZIP entries. Screenshot filenames were decoded as UTF-8 to restore punctuation; their numbered sections and descriptive names were preserved. Font licenses and supporting files remain in the HTML export.
