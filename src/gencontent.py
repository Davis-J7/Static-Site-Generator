import os
from block_markdown import markdown_to_html_node

def extract_title(markdown):
    """
    Extracts the first H1 title from a markdown string.
    Raises ValueError if no H1 is found.
    """
    lines = markdown.split("\n")
    for line in lines:
        if line.startswith("# "):
            return line[2:].strip()
    raise ValueError("No title found in markdown")

def generate_page(from_path, template_path, dest_path):
    """
    Reads a markdown file, converts it to HTML, injects it into a template,
    and writes the result to the destination path.
    """
    print(f"Generating page from {from_path} to {dest_path} using {template_path}")
    
    with open(from_path, "r", encoding="utf-8") as f:
        markdown = f.read()
    
    with open(template_path, "r", encoding="utf-8") as f:
        template = f.read()
    
    # Convert markdown document to HTMLNode tree, then to HTML string
    node = markdown_to_html_node(markdown)
    html_content = node.to_html()
    
    # Extract page title for the <title> tag
    title = extract_title(markdown)
    
    # Inject content into template placeholders
    template = template.replace("{{ Title }}", title)
    template = template.replace("{{ Content }}", html_content)
    
    # Ensure destination directory exists
    dest_dir_path = os.path.dirname(dest_path)
    if not os.path.exists(dest_dir_path):
        os.makedirs(dest_dir_path)
    
    with open(dest_path, "w", encoding="utf-8") as f:
        f.write(template)

def generate_pages_recursive(dir_path_content, template_path, dest_dir_path):
    """
    Recursively processes all markdown files in a directory and generates 
    corresponding HTML files in the destination directory.
    """
    for filename in os.listdir(dir_path_content):
        from_path = os.path.join(dir_path_content, filename)
        dest_path = os.path.join(dest_dir_path, filename)
        if os.path.isfile(from_path):
            if filename.endswith(".md"):
                # Change extension from .md to .html for the destination
                dest_path = dest_path.replace(".md", ".html")
                generate_page(from_path, template_path, dest_path)
        else:
            # Recursively handle subdirectories
            generate_pages_recursive(from_path, template_path, dest_path)
