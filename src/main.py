import os
import shutil

from copystatic import copy_files_recursive
from gencontent import generate_pages_recursive

# Path configurations
dir_path_static = "./static"
dir_path_public = "./public"
dir_path_content = "./content"
template_path = "./template.html"


def main():
    """
    The main entry point for the Static Site Generator.
    Coordinates cleaning the build directory, copying assets, and generating pages.
    """
    print("Deleting public directory...")
    if os.path.exists(dir_path_public):
        shutil.rmtree(dir_path_public)

    print("Copying static files to public directory...")
    copy_files_recursive(dir_path_static, dir_path_public)

    print("Generating content...")
    generate_pages_recursive(
        dir_path_content,
        template_path,
        dir_path_public,
    )
    
    print("\nBuild complete! View your site at: http://localhost:8888")


if __name__ == "__main__":
    main()
