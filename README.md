# CELLS
## Clean, Edit, List, Lookup Spreadsheets
**CELLS** is a simple and user-friendly tool to clean and edit spreadsheets. Built with Pandas, it allows users to clean, edit, and analyze spreadsheet data, making it perfect for anyone looking to explore their data and make small or large changes.

Users can choose to export their data as `.csv` or `.xlsx` (Excel) files, making it easier to fix common mistakes, compare prices, and find specific information across large datasets.

## About
Have you ever tried to find a specific product in a massive spreadsheet? CELLS saves you time and effort by doing the searching for you.

Leading or trailing spaces in words can be surprisingly annoying, especially after hours of searching through data. Don't worry — CELLS is here to clean up these kinds of mistakes.

## Features
### Cleaning
Say goodbye to common spreadsheet mistakes.

CELLS takes just a few seconds to remove common formatting issues through a simple yet efficient cleaning process. It takes care of your data by focusing on the most common and annoying inconsistencies while preserving the information itself.

### Editing
If cleaning does the heavy lifting, editing adds the finishing touches.

In just a few clicks, you can modify entire columns, rows, or even individual cells. This is perfect for fixing specific mistakes or removing unnecessary columns.

### Listing
Looking for something specific in your spreadsheet?

The listing feature allows users to filter data by searching for a specific word within a column. It's a great option for quickly and easily finding information in smaller spreadsheets.

### Lookup
Have you ever needed to perform a very specific search? If so, you've probably struggled with traditional spreadsheet cleaning tools.

CELLS makes it easy to find specific data by searching through columns, rows, and even cell names!

### Reading
Want to check your spreadsheet after making changes?

The reading feature allows you to view your spreadsheet after cleaning or editing it, making it easier to verify your changes and inspect your data.

## ⚙️ Installation

### Prerequisites

- Python 3.10+
- Git
- pip

### Installation Steps

1. Clone the repository:

   ```bash
   git clone https://github.com/pythonbyfrogs/CELLS.git
   cd cells
   ```

2. Run the installer:

   **Windows (PowerShell):**

   ```powershell
   .\installer\install.ps1
   ```

   **Linux:**

   ```bash
   installer/install.sh
   ```

3. Once the installation is complete, open a new terminal and run:

   ```bash
   cells
   ```

## Usage
Cleaning a spreadsheet with CELLS is easy! Just keep in mind that each command has its own workflow.
Below is a list of all available commands:

### Commands
```bash
cells read #Optional argument with the spreadsheets path
```
Reads a spreadsheet and displays its contents. You can provide the file path as an argument. If no path is provided, CELLS uses the current working directory.

```bash
cells clean #Path
```
Cleans the specified spreadsheet using a generic cleaning process, perfect for taking care of common formatting issues and doing the heavy lifting.

```bash
cells edit #Path
```
Allows users to modify columns, rows, and individual cells within the specified spreadsheet.

```bash
cells list #Path
```
Allows users to filter spreadsheet data by searching for a specific term, making it easier to find and read matching entries.

```bash
cells lookup #Path
```
Provides a search tool for finding specific information within a spreadsheet using detailed search criteria.

## Drink more water. 🥤
