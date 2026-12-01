---
title: AI Recognition & OCR — Advanced Features of Renomee
description: Deep dive into Renomee AI's advanced capabilities including content-aware renaming, OCR for scanned PDFs, regex mode, JavaScript scripting, batch operations, metadata variables, and CLI usage.
---

# AI Recognition & OCR — Advanced Features

This guide covers Renomee AI's advanced capabilities beyond basic renaming rules.

## 🔥 Content-Aware File Extraction

Renomee's core advantage: it doesn't just look at filenames — it reads **inside** your files.

### How It Works

```
Traditional tools:
  User instruction → Generic template → Rename (blind guessing)

Renomee:
  User instruction → AI understands intent → Requests content permission
                   → App extracts locally → AI generates rule from real content
                   → Accurate, context-aware rename
```

**Key principles:**

- ✅ **Intent-aware** — AI decides which fields to extract based on your instruction
- ✅ **Content-driven** — Rules are generated from actual file content, not templates
- ✅ **Privacy-first** — Content is extracted locally on your device (except OCR)
- ✅ **Accurate output** — Every file gets a name that reflects its actual content

---

### Supported File Types & Extraction Specs

#### 📄 PDF (`.pdf`)

**Extraction:** 🏠 Local (text-based) / ☁️ OCR (scanned or image pages)  
**Size limit:** ≤ 50 MB | **Pages analyzed:** up to 10 pages (first 1,000 chars per page)

| Field | Path | Description |
|---|---|---|
| Document title | `metadata.title` | From PDF metadata or extracted from first line |
| Author | `metadata.author` | From PDF metadata |
| Subject | `metadata.subject` | From PDF metadata |
| Keywords | `metadata.keywords` | From PDF metadata |
| Body preview | `text_preview` / `page_1` | First 1,000 characters |
| Section headings | `headings` | Auto-detected headings (up to 10) |
| Page count | `page_count` | Total pages in document |
| Scanned flag | `is_scanned` | `true` = scanned PDF, OCR required |

**Smart OCR fallback 🔥**

- **Text pages** — extracted directly, fast
- **Scanned PDFs** — OCR triggered automatically after user consent
- **Sparse pages** (covers, charts) — OCR fallback kicks in when text is minimal
- **Mixed documents** — each page analyzed independently for best extraction method

**Examples:**

```
Rename by PDF title:
  document1.pdf → AI_in_Image_Recognition_Zhang_2024.pdf

Rename scanned invoice:
  scan001.pdf → Purchase_Contract_VendorA_20240316.pdf  (OCR)

Rename image-cover contract:
  contract.pdf → Software_Dev_Contract_PartyA_2024.pdf  (OCR fallback)
```

---

#### 📝 Word Document (`.docx`)

**Extraction:** 🏠 Local | **Size limit:** ≤ 50 MB | **Range:** first 2 pages + metadata

| Field | Path | Description |
|---|---|---|
| Document title | `metadata.title` | From Word document properties |
| Body preview | `text_preview` / `page_1` | First 1,000 characters |
| Section headings | `headings` | Auto-detected heading hierarchy |

---

#### 📊 Excel / CSV (`.xlsx`, `.xls`, `.csv`)

**Extraction:** 🏠 Local | **Size limit:** ≤ 50 MB | **Range:** first 3 sheets, 10 rows each

| Field | Path | Description |
|---|---|---|
| Sheet names | `sheet_names` | e.g., `["Sales", "Inventory", "Summary"]` |
| Column headers | `column_headers` | First row of each sheet |
| Row count | `row_count` | Total rows across all sheets |
| Text preview | `text_preview` | First 10 rows of sheet 1 |

---

#### 🖼️ Images (`.jpg`, `.jpeg`, `.png`, `.heic`, `.webp`, `.tiff`)

**Extraction:** 🏠 Local (EXIF) / ☁️ OCR (text in image)  
**Size limit:** No limit (EXIF is instant; OCR works on large images)

