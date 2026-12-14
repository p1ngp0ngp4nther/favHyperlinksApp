# Link Dropper Dashboard

A lightweight productivity tool to quickly save, organize, and access your most-used URLs in a visual 20x10 grid dashboard.

## Features

- **Quick Drop GUI**: A small, "always-on-top" Python window to capture links instantly.
- **Drag & Drop Support**: Drag tabs directly from Firefox (or other browsers) or paste URLs into the tool.
- **Smart Organization**: 
    - Choose a row (1-10) for your link.
    - The app automatically finds the next available slot in that row.
- **Dynamic Web Dashboard**: A clean, dark-themed grid (20 columns x 10 rows) accessible via any browser.
- **Auto-Sync**: The dashboard polls for changes every 2 seconds—no manual refresh needed.
- **Link Management**:
    - **Click**: Open the link in a new tab.
    - **Right-Click**: Delete a link.
    - **Smart Shifting**: When a link is deleted, all following buttons in that row automatically shift left to close the gap.

## Prerequisites

- **Python 3.x**
- No external Python libraries are required (uses standard libraries: `tkinter`, `json`, `http.server`, etc.).

## Setup & Usage

1. **Clone the repository**:
   ```bash
   git clone https://github.com/p1ngp0ngp4nther/favHyperlinksApp
   cd favHyperlinksApp
   ```

2. **Initialize Data**:
   The app uses `links.json` to store your data. You can start fresh or use the example:
   ```bash
   cp links.example.json links.json
   ```

3. **Run the Application**:
   ```bash
   python app.py
   ```

4. **Using the Tool**:
   - **Add Links**: Drag a URL into the Python window or paste it. Enter a short caption (e.g., "GH" for GitHub) and select a row.
   - **Open Dashboard**: Click the "Dashboard im Browser öffnen" button in the GUI.
   - **Manage**: Right-click any active button on the web page to delete it.

## Project Structure

- `app.py`: The Python backend (Tkinter GUI + HTTP Server + Logic).
- `index.html`: The frontend dashboard.
- `links.json`: Your saved links (ignored by git).
- `links.example.json`: A template file for initial setup.

## License
MIT License - Feel free to use and modify!
