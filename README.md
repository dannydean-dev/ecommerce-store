# 🛒 E-Commerce Store

**A complete online store that's ready to use!** 

Perfect for:
- 🚀 Starting your own online business
- 📚 Learning web development
- 🛍️ Selling products online

## What's Included

✅ **Shopping cart** - Customers can buy products  
✅ **User accounts** - Registration and login  
✅ **Admin panel** - Manage products easily  
✅ **Mobile friendly** - Works on phones and tablets  
✅ **Secure** - Safe for real customers

## 🚀 Quick Start

### Method 1: Super Easy (Docker)

```bash
# 1. Download the project
git clone <your-repo-url>
cd ecommerce-store

# 2. Start everything
docker-compose -f docker-compose-dev.yaml up --build

# 3. Open http://localhost:8000 in your browser
```

**That's it!** Your store is running! 🎉

### Method 2: Step by Step

**Step 1:** Install Python packages
```bash
cd backend
python -m venv venv
# Windows: venv\Scripts\activate
# Mac/Linux: source venv/bin/activate
pip install -r requirements.txt
```

**Step 2:** Build the website
```bash
cd ..
npm install
# Windows: build.bat
# Mac/Linux: ./build.sh
```

**Step 3:** Setup database
```bash
cd backend
cp env.example .env
python manage.py migrate
python manage.py createsuperuser
python manage.py create_real_products
```

**Step 4:** Start the server
```bash
python manage.py runserver
# Open http://localhost:8000
```

## 🌐 Make It Live Online

**Ready to go live?** Here's how:

1. **Install production packages**
   ```bash
   pip install -r requirements-prod.txt
   ```

2. **Configure your settings**
   - Copy `backend/env.example` to `backend/.env`
   - Set `DEBUG=False`
   - Add your website domain

3. **Deploy**
   ```bash
   python manage.py migrate
   python manage.py collectstatic
   gunicorn ecommerce.wsgi:application
   ```

**Need help?** Most hosting services (like Heroku, DigitalOcean) have guides for Django apps!

## 🛠️ Common Tasks

```bash
# Add sample products
python manage.py create_real_products

# Create admin account
python manage.py createsuperuser

# Update database
python manage.py migrate
```

## 🎨 Make It Yours

- **Add products**: Go to `/admin/` in your browser
- **Change colors**: Edit `tailwind.config.js`
- **Customize pages**: Modify files in `backend/templates/`

## 📚 Learn More

- **Django**: https://docs.djangoproject.com/
- **Tailwind CSS**: https://tailwindcss.com/docs
- **Alpine.js**: https://alpinejs.dev/