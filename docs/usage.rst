Usage
=====

creds works in three steps: **discover** the current accounts, **load** a
desired state, then **plan** and **execute** the transition.

Discover existing users
-----------------------

::

    from creds.users import Users

    existing = Users.from_passwd()

By default, only accounts between ``UID_MIN`` and ``UID_MAX`` from
``/etc/login.defs`` are included (falling back to ``1000``–``60000``).

Load a desired state
--------------------

From YAML::

    proposed = Users.from_yaml('users.yml')

From JSON::

    proposed = Users.from_json('users.json')

From a Python dict::

    proposed = Users.from_dict({
        'users': [
            {
                'name': 'alice',
                'uid': 2001,
                'shell': '/bin/bash',
                'public_keys': [
                    'c3NoLXJzYSBBQUFBQjNOemFDMXljMkVB...',
                ],
            },
        ],
    })

Example YAML
~~~~~~~~~~~~

.. code-block:: yaml

   users:
     - name: alice
       uid: 2001
       gid: 2001
       shell: /bin/bash
       home_dir: /home/alice
       gecos: Alice Example
       sudoers_entry: ALL=(ALL) NOPASSWD:ALL
       public_keys:
         - c3NoLXJzYSBBQUFBQjNOemFDMXljMkVB...

Plan and execute
----------------

::

    from creds.plan import create_plan, execute_plan

    plan = create_plan(existing_users=existing, proposed_users=proposed)
    execute_plan(plan=plan)

Purge undefined users
---------------------

If the input defines the full set of accounts that should exist, purge any
others in scope::

    plan = create_plan(
        existing_users=existing,
        proposed_users=proposed,
        purge_undefined=True,
        protected_users=['ubuntu', 'admin'],
    )

``protected_users`` are never deleted or updated by the plan.

Home directories and keys
-------------------------

``create_plan`` accepts:

* ``manage_home`` (default ``True``) — create/remove home directories as needed
* ``manage_keys`` (default ``True``) — sync ``authorized_keys``
  (requires ``manage_home=True``)

::

    plan = create_plan(
        existing_users=existing,
        proposed_users=proposed,
        manage_home=True,
        manage_keys=True,
    )
