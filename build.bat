@echo off
echo 🚀 Building Django E-Commerce Frontend Assets...

REM Check if node_modules exists
if not exist "node_modules" (
    echo 📦 Installing dependencies...
    npm install
)

REM Create static directories if they don't exist
if not exist "backend\static\css" mkdir backend\static\css
if not exist "backend\static\js" mkdir backend\static\js

REM Build CSS with Tailwind
echo 🎨 Building Tailwind CSS...
npx tailwindcss -i ./frontend/src/input.css -o ./backend/static/css/tailwind.css --minify

REM Build JavaScript with Webpack
echo ⚡ Building JavaScript with Webpack...
npm run build

echo ✅ Build complete!
echo 📁 Static files generated in backend/static/
echo 🎯 Ready to run Django server!
pause
