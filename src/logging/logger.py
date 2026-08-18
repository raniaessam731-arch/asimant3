import logging
import sys
from pathlib import Path

# إنشاء مجلد الـ logs تلقائياً لو مش موجود
LOG_DIR = Path("logs")
LOG_DIR.mkdir(exist_ok=True)
LOG_FILE = LOG_DIR / "app.log"

def setup_logger(name: str = "telecom_rag") -> logging.Logger:
    logger = logging.getLogger(name)
    logger.setLevel(logging.INFO)

    # منع تكرار الـ Handlers لو تم استدعاء الدالة أكثر من مرة
    if logger.hasHandlers():
        return logger

    # Formatting للـ Logs
    formatter = logging.Formatter(
        "[%(asctime)s] [%(levelname)s] [%(name)s]: %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S"
    )

    # Console Handler (عرض الـ Logs في الـ Terminal)
    console_handler = logging.StreamHandler(sys.stdout)
    console_handler.setFormatter(formatter)
    logger.addHandler(console_handler)

    # File Handler (حفظ الـ Logs في ملف logs/app.log)
    file_handler = logging.FileHandler(LOG_FILE, encoding="utf-8")
    file_handler.setFormatter(formatter)
    logger.addHandler(file_handler)

    return logger

# إنشاء Instance جاهز للاستخدام مباشرة في باقي المشروع
logger = setup_logger()