# Настройки для Notification Service (Логи)
LOG_FILE = "notifications.log"
LOG_MAX_BYTES = 1_000_000
LOG_BACKUP_COUNT = 3

# Настройки для Task Service (Отзывы и Вебхуки)
NOTIFICATION_URL = "http://localhost:8001/api/webhooks/review_created"
MAX_RETRIES = 3
RETRY_BASE_DELAY = 0.5
REQUEST_TIMEOUT = 5.0
FAILED_WEBHOOKS_LOG = "review_service_failed_webhooks.log"