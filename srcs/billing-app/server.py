import os
import sys

from app import get_message_from_queue

if __name__ == "__main__":
    try:
        get_message_from_queue()
    except KeyboardInterrupt:
        print("billing api interrupted")
        try:
            sys.exit(0)
        except SystemExit:
            os._exit(0)
