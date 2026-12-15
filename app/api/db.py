import asyncio
import os
import ssl

import pymysql


def _fetch_all(query, parameters):
    tls = None
    if os.getenv("MARIADB_SSL_CA"):
        tls = ssl.create_default_context(cafile=os.environ["MARIADB_SSL_CA"])

    with pymysql.connect(
        host=os.getenv("MARIADB_HOST", "localhost"),
        port=int(os.getenv("MARIADB_PORT", "3306")),
        user=os.environ["MARIADB_USER"],
        password=os.environ["MARIADB_PASSWORD"],
        database=os.getenv("MARIADB_DATABASE", "elecomLRS"),
        charset="utf8mb4",
        autocommit=True,
        connect_timeout=5,
        read_timeout=15,
        write_timeout=15,
        init_command="SET time_zone = '+00:00'",
        ssl=tls,
    ) as connection:
        with connection.cursor() as cursor:
            cursor.execute(query, parameters)
            return cursor.fetchall()


async def fetch_all(query, parameters):
    return await asyncio.to_thread(_fetch_all, query, parameters)
