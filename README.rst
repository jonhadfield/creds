.. image:: https://readthedocs.org/projects/creds/badge/?version=master
     :target: https://creds.readthedocs.io/en/master/?badge=master
     :alt: Documentation Status
.. image:: https://github.com/jonhadfield/creds/actions/workflows/ci.yml/badge.svg
     :target: https://github.com/jonhadfield/creds/actions/workflows/ci.yml
     :alt: CI
.. image:: https://img.shields.io/pypi/v/creds.svg
     :target: https://pypi.org/project/creds/
     :alt: PyPI
.. image:: https://img.shields.io/pypi/pyversions/creds.svg
     :target: https://pypi.org/project/creds/
     :alt: Python versions


creds
=====

**Declarative user account and SSH key management for Linux, FreeBSD, and OpenBSD.**

Describe the users you want (YAML, JSON, or Python dicts)—including UIDs, shells,
home directories, sudoers entries, and ``authorized_keys``—and creds computes and
applies the diff against the live system.

Requires **Python 3.10+**.

What it does
------------

* Read existing users from ``/etc/passwd`` (within the safe UID range)
* Load a desired state from YAML/JSON/dicts
* Build a plan of add / update / delete operations
* Optionally purge accounts that are not defined
* Protect named accounts from change
* Manage SSH public keys and sudoers entries alongside the account

Install
-------

::

    pip install creds

Quick start
-----------

::

    from creds.users import Users
    from creds.plan import create_plan, execute_plan

    existing = Users.from_passwd()
    proposed = Users.from_yaml('users.yml')

    plan = create_plan(existing_users=existing, proposed_users=proposed)
    execute_plan(plan=plan)

Purge undefined users (except protected ones)::

    plan = create_plan(
        existing_users=existing,
        proposed_users=proposed,
        purge_undefined=True,
        protected_users=['ubuntu', 'admin'],
    )

User vs system accounts
-----------------------

On Linux, creds reads ``UID_MIN`` / ``UID_MAX`` from ``/etc/login.defs``.
If that file is missing, it defaults to ``1000``–``60000`` so system accounts
stay out of scope.

Documentation
-------------

* API docs: https://creds.readthedocs.io/
* Source: https://github.com/jonhadfield/creds
