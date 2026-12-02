"""
ClickHouse connection helper shared by pipeline and correlation stages.
"""

from __future__ import annotations

import os

import clickhouse_connect
from data_pipeline.paths import ENV_PATH
from dotenv import load_dotenv

LOOPBACK_HOSTS = ("127.0.0.1", "localhost", "::1")
LOCAL_PORT = 50050  # HTTP port the ClickHouse server publishes on its own machine.
DOCKER_PORT = 8123  # HTTP port inside a Docker network.
REMOTE_PORT = 443  # HTTPS port of a remote server.


def port_and_secure(host: str) -> tuple[int, bool]:
    """Return the HTTP port, and whether to use HTTPS, for one server host.

    A loopback host and a Docker service (a name without a dot) use plain HTTP.
    Any other host uses HTTPS with its certificate checked.
    """
    if host in LOOPBACK_HOSTS:
        return LOCAL_PORT, False
    if "." not in host and ":" not in host:
        return DOCKER_PORT, False
    return REMOTE_PORT, True


def build_client() -> clickhouse_connect.driver.Client:
    """
    Build a ClickHouse HTTP client from ``.env`` credentials.

    Returns
    -------
    clickhouse_connect.driver.Client
        Connected client using CLICKHOUSE_* environment variables.
    """
    # Load credentials once per call so scripts and notebooks behave the same
    # whether or not the caller already imported another pipeline module.
    load_dotenv(ENV_PATH)

    host = os.environ["CLICKHOUSE_HOST"]
    port, secure = port_and_secure(host)
    user = os.environ["CLICKHOUSE_USER"]
    password = os.environ["CLICKHOUSE_PASSWORD"]

    return clickhouse_connect.get_client(
        host=host,
        port=port,
        username=user,
        password=password,
        secure=secure,
        verify=True,
    )
