# 05 · File Organizer: os & shutil

**Goal:** clean up a messy folder (like Downloads) by moving files into `Images/`, `Documents/`, `Videos/` and so on.

It is **safe by default**: without `--apply`, it only prints what it *would* do.

## Step-by-step build

1. **Map categories to extensions** in a dictionary (`CATEGORIES`).
2. **Write `category_for(filename)`**: get the extension with `os.path.splitext()`, lowercase it, and look it up.
3. **Loop over the folder** with `os.listdir()`. Skip sub-folders (`os.path.isfile`) and hidden files.
4. **Avoid overwriting** with `unique_path()`: if `report.pdf` exists, use `report (1).pdf`.
5. **Dry run first**: print the plan. Only call `os.makedirs()` and `shutil.move()` when `--apply` is passed.
6. **Print a summary** count per category.

## Run it

```bash
python organizer.py --demo                    # creates demo_downloads/ with sample files
python organizer.py demo_downloads            # preview
python organizer.py demo_downloads --apply    # actually move
```

```
MOVED: holiday.jpg -> Images/holiday.jpg
MOVED: resume.pdf -> Documents/resume.pdf
...
Summary: {'Images': 1, 'Documents': 2, 'Audio': 1, ...}
```

Practise on the demo folder before pointing it at your real Downloads.

## Level up

1. Add an `--undo` option that moves files back using a log file.
2. Sort by date instead (`2026/12/`) using `os.path.getmtime()`.
3. Run it automatically every day with Task Scheduler (Windows) or cron (Mac/Linux).
