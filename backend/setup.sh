#!/bin/bash
# Setup script for Linux/macOS

echo "🚀 Setting up Loan Approval System Backend..."

# Check if uv is installed
if ! command -v uv &> /dev/null; then
    echo "📦 Installing uv package manager..."
    curl -LsSf https://astral.sh/uv/install.sh | sh
    export PATH="$HOME/.cargo/bin:$PATH"
fi

# Create virtual environment
echo "🔧 Creating virtual environment..."
uv venv

# Activate virtual environment
echo "✅ Activating virtual environment..."
source .venv/bin/activate

# Install dependencies
echo "📚 Installing dependencies..."
uv pip install -e .

# Initialize database
echo "💾 Initializing database with seed data..."
uv run python -m seeds.initial_data

echo ""
echo "✅ Setup complete!"
echo ""
echo "To start the server, run:"
echo "  source .venv/bin/activate"
echo "  uv run python -m app.main"
echo ""
echo "Or use:"
echo "  uv run uvicorn app.main:app --reload"
echo ""
echo "API will be available at: http://localhost:8000"
echo "API Docs: http://localhost:8000/docs"
