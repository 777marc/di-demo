from typing import List


class DataService:
    """A simple data service. In real apps this would be a repository or client.

    The service accepts a logger instance so it can log operations.
    """
    def __init__(self, logger):
        self._logger = logger

    def get_items(self) -> List[str]:
        self._logger.debug('DataService.get_items called')
        # pretend to fetch from DB or external API
        items = ['apple', 'banana', 'cherry']
        self._logger.debug('DataService returning %d items', len(items))
        return items
