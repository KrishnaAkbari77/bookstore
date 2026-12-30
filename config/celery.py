import os
from celery import Celery

# 1. Point to your Django settings
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings")
# 2. Use Redis database 0 as the queue
app = Celery("config", broker="redis://127.0.0.1:6379/0")
# 3. Find tasks.py in your apps
app.autodiscover_tasks()