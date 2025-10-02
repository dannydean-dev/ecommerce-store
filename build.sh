#!/bin/bash

# Build script for Django E-Commerce with Tailwind CSS and Alpine.js

echo "🚀 Building Django E-Commerce Frontend Assets..."

# Check if node_modules exists
if [ ! -d "node_modules" ]; then
    echo "📦 Installing dependencies..."
    npm install
fi

# Create static directories if they don't exist
mkdir -p backend/static/css
mkdir -p backend/static/js

# Build CSS with Tailwind
echo "🎨 Building Tailwind CSS..."
npx tailwindcss -i ./frontend/src/input.css -o ./backend/static/css/tailwind.css --minify

# Build JavaScript with Webpack
echo "⚡ Building JavaScript with Webpack..."
npm run build

echo "✅ Build complete!"
echo "📁 Static files generated in backend/static/"
echo "🎯 Ready to run Django server!"
