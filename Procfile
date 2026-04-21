web: gunicorn --workers 1 --worker-class sync --bind 0.0.0.0:$PORT --timeout 60 --access-logfile - --error-logfile - app:app
