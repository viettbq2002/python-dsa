import socket
import time
import logging
from datetime import datetime

# Configure logging
logging.basicConfig(
    filename="network_status.log",  # Log file name
    level=logging.INFO,
    format="%(asctime)s - %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S",
)


class NetworkConnection:
    @staticmethod
    def check_internet():
        try:
            socket.create_connection(("8.8.8.8", 53), timeout=3)
            return True
        except OSError:
            return False

    @staticmethod
    def check_interval(interval):
        last_status = None  # To avoid duplicate logs
        while True:
            is_connected = NetworkConnection.check_internet()
            status_message = (
                "Connected to the internet"
                if is_connected
                else "No internet connection"
            )

            # Log only if the status changes
            if is_connected != last_status:
                logging.info(status_message)
                last_status = is_connected  # Update last status

            time.sleep(interval)
