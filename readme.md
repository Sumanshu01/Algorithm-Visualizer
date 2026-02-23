<!--
Welcome to the Algorithm Visualizer repository README.
This file is designed to be visually appealing, informative, and easy to customize.
-->

# Algorithm Visualizer

![Visualizer Badge](https://img.shields.io/badge/Algorithm%20Visualizer-v1.0-blueviolet)
![Flask](https://img.shields.io/badge/Framework-Flask-2b6cb0)
![Python](https://img.shields.io/badge/Python-3.8%2B-3776AB)

A minimal, interactive web-based visualizer for common sorting, searching, and data-structure algorithms. Use it to learn algorithm behavior, step through operations, and compare performance visually.

---

## Table of Contents

- [Features](#features)
- [Quick Start](#quick-start)
- [Project Structure](#project-structure)
- [Algorithms Included](#algorithms-included)
- [Color Palette & Styling](#color-palette--styling)
- [Developer Details](#developer-details)

---

## Features

- Interactive visualizations for sorting and searching algorithms
- Clean UI with step controls, speed slider, and array size adjustment
- Lightweight Flask backend and static frontend assets
- Easy to extend: add algorithms in the `algorithms/` package

---

## Quick Start

Prerequisites:

- Python 3.8 or newer
- `pip` installed

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the app locally:

```bash
python app.py
# or
# set FLASK_APP=app.py && flask run
```

Open http://127.0.0.1:5000 in your browser.

Notes:

- The main entrypoint is `app.py` which serves the templates and static visualizer frontend.
- Frontend logic lives in `static/js/visualizer.js` and styles in `static/css/style.css`.

---

## Project Structure

| Path | Purpose |
|---|---|
| `app.py` | Flask app entrypoint that serves pages and APIs |
| `requirements.txt` | Python dependencies |
| `algorithms/` | Python modules implementing algorithms and helpers |
| `static/js/visualizer.js` | Frontend visualization logic |
| `static/css/style.css` | Visual styles and layout |
| `templates/` | Jinja2 templates for UI pages |

---

## Algorithms Included

| Category | Module/File | Algorithms |
|---:|:---|:---|
| Sorting | `sorting.py` | Selection Sort, Bubble Sort, Insertion Sort (extendable) |
| Searching | `searching.py` | Linear Search, Binary Search (visualized) |
| Data Structures | `data_structures.py` | (helpers / visualizable structures) |

Add or modify algorithm implementations inside the `algorithms` package — each algorithm should yield or return steps for the visualizer to animate.

---

## Color Palette & Styling

This visualizer uses a compact color palette that you can change in `static/css/style.css`.

| Name | Example |
|---|---|
| Primary | <span style="display:inline-block;padding:6px 12px;border-radius:6px;background:#6f42c1;color:#fff">#6f42c1</span> |
| Accent | <span style="display:inline-block;padding:6px 12px;border-radius:6px;background:#17a2b8;color:#fff">#17a2b8</span> |
| Success | <span style="display:inline-block;padding:6px 12px;border-radius:6px;background:#28a745;color:#fff">#28a745</span> |
| Danger | <span style="display:inline-block;padding:6px 12px;border-radius:6px;background:#dc3545;color:#fff">#dc3545</span> |
| Neutral (bg) | <span style="display:inline-block;padding:6px 12px;border-radius:6px;background:#f8f9fa;color:#212529">#f8f9fa</span> |

Tips:

- To change the main color scheme, update the CSS variables near the top of `static/css/style.css`.
- You can also add gradients to bars for richer visuals (use `background: linear-gradient(...)`).

---

## How to Extend

1. Implement a new algorithm function in `algorithms/<your_module>.py`.
2. Ensure it emits step data: a sequence of states (arrays, highlights, annotations).
3. Wire a UI control in `templates/visualizer.html` and `static/js/visualizer.js` to request/consume steps.

Example algorithm function signature suggestion:

```python
def bubble_sort_steps(arr: list) -> Iterator[dict]:
    # yield snapshots: {"array": [...], "highlight": [i,j], "note": "swapping"}
    ...
```

---

## Troubleshooting

- If assets aren't loading, confirm paths in `templates/*.html` point to `/static/...`.
- If Flask won't start, run `python -m pip install -r requirements.txt` and check Python version.

---

## Developer Details

| Role | Contact |
|---|---|
| Developer | Name: Sumanshu Jindal |
| Email | sumanshujindal01@gmail.com |
| GitHub | https://github.com/Sumanshu01 |
| LinkedIn | https://www.linkedin.com/in/sumanshu-jindal-5451b5310/ |

Replace the placeholders above with real contact details before publishing.

---

Thank you for using the Algorithm Visualizer — happy coding and visualizing! 🎨🧠
