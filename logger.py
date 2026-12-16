import logging
from logging.handlers import QueueHandler, QueueListener
import queue


def setup_logger(log_file: str = "events.log") -> tuple[logging.Logger, QueueListener]:
    """Настраивает неблокирующий логгер на базе очереди и фонового потока QueueListener."""
    log_queue: queue.Queue = queue.Queue()

    file_handler = logging.FileHandler(log_file, encoding="utf-8")
    file_handler.setFormatter(logging.Formatter("%(asctime)s | %(levelname)s | %(message)s"))

    listener = QueueListener(log_queue, file_handler)
    listener.start()

    logger = logging.getLogger("smart_vision")
    logger.setLevel(logging.INFO)
    logger.handlers.clear()
    logger.addHandler(QueueHandler(log_queue))
    logger.propagate = False

    return logger, listener
