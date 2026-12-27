
#!/bin/bash

# CELLS Installer - Linux

set -e

# Configuration
SOURCE_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
INSTALL_DIR="$HOME/.local/share/cells"
BIN_DIR="$HOME/.local/bin"

echo "========================="
echo "     CELLS Installer"
echo "========================="

# Check dependencies
if ! command -v python3 &> /dev/null; then
    echo "Error: Python3 is not installed."
    exit 1
fi

# Check project files
if [ ! -f "$SOURCE_DIR/pyproject.toml" ] || [ ! -d "$SOURCE_DIR/src/cells" ]; then
    echo "Error: CELLS source files were not found."
    exit 1
fi

# Prepare directories
mkdir -p "$HOME/.local/share"
mkdir -p "$BIN_DIR"

# Copy project
echo "Installing CELLS..."

rm -rf "$INSTALL_DIR"
mkdir -p "$INSTALL_DIR"

cp -r "$SOURCE_DIR/src/cells" "$INSTALL_DIR/"
cp "$SOURCE_DIR/pyproject.toml" "$INSTALL_DIR/"

# Create virtual environment
echo "Creating virtual environment..."

python3 -m venv "$INSTALL_DIR/.venv"

# Install project and dependencies
echo "Installing dependencies..."

"$INSTALL_DIR/.venv/bin/python" -m pip install "$INSTALL_DIR"

# Create terminal command
echo "Creating terminal command..."

cat > "$BIN_DIR/cells" << EOF
#!/bin/bash
"$INSTALL_DIR/.venv/bin/cells" "\$@"
EOF

chmod +x "$BIN_DIR/cells"

echo "========================="
echo "   CELLS installed!"
echo "========================="

echo "Run with: cells"
echo "If command is not found, check if ~/.local/bin is in PATH."
