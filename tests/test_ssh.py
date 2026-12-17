# -*- coding: utf-8 -*-

from __future__ import (absolute_import, unicode_literals, print_function)

import pytest
from creds.ssh import PublicKey, write_authorized_keys
from creds.users import User

from .sample_data import PUBLIC_KEYS


def test_invalid_public_key_setup():
    with pytest.raises(AttributeError):
        assert PublicKey()


def test_create_public_key_from_encoded():
    for key in PUBLIC_KEYS:
        public_key = PublicKey(
            b64encoded=key['encoded'])
        assert public_key.raw == key['raw']
        assert public_key.b64encoded == key['encoded']


def test_create_public_key_from_raw():
    for key in PUBLIC_KEYS:
        public_key = PublicKey(raw=key['raw'])
        assert public_key.b64encoded == key['encoded']
        assert public_key.raw == key['raw']


def test_public_key_repr_and_str():
    public_key = PublicKey(raw=PUBLIC_KEYS[0]['raw'])
    assert str(public_key) == public_key.__repr__()


def test_write_authorized_keys_refuses_stale_expected_keys(monkeypatch):
    """Refuse overwrite when on-disk keys no longer match the expected snapshot."""
    on_disk = [PublicKey(raw=PUBLIC_KEYS[0]['raw'])]
    stale_expected = [PublicKey(raw=PUBLIC_KEYS[1]['raw'])]
    proposed = [PublicKey(raw=PUBLIC_KEYS[2]['raw'])]

    monkeypatch.setattr('creds.ssh._copy_authorized_keys', lambda username: ('/tmp/fake_keys', ''))
    monkeypatch.setattr('creds.ssh._parse_authorized_keys_file', lambda path: on_disk)
    monkeypatch.setattr('creds.ssh.execute_command', lambda cmd: ((b'', b''), 0))

    user = User(name='testuserx1234', public_keys=proposed)
    with pytest.raises(OSError) as raised:
        write_authorized_keys(user, expected_keys=stale_expected)
    assert 'changed since it was read' in str(raised.value)
