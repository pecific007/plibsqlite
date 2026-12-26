import sqlite3
import logging
from typing import Self, Any

# ------------------------------------------------------------------#
#  88""Yb 88     88 88""Yb .dP"Y8  dP"Yb  88     88 888888 888888   #
#  88__dP 88     88 88__dP `Ybo." dP   Yb 88     88   88   88__     #
#  88"""  88  .o 88 88""Yb o.`Y8b Yb b dP 88  .o 88   88   88""     #
#  88     88ood8 88 88oodP 8bodP'  `"YoYo 88ood8 88   88   888888   #
# ------------------------------------------------------------------#


logger = logging.getLogger(__name__)


class Database:
    _con: sqlite3.Connection

    def __init__(self, path: str, **kwargs) -> None:
        self._con = sqlite3.connect(path, **kwargs)
        logger.info("Connected to db: %s", path)
        self._con.execute("PRAGMA foreign_keys = ON")
        logger.info("Turned on Foreign keys")

    def close(self) -> None:
        self._con.close()

    def __enter__(self) -> Self:
        return self

    def __exit__(self) -> None:
        self.close()
        return