| Field | Path | Description |
|---|---|---|
| Capture time | `exif.DateTimeOriginal` | Exact moment shutter was pressed |
| Camera make | `exif.Make` | e.g., `Apple`, `Canon`, `Sony` |
| Camera model | `exif.Model` | e.g., `iPhone 15 Pro`, `EOS R5` |
| Lens | `exif.LensModel` | e.g., `24-70mm f/2.8` |
| Aperture | `exif.FNumber` | e.g., `f/2.8` |
| Shutter speed | `exif.ExposureTime` | e.g., `1/500s` |
| ISO | `exif.ISO` | e.g., `ISO800` |
| Focal length | `exif.FocalLength` | e.g., `50mm` |
| GPS coordinates | `gps.latitude` / `gps.longitude` | Shooting location |
| Dimensions | `width` / `height` | Pixel dimensions |
| OCR text | `ocr_text` | Text recognized in image (requires consent) |

---

#### 🎵 Audio (`.mp3`, `.flac`, `.wav`, `.aac`, `.ogg`, `.m4a`, `.wma`)

**Extraction:** 🏠 Local (ID3 / audio tags) | **Size limit:** None

| Field | Path | Description |
|---|---|---|
| Track title | `audio_tags.title` | Song name from ID3 tag |
| Artist | `audio_tags.artist` | Performing artist |
| Album artist | `audio_tags.albumartist` | Useful for compilations |
| Album | `audio_tags.album` | Album name |
| Year | `audio_tags.year` | Release year |
| Genre | `audio_tags.genre` | e.g., `Pop`, `Jazz` |
| Track number | `audio_tags.track` | Position in album |
| Duration | `duration` | Seconds (float), e.g., `267.5` |
| Bitrate | `bitrate` | bps, e.g., `320000` (= 320 kbps) |
| Sample rate | `sampleRate` | Hz, e.g., `44100` |

---

#### 🎬 Video (`.mp4`, `.mkv`, `.webm`, `.avi`, `.mov`, `.m4v`)

**Extraction:** 🏠 Local (metadata only — video stream not loaded) | **Size limit:** None

| Field | Path | Description |
|---|---|---|
| Title | `audio_tags.title` | Title tag in video metadata |
| Width | `width` | Pixel width, e.g., `1920` |
| Height | `height` | Pixel height, e.g., `1080` |
| Frame rate | `fps` | e.g., `30`, `60` |
| Duration | `duration` | Seconds, e.g., `5400` (= 90 min) |
| Bitrate | `bitrate` | Total bitrate (bps) |
| Codec | `codec` | e.g., `H.264`, `H.265`, `AV1` |

---

#### 📃 Text-based Files (`.txt`, `.md`, `.json`, `.xml`, `.csv`, etc.)

**Extraction:** 🏠 Local | **Size limit:** ≤ 10 MB  
**Supported formats:** `.txt` `.md` `.log` `.csv` `.json` `.xml` `.html` `.css` `.js` `.py` and 20+ more

| Field | Path | Description |
|---|---|---|
| Text preview | `text_preview` | First 500 characters |
| Text length | `text_length` | Character count |
| Markdown headings | `headings` | `#`-prefixed headings, up to 10 (`.md` only) |
| CSV column headers | `column_headers` | First row (`.csv` only) |
| JSON top-level keys | `keywords` | Up to 20 keys (`.json` only) |

---

### Extraction Summary

| Type | Formats | Size Limit | Method | Key Fields |
|---|---|---|---|---|
| PDF | `.pdf` | ≤ 50 MB | 🏠 / ☁️ OCR | Title, author, body, headings, page count |
| Word | `.docx` | ≤ 50 MB | 🏠 Local | Title, body, headings |
| Excel/CSV | `.xlsx` `.xls` `.csv` | ≤ 50 MB | 🏠 Local | Sheet names, column headers, row count |
| Images | `.jpg` `.png` `.heic` `.webp` | No limit | 🏠 EXIF / ☁️ OCR | Date, camera, GPS, dimensions, OCR text |
| Audio | `.mp3` `.flac` `.wav` `.aac` | No limit | 🏠 Local | Title, artist, album, year, duration |
| Video | `.mp4` `.mkv` `.webm` `.avi` | No limit | 🏠 Local | Resolution, duration, fps, codec |
| Text | `.txt` `.md` `.json` 30+ | ≤ 10 MB | 🏠 Local | Preview, headings, JSON keys |

> 🏠 **Local extraction** = file content never leaves your device.  
> ☁️ **OCR** = uploaded to server for text recognition; requires separate user consent.

---

## 🎯 Regex Mode

For power users who need precise pattern matching.

### Enabling Regex

Prefix your rule with `[REGEX]`:

```
[REGEX] ^IMG_(\d+) → Photo_$1
```

### Common Patterns

#### Extract numbers

```regex
[REGEX] .*?(\d+).* → File_$1
```

```
IMG_0001_photo.jpg  →  File_0001.jpg
test123abc.txt      →  File_123.txt
```

#### Replace spaces with underscores

```regex
[REGEX] \s+ → _
```

```
my photo file.jpg   →  my_photo_file.jpg
```

#### Remove special characters

```regex
[REGEX] [^\w\s.-] → 
```

```
file@#$name.txt     →  filename.txt
```

#### Reformat dates

```regex
[REGEX] (\d{4})-(\d{2})-(\d{2}) → $3-$2-$1
```

```
2025-01-26_report.pdf  →  26-01-2025_report.pdf
```

### Capture Group Variables

| Variable | Meaning |
|---|---|
| `$1`, `$2`, … | Captured group content |
| `$&` | Entire match |
| `` $` `` | Content before the match |
| `$'` | Content after the match |

---

## 📝 Script Mode (JavaScript)

Write custom renaming logic using JavaScript.

### Enabling Script Mode

Click the **⚡ Script** button, or prefix your rule with `[SCRIPT]`.

### Basic Script

```javascript
// Return the new filename (including extension)
function rename(file) {
  return file.name.toUpperCase() + file.ext;
}
```

### The `file` Object

| Property | Type | Description |
|---|---|---|
| `file.name` | string | Filename without extension |
| `file.ext` | string | Extension including dot (`.jpg`) |
| `file.fullName` | string | Full filename with extension |
| `file.path` | string | Full file path |
| `file.size` | number | File size in bytes |
| `file.created` | Date | Creation timestamp |
| `file.modified` | Date | Last modified timestamp |
| `file.index` | number | Current position in batch (0-based) |

### Useful Script Examples

#### Sort by size category

```javascript
function rename(file) {
  const mb = file.size / (1024 * 1024);
  const prefix = mb < 1 ? "[small]" : mb < 10 ? "[medium]" : "[large]";
  return prefix + "_" + file.fullName;
}
```

#### Zero-padded sequence

```javascript
function rename(file) {
  const num = String(file.index + 1).padStart(4, "0");
  return `File_${num}${file.ext}`;
}
```

#### Date from modified time

```javascript
function rename(file) {
  const d = file.modified;
  const date = `${d.getFullYear()}${String(d.getMonth()+1).padStart(2,"0")}${String(d.getDate()).padStart(2,"0")}`;
  return `${date}_${file.name}${file.ext}`;
}
```

---

## 🔄 Batch Operations

### CSV Import

Specify exact names for each file via CSV:

```csv
original_filename,new_filename
photo1.jpg,2025-01-26_001.jpg
photo2.jpg,2025-01-26_002.jpg
```

**Steps:**  Menu → **Import** → **From CSV** → select file → Preview → Execute

### Recursive Processing

Enable **Recursive Mode** to process nested folders:

```
📁 Project/
   ├── src/components/
   ├── src/utils/
   └── tests/unit/
```

Options:
- ☑ **Keep directory structure** — files stay in their original folders
- ☐ **Flatten to root** — all files moved to the top-level folder
- ☑ **Add path prefix** — original path included in filename

### Batch Performance

Renomee uses a queue-based architecture to stay responsive during large jobs:

| Scenario | Volume | Avg. Time |
|---|---|---|
| Small files, metadata-only rename | 1,000+ files | < 5 seconds |
| Medium files (5 MB), content extraction | 50 files | 30–60 seconds |
| Large files (30–50 MB), content extraction | 20 files | 60–120 seconds |
| Mixed batch with OCR | 100 files | 2–5 minutes |

