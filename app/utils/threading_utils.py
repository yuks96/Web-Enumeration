"""Thread-safe utilities for GUI interaction."""

import queue
import threading
from typing import Any, Optional


class ThreadSafeQueue:
    """Thread-safe queue for passing data from worker threads to GUI."""

    def __init__(self, maxsize: int = 0):
        """Initialize queue.
        
        Args:
            maxsize: Maximum queue size
        """
        self.queue: queue.Queue = queue.Queue(maxsize=maxsize)

    def put(self, item: Any, block: bool = True, timeout: Optional[float] = None):
        """Put item in queue.
        
        Args:
            item: Item to queue
            block: Whether to block if full
            timeout: Timeout in seconds
        """
        self.queue.put(item, block=block, timeout=timeout)

    def get(self, block: bool = True, timeout: Optional[float] = None) -> Any:
        """Get item from queue.
        
        Args:
            block: Whether to block if empty
            timeout: Timeout in seconds
            
        Returns:
            Item from queue
        """
        return self.queue.get(block=block, timeout=timeout)

    def empty(self) -> bool:
        """Check if queue is empty."""
        return self.queue.empty()

    def qsize(self) -> int:
        """Get queue size."""
        return self.queue.qsize()


class SafeThread(threading.Thread):
    """Thread that can safely communicate with GUI via queue."""

    def __init__(self, queue: ThreadSafeQueue, *args, **kwargs):
        """Initialize thread.
        
        Args:
            queue: Queue for communication
        """
        super().__init__(*args, **kwargs)
        self.queue = queue
        self.daemon = True

    def send_message(self, message_type: str, data: Any = None):
        """Send message through queue.
        
        Args:
            message_type: Type of message
            data: Message data
        """
        self.queue.put({
            'type': message_type,
            'data': data,
        })
