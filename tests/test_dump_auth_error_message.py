from pathlib import Path
from unittest.mock import patch

import pytest
from vk.exceptions import VkAPIError

from vkms import actions


def _auth_error():
    return VkAPIError({"error_code": 5, "error_msg": "User authorization failed"})


class BoomAPI:
    def __init__(self, *args, **kwargs):  # noqa: U100,U101
        self.users = self

    def get(self, *args, **kwargs):  # noqa: U100,U101
        raise _auth_error()

    def on_api_error_6(self, request):  # noqa: U100,U101
        return None

    def get_captcha_key(self, request):  # noqa: U100,U101
        return ""


def test_legacy_path_concat_raises_typeerror():
    out_dir = Path("/tmp/vkms-out")
    with pytest.raises(TypeError):
        _ = "See logs for details: " + out_dir / "logs.txt"


def test_dump_auth_failure_message_includes_log_path(tmp_path, capsys):
    out_dir = Path(tmp_path)

    with patch("vkms.actions.vk.API", BoomAPI):
        actions.dump(out_dir, set(), set(), "token", 1, None, False, False)

    captured = capsys.readouterr().out
    assert "Failed to load base information." in captured
    assert str(out_dir / "logs.txt") in captured
