# RPI Backend

Django backend project for RPI.

## Setup

1. **Install python3-venv** (if not already installed):
   ```bash
   sudo apt install python3-venv
   ```

2. **Run the setup script**:
   ```bash
   ./setup.sh
   ```

   Or manually:
   ```bash
   # Create virtual environment
   python3 -m venv venv
   
   # Activate virtual environment
   source venv/bin/activate
   
   # Install dependencies
   pip install -r requirements.txt
   
   # Create Django project (if not already created)
   django-admin startproject backend .
   ```

3. **Run migrations**:
   ```bash
   python manage.py migrate
   ```

4. **Create superuser** (optional):
   ```bash
   python manage.py createsuperuser
   ```

5. **Start development server**:
   ```bash
   python manage.py runserver
   ```

## Docker Setup

1. **Create `.env`** (copy from `.env.example` if needed):
   ```bash
   cp .env.example .env
   ```

2. **Build and start**:
   ```bash
   docker compose up -d --build
   ```
   This runs Gunicorn in the container.

3. **Run migrations**:
   ```bash
   docker compose exec backend python manage.py migrate
   ```

4. **Start the MQTT listener** (optional):
   ```bash
   docker compose exec backend python manage.py mqtt_listener
   ```


## MQTT

Configure MQTT via environment variables (for example in a `.env` file):

```bash
MQTT_BROKER_HOST=localhost
MQTT_BROKER_PORT=1883
MQTT_USERNAME=
MQTT_PASSWORD=
MQTT_CLIENT_ID=rpi-backend
MQTT_TOPICS=rpi/#
```

Start the listener:

```bash
python manage.py mqtt_listener
```

Or subscribe to specific topics:

```bash
python manage.py mqtt_listener --topic rpi/temperature --topic rpi/humidity
```

## Project Structure

- `backend/` - Main Django project directory
- `venv/` - Virtual environment (created after setup)
- `requirements.txt` - Python dependencies
- `manage.py` - Django management script
