# Auto File Organizer

![Python Version](https://img.shields.io/badge/python-3.8%2B-blue.svg)

A simple but powerful Python script to automatically organize files in a directory into subfolders based on their file extension. Say goodbye to messy "Downloads" folders!

## Features

-   **Automatic Sorting**: Scans a target directory and moves files into categorized folders (e.g., `Images`, `Documents`, `Videos`).
-   **Customizable**: Easily extend the script by adding new file extensions and destination folders in the `DEST_DIRS` dictionary.
-   **Smart Creation**: Automatically creates destination folders if they don't already exist.
-   **Safe**: Only moves files, it does not delete anything. It also skips over sub-directories in the target folder.
-   **No Dependencies**: Uses only Python's standard libraries (`os`, `shutil`, `argparse`).

## Installation

No installation is needed as this script uses only standard Python libraries.

1.  Clone this repository or download the `organizer.py` file.
    ```bash
    git clone https://github.com/your-username/auto-file-organizer.git
    cd auto-file-organizer
    ```
2.  Ensure you have Python 3 installed on your system.

## Usage

Run the script from your terminal, providing the path to the directory you want to organize as an argument.

```bash
python organizer.py /path/to/your/messy/folder
```

**Example:** To organize your `Downloads` folder:
```bash
# On macOS/Linux
python organizer.py ~/Downloads

# On Windows
python organizer.py C:\Users\YourUser\Downloads
```

### Before Running the Script:
```
- Downloads/
  |-- report.pdf
  |-- vacation.jpg
  |-- setup.exe
  |-- budget.xlsx
  |-- song.mp3
```

### After Running the Script:
The script will create new folders and move the files accordingly.
```
- Downloads/
  |-- Documents/
  |   |-- report.pdf
  |   |-- budget.xlsx
  |
  |-- Images/
  |   |-- vacation.jpg
  |
  |-- Executables/
  |   |-- setup.exe
  |
  |-- Audio/
      |-- song.mp3
```

## How to Customize

You can add new file types or change the destination folders by editing the `DEST_DIRS` dictionary at the top of the `organizer.py` file.

For example, to move all `.csv` files into a `Data` folder, simply add a new line:
```python
DEST_DIRS = {
    # ... other mappings
    ".csv": "Data",
}
```

## License
This project is licensed under the MIT License. See the [LICENSE](LICENSE) file for details.
