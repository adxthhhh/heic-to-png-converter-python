import os
import sys
from pathlib import Path
from PIL import Image
from pillow_heif import register_heif_opener

# 1. Register HEIC support with Pillow
register_heif_opener()

# Supported input/output extensions
SUPPORTED_EXTENSIONS = ('.heic', '.jpg', '.jpeg', '.png', '.webp', '.bmp', '.tiff')

def convert_image(input_path, output_path):
    """Converts an image to the target format detected from output_path extension."""
    try:
        with Image.open(input_path) as img:
            # Handle color mode for JPEG (which does not support transparency)
            if output_path.lower().endswith(('.jpg', '.jpeg')) and img.mode in ('RGBA', 'P'):
                img = img.convert('RGB')
                
            # Save the image (quality=95 preserves high clarity for JPEGs/WebPs)
            img.save(output_path, quality=95)
            print(f"\n✅ Success: Converted '{input_path}' -> '{output_path}'")
            return True
    except Exception as e:
        print(f"\n❌ Error converting '{input_path}': {e}")
        return False

def get_images_in_folder():
    """Returns a list of supported image files in the current directory."""
    current_dir = Path(".")
    images = []
    for file in current_dir.iterdir():
        if file.is_file() and file.suffix.lower() in SUPPORTED_EXTENSIONS:
            # Don't list the script itself if someone named it with an image extension
            if file.name != Path(__file__).name:
                images.append(file.name)
    return sorted(images)

def process_single_conversion(filename):
    """Guides the user through selecting an output format and converting."""
    if not os.path.exists(filename):
        print(f"\n⚠️ File '{filename}' was not found in the current folder.")
        return

    print(f"\nSelected: {filename}")
    print("Choose target format:")
    print("  1. JPG (Best for photos, smaller file size)")
    print("  2. PNG (Best for screenshots/graphics, preserves transparency)")
    print("  3. WEBP (Modern web format, high compression)")
    print("  4. Custom (Type your own full output filename)")
    
    choice = input("\nEnter choice (1-4): ").strip()
    
    base_name = Path(filename).stem
    
    if choice == '1':
        output_name = f"{base_name}.jpg"
    elif choice == '2':
        output_name = f"{base_name}.png"
    elif choice == '3':
        output_name = f"{base_name}.webp"
    elif choice == '4':
        output_name = input("Enter output filename (e.g., my_photo.png): ").strip()
        if not output_name:
            print("Invalid filename. Aborting.")
            return
    else:
        print("Invalid choice. Aborting.")
        return

    if filename.lower() == output_name.lower():
        print("\n⚠️ Output filename is identical to input! Please choose a different extension or name.")
        return

    convert_image(filename, output_name)

def batch_convert_heic():
    """Converts all HEIC files in the current folder to JPG."""
    heic_files = [f for f in get_images_in_folder() if f.lower().endswith('.heic')]
    
    if not heic_files:
        print("\nℹ️ No .HEIC files found in the current folder.")
        return
        
    print(f"\nFound {len(heic_files)} HEIC file(s). Converting all to JPG...")
    success_count = 0
    for file_name in heic_files:
        output_name = f"{Path(file_name).stem}.jpg"
        if convert_image(file_name, output_name):
            success_count += 1
            
    print(f"\n🏁 Batch complete: {success_count}/{len(heic_files)} converted successfully.")

def main_menu():
    """Displays the interactive CLI menu."""
    while True:
        print("\n" + "="*45)
        print("       🐍 PYTHON IMAGE FORMAT CONVERTER       ")
        print("="*45)
        print("1. Select an image from current folder")
        print("2. Type a filename manually")
        print("3. Batch convert ALL '.HEIC' files to '.JPG'")
        print("4. Exit")
        print("="*45)
        
        choice = input("Enter your choice (1-4): ").strip()
        
        if choice == '1':
            images = get_images_in_folder()
            if not images:
                print("\n📂 No supported images found in the current folder.")
                continue
                
            print("\nAvailable images in current folder:")
            for idx, img_name in enumerate(images, 1):
                print(f"  {idx}. {img_name}")
            print(f"  0. Cancel / Back to menu")
            
            selection = input(f"\nSelect image number (1-{len(images)}): ").strip()
            if selection.isdigit():
                idx = int(selection)
                if idx == 0:
                    continue
                elif 1 <= idx <= len(images):
                    process_single_conversion(images[idx - 1])
                else:
                    print("⚠️ Invalid number selected.")
            else:
                print("⚠️ Please enter a valid number.")
                
        elif choice == '2':
            filename = input("\nEnter the exact filename (e.g., photo.HEIC): ").strip()
            if filename:
                process_single_conversion(filename)
                
        elif choice == '3':
            batch_convert_heic()
            
        elif choice == '4':
            print("\nGoodbye! 👋")
            sys.exit(0)
            
        else:
            print("\n⚠️ Invalid option. Please enter 1, 2, 3, or 4.")

if __name__ == "__main__":
    main_menu()