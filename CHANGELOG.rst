==========
Change Log
==========

This lists the changes made with each release.


`1.0.18`_ (2026-12-18)
----------------------

* Drop Python 2.7 support; require Python 3.10+.
* Remove vendored ``six`` and related compatibility shims.
* Remove ``ci/py27`` frozen pins and the Docker-based 2.7 CI job.
* Refresh README, packaging classifiers/keywords, and GitHub repository metadata.
* Modernize Read the Docs with the Furo theme, guides, and ``.readthedocs.yaml``.


`1.0.17`_ (2026-12-17)
----------------------

* Replace ``distutils.spawn`` with ``shutil.which`` (Python 2.7 fallback retained).
* Guard ``authorized_keys`` updates against concurrent modification since read.
* Raise exceptions instead of calling ``sys.exit`` for unsupported platforms, missing commands, and missing PyYAML.
* Move CI to GitHub Actions; remove Travis, CircleCI, and Shippable.
* Add Python 2.7 CI via Docker with frozen pins under ``ci/py27/``.
* Refresh packaging classifiers, include ``LICENSE`` in sdists, publish via twine.
* Document FreeBSD/OpenBSD support in Sphinx intro.


`1.0.16`_ (2024-03-20)
----------------------

* Fix ``MutableSequence`` import compatibility across Python versions.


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
