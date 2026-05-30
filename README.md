# Static Site Generator (SSG)

A custom, Python-based static site generator that converts Markdown files into a styled HTML website.

## Features

- **Markdown to HTML:** Supports headings, paragraphs, bold/italic text, code blocks, quotes, links, and images.
- **Node-Based Architecture:** Uses a custom `HTMLNode` system for flexible and extensible HTML generation.
- **Recursive Generation:** Automatically mirrors your `content/` directory structure into the `public/` folder.
- **Static Asset Management:** Automatically copies everything from `static/` (CSS, images, etc.) to the final build.
- **Custom Templates:** Uses a `template.html` file to define the look and feel of every page.
- **Dark Mode Aesthetic:** Comes pre-configured with a "Luminari" dark theme for a polished look.

## Project Structure

- `src/`: The core Python logic for parsing and generation.
- `tests/`: A suite of unit tests verifying the parsing and node logic.
- `content/`: Where you write your website in Markdown.
- `static/`: For your CSS, images, and other static files.
- `public/`: The generated website (created automatically).
- `template.html`: The base HTML template for your pages.

## Getting Started

### Prerequisites

- Python 3.x installed on your system.

### How to Build

Run the following command from the project root:

```powershell
$env:PYTHONPATH = "src"; python src/main.py
```

### How to View

The generator builds your site into the `public/` directory. You can serve it locally using:

```powershell
python -m http.server 8888 --directory public
```

Then visit [http://localhost:8888](http://localhost:8888) in your browser.

## Running Tests

To ensure everything is working correctly, you can run the test suite:

```powershell
$env:PYTHONPATH = "src"; python -m unittest discover tests
```
