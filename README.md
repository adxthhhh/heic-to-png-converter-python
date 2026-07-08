# 🐍 Python HEIC to PNG Converter

An interactive, menu-driven command-line tool built with Python that effortlessly bridges the gap between Apple's high-efficiency image format (`.HEIC`) and universally supported web/PC formats like `.JPG`, `.PNG`, and `.WEBP`. 

Whether you need to convert a single screenshot while preserving transparency or batch-dump an entire directory of iPhone photos onto your PC, this tool handles it cleanly in the terminal without relying on paid Windows extensions or third-party cloud converters.

## ✨ Features
* **Interactive CLI Menu:** Navigate conversions effortlessly with a simple numbered prompt—no need to memorize complex command-line arguments.
* **Smart Folder Scanning:** Automatically detects and lists all supported image files in the working directory so you can select them by number.
* **Batch Conversion:** Dump hundreds of `.HEIC` photos into the folder and convert them all to `.JPG` in a single pass.
* **Transparency Protection:** Automatically handles RGBA/palette color modes when converting to JPEG to prevent script crashes and artifacts.
* **Quality Optimization:** Configured by default to save converted files at 95% quality, striking the ideal balance between crisp visual clarity and storage efficiency.
* **100% Local & Private:** Runs completely offline on your machine—no files are ever uploaded to external servers.

## 🛠️ Tech Stack
* **Python 3.8+**
* **Pillow (PIL):** Core image processing and saving.
* **pillow-heif:** Adds native HEIC/HEIF decoding support to Pillow.
