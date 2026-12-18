import creds.constants as constants
import creds.plan
import creds.users


def test_import_modules():
    """Smoke import of core modules."""
    assert creds.plan is not None
    assert creds.users is not None
    assert constants is not None


def test_which_resolves_known_commands():
    """Executable lookup should return a path or None."""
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
        assert value is None or isinstance(value, str)