---

## 🎨 Conditional Renaming

Apply different rules based on file properties.

### IF-THEN Rules

```
IF {ext} = .jpg THEN Photo_{n3}
IF {ext} = .png THEN Image_{n3}
ELSE File_{n3}
```

### Condition Operators

| Operator | Example |
|---|---|
| `=` | `{ext} = .jpg` |
| `!=` | `{size} != 0` |
| `>` | `{size} > 1048576` |
| `CONTAINS` | `{name} CONTAINS "invoice"` |
| `STARTS` | `{name} STARTS "IMG"` |
| `ENDS` | `{name} ENDS "_draft"` |

Combine with `AND`, `OR`, `NOT`:

```
IF {ext} = .jpg AND {size} > 1048576 THEN HighRes_{n3}
ELSE IF {ext} = .jpg THEN LowRes_{n3}
ELSE {name}
END
```

---

## 📊 Metadata Variables

Use extracted metadata directly in your rename rules.

### EXIF Variables (Images)

```
{exif:Make}          # Camera brand
{exif:Model}         # Camera model
{exif:DateTime}      # Capture time
{exif:FocalLength}   # Focal length
{exif:ISO}           # ISO value
{exif:GPS}           # GPS location
```

**Example:**
```
Rule:   {exif:Make}_{exif:Model}_{n3}{ext}
Result: Canon_EOS-R5_001.jpg
```

### Document Variables (PDF / Word)

```
{doc:Title}      # Document title
{doc:Author}     # Author
{doc:Subject}    # Subject
{doc:Keywords}   # Keywords
{doc:Pages}      # Page count
```

### Audio / Video Variables

```
{audio:Title}       # Track title
{audio:Artist}      # Artist
{audio:Album}       # Album
{audio:Year}        # Year
{video:Duration}    # Duration
{video:Resolution}  # e.g., 1080p, 4K
```

### OCR Variable

```
{ocr:text}          # Full OCR text
{ocr:first_line}    # First recognized line
```

!!! tip "Let AI handle variables automatically"
    With AI Mode on, you don't need to specify variables manually. Just describe what you want in plain language — AI determines which fields to extract and builds the rule for you.

---

## 🔧 Command Line (CLI)

Renomee supports command-line usage for automation.

### Syntax

```bash
renomee [options] <path>
```

### Common Commands

```bash
# Rename all files in a folder by date
renomee --rule "{date}_{n3}{ext}" --path "/photos"

# Use a saved preset
renomee --preset "Photos by Date" --path "/photos"

# Recursive with filter
renomee --rule "{name}_backup{ext}" --path "/docs" --recursive

# Preview only (no actual rename)
renomee --rule "{date}_{n3}{ext}" --path "/photos" --dry-run
```

### CLI Options

| Option | Description |
|---|---|
| `--rule <rule>` | Rename rule |
| `--preset <name>` | Use a saved preset |
| `--path <path>` | Target file or folder |
| `--recursive` | Include subfolders |
| `--dry-run` | Preview without renaming |
| `--log <file>` | Write log to file |
| `--yes` | Skip confirmation prompts |
| `--filter <types>` | Filter by extension, e.g., `jpg,png` |

---

## 💡 Tips

### Keyboard Shortcuts

| Shortcut | Action |
|---|---|
| `Ctrl/Cmd + O` | Open folder |
| `Ctrl/Cmd + P` | Preview |
| `Ctrl/Cmd + Enter` | Execute rename |
| `Ctrl/Cmd + Z` | Undo |
| `Ctrl/Cmd + S` | Save preset |
| `F2` | Manual edit selected file |

### Pre-execution Checklist

Before clicking Execute:

- ✓ Preview results look correct
- ✓ No filename conflicts (yellow warnings)
- ✓ Important files are backed up
- ✓ Rule scope is what you intended
- ✓ Operation history is enabled (for undo)

---

**Next:** Check out the [How-To guides](../how-to/rename-pdf-by-title.md) for step-by-step walkthroughs of common rename tasks.
