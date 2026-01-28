#!/bin/bash
# Setup script for Django backend project

echo "Setting up Django backend project..."

# Set proxy configuration
export http_proxy="http://10.144.1.10:8080"
export https_proxy="http://10.144.1.10:8080"
export HTTP_PROXY="http://10.144.1.10:8080"
export HTTPS_PROXY="http://10.144.1.10:8080"
echo "Proxy configured: $http_proxy"

# Check if python3-venv is installed
if ! python3 -m venv --help &> /dev/null; then
    echo "Error: python3-venv is not installed."
    echo "Please install it with: sudo apt install python3-venv"
    exit 1
fi

# Create virtual environment
echo "Creating virtual environment..."
python3 -m venv venv

# Activate virtual environment
echo "Activating virtual environment..."
source venv/bin/activate

# Upgrade pip
echo "Upgrading pip..."
pip install --proxy $http_proxy --upgrade pip

# Install requirements
echo "Installing requirements..."
pip install --proxy $http_proxy -r requirements.txt

# Create Django project (if not already created)
if [ ! -d "backend" ]; then
    echo "Creating Django project..."
    django-admin startproject backend .
    echo "Django project created!"
else
    echo "Django project already exists."
fi

echo ""
echo "Setup complete!"
echo "To activate the virtual environment, run: source venv/bin/activate"
echo "To start the development server, run: python manage.py runserver"
