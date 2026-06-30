# Auto File Organiser

A command-line script that scans a folder (e.g. your Downloads folder) and
automatically sorts files into categorised subfolders based on their file
extension: `Images/`, `Docs/`, `Code/`, `Videos/`, and `Others/` for anything
that doesn't match a known category (including files with no extension at all).

Every file moved (or skipped due to an error) is logged with a timestamp to
`moves.txt`, which is created inside the folder you organise.

## Problem it solves

Downloads/Desktop folders accumulate hundreds of unsorted files over time.
This script cleans that up in one run instead of manually dragging files
into folders.

## Requirements

This script only uses Python's standard library (`os`, `shutil`, `pathlib`,
`sys`, `datetime`) — no external packages needed. `requirements.txt` is
included (empty) to satisfy the assignment format / future extensions.

Python 3.7+ required.

## How to install

1. Clone or download this repo.
2. No `pip install` needed — standard library only.

## How to run

```bash
python organiser.py <folder_path>
```

Examples:

```bash
python organiser.py "C:/Users/you/Downloads"
python organiser.py ~/Downloads
python organiser.py ./testfolder
```

### Argument

| Argument | Description |
|---|---|
| `folder_path` | Path to the folder you want organised. Can be relative or absolute. |

## What it does, step by step

1. Scans every file directly inside the target folder (does not go into subfolders).
2. Looks at each file's extension and maps it to a category:
   - **Images**: .jpg, .jpeg, .png, .gif, .bmp, .svg, .webp, .heic
   - **Docs**: .pdf, .doc, .docx, .txt, .xlsx, .xls, .ppt, .pptx, .csv
   - **Code**: .py, .js, .html, .css, .java, .cpp, .c, .json, .ipynb
   - **Videos**: .mp4, .mov, .avi, .mkv, .webm
   - **Others**: anything not listed above, or files with no extension
3. Creates the category subfolder if it doesn't already exist.
4. Moves the file into that subfolder.
5. If a file with the same name already exists at the destination, it
   appends `_1`, `_2`, etc. instead of overwriting.
6. Logs every move (or skip) with a timestamp to `moves.txt`.
7. Prints live progress to the terminal as it works.

## Edge cases handled

- **Empty folder** — script reports 0 files moved, does not crash.
- **Files with no extension** — sorted into `Others/`, flagged in terminal output.
- **Folder doesn't exist / wrong path** — clear error message, no crash.
- **Permission denied on a file** — that file is skipped and logged, script continues.
- **Filename collisions** — destination filename is auto-renamed instead of overwriting.
- **Subfolders inside the target folder** — left untouched, not moved or recursed into.

## Example run (screenshot)

```
$ python organiser.py testfolder
Scanning folder: /home/user/file_organiser/testfolder
  'noext_file' has no extension — sorting into Others/
  Moved: noext_file -> Others/
  Moved: photo.jpg -> Images/
  Moved: movie.mp4 -> Videos/
  Moved: notes.txt -> Docs/
  Moved: script.py -> Code/
  'weird_file' has no extension — sorting into Others/
  Moved: weird_file -> Others/

Done. Moved 6 file(s), skipped 0.
Log written to: testfolder/moves.txt
```

*(Replace this with an actual screenshot of your own terminal run before submitting — the assignment requires a real screenshot, not just text output.)*

## Notes

- The script only processes files in the top level of the target folder; it
  will not recurse into subfolders (including the category folders it creates),
  so running it twice in a row on the same folder is safe.
- `moves.txt` accumulates a log across multiple runs (it appends, not overwrites).
