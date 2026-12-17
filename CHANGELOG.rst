==========
Change Log
==========

This lists the changes made with each release.


`1.0.16`_ (2026-12-17)
----------------------

* Replace ``distutils.spawn`` with ``shutil.which`` (Python 2.7 fallback retained).
* Move CI to GitHub Actions; remove Travis, CircleCI, and Shippable.
* Add Python 2.7 CI via Docker with pinned test dependencies.
* Guard ``authorized_keys`` updates against concurrent modification since read.
* Raise exceptions instead of calling ``sys.exit`` for unsupported platforms, missing commands, and missing PyYAML.
* Fix plan tests for modern moto and PyYAML APIs.
* Fix ``MutableSequence`` import compatibility across Python versions.
* Include ``LICENSE`` in sdists; publish via twine instead of setuptools upload.
* Document FreeBSD/OpenBSD support in Sphinx intro.
* Pin newest Python 2.7-compatible ``rsa`` for CI test deps.
* Move Python 2.7 CI pins to ``ci/py27/`` (out of Dependabot root scan).
* Raise Python 3 test floors for ``boto3``/``botocore``, ``pytest``, and ``moto``; drop unused ``mock`` pin.


`1.0.15`_ (2017-05-15)
----------------------

* Fix potential race condition.


`1.0.14`_ (2017-01-27)
----------------------

* Validate sudoers update using visudo to prevent corruption.


`1.0.13`_ (2017-01-13)
----------------------

* Add 'manage_home' parameter to plan. Setting it to True (default), means necessary changes to the home directory are applied. Note: If set to False, keys will not be managed.
* Add 'manage_keys' parameter to plan. Setting it to True (default), means necessary changes to a user's keys are applied.
