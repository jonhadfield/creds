# -*- coding: utf-8 -*-

from __future__ import (absolute_import, unicode_literals)

import creds.constants as constants
import creds.plan
import creds.users
from external.six import string_types


def test_import_compat_modules():
    """Smoke import of modules that previously pulled in distutils."""
    assert creds.plan is not None
    assert creds.users is not None
    assert constants is not None


def test_which_shim_resolves_known_commands():
    """Executable lookup should return a path or None, never raise ImportError."""
    for value in (
        constants.CMD_SUDO,
        constants.LINUX_CMD_USERADD,
        constants.LINUX_CMD_USERMOD,
        constants.LINUX_CMD_USERDEL,
        constants.LINUX_CMD_GROUP_ADD,
        constants.LINUX_CMD_GROUP_DEL,
        constants.LINUX_CMD_VISUDO,
        constants.FREEBSD_CMD_PW,
    ):
        assert value is None or isinstance(value, string_types)
