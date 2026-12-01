import os 
import sys
import logging

logging_str = "[%(asctime)s: %(levelname)s: %(module)s: %(message)s]" # logging message
log_dir = "logs"
log_filepath = os.path.join(log_dir, "running_logs.log") # create a log file
os.makedirs(log_dir, exist_ok=True)


logging.basicConfig(
    level= logging.INFO,
    format= logging_str,

    handlers=[
        logging.FileHandler(log_filepath),  # file logging record
        logging.StreamHandler(sys.stdout)   # terminal logging record
    ]
)

logger = logging.getLogger("textSummarizerLogger")

