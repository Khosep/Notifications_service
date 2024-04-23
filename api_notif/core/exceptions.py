class QueueNotFound(Exception):
    def __init__(self, queue_name):
        self.queue_name = queue_name
        super().__init__(f'Queue "{self.queue_name}" not found')
