from __future__ import annotations

import pytest
from daft.io import IOConfig, OSSConfig, S3Config


def test_oss_config_defaults():
    config = OSSConfig()
    assert config.region is None
    assert config.endpoint_url is None
    assert config.key_id is None
    assert config.session_token is None
    assert config.access_key is None
    assert config.retry_initial_backoff_ms == 1000
    assert config.connect_timeout_ms == 30_000
    assert config.read_timeout_ms == 30_000
    assert config.num_tries == 25
    assert config.retry_mode == "adaptive"
    assert config.anonymous is False
    assert config.use_ssl is True
    assert config.verify_ssl is True
    assert config.check_hostname_ssl is True
    assert config.requester_pays is False
    assert config.force_virtual_addressing is True
    assert config.profile_name is None


def test_oss_config_overrides():
    config = OSSConfig(
        region="us-west-1",
        endpoint_url="http://localhost:9000",
        key_id="key",
        session_token="token",
        access_key="secret",
        retry_initial_backoff_ms=2000,
        connect_timeout_ms=10000,
        read_timeout_ms=10000,
        num_tries=5,
        retry_mode="standard",
        anonymous=True,
        use_ssl=False,
        verify_ssl=False,
        check_hostname_ssl=False,
        requester_pays=True,
        force_virtual_addressing=False,
        profile_name="default",
    )
    assert config.region == "us-west-1"
    assert config.endpoint_url == "http://localhost:9000"
    assert config.key_id == "key"
    assert config.session_token == "token"
    assert config.access_key == "secret"
    assert config.retry_initial_backoff_ms == 2000
    assert config.connect_timeout_ms == 10000
    assert config.read_timeout_ms == 10000
    assert config.num_tries == 5
    assert config.retry_mode == "standard"
    assert config.anonymous is True
    assert config.use_ssl is False
    assert config.verify_ssl is False
    assert config.check_hostname_ssl is False
    assert config.requester_pays is True
    assert config.force_virtual_addressing is False
    assert config.profile_name == "default"


def test_io_config_with_oss():
    oss_config = OSSConfig(region="oss-us-west-1")
    io_config = IOConfig(oss=oss_config)
    assert io_config.oss.region == "oss-us-west-1"


def test_infer_filesystem_oss_scheme():
    from daft.filesystem import _resolve_paths_and_filesystem
    from pyarrow.fs import S3FileSystem
    
    oss_config = OSSConfig(endpoint_url="http://example.com", key_id="foo", access_key="bar")
    io_config = IOConfig(oss=oss_config)
    
    path = "oss://bucket/path/to/file.parquet"
    paths, fs = _resolve_paths_and_filesystem([path], io_config)
    
    assert paths[0] == "bucket/path/to/file.parquet"
    assert isinstance(fs, S3FileSystem)
