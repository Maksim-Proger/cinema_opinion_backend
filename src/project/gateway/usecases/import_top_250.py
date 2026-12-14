import logging


from project.utils.models import MovieItem

logger = logging.getLogger(__name__)

class Top250Source:
    def fetch_top_250(self, page: int) -> list[MovieItem] | None: ...

class ImportTop250:
    def __init__(self, source: Top250Source):
        self._source = source

    def execute(self) -> dict:
