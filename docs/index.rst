.. raw:: html

   <div class="hero">
     <h1>creds</h1>
     <p class="tagline">
       Declarative user account and SSH key management for Linux, FreeBSD, and OpenBSD.
     </p>
     <ul class="meta">
       <li>Python 3.10+</li>
       <li>YAML · JSON · dicts</li>
       <li>authorized_keys</li>
       <li>sudoers</li>
     </ul>
   </div>

Describe the users you want—including UIDs, shells, home directories, sudoers
entries, and ``authorized_keys``—and **creds** computes and applies the diff
against the live system.

.. raw:: html

   <div class="feature-grid">
     <div class="feature">
       <strong>Discover</strong>
       <p>Read existing accounts from <code>/etc/passwd</code> within the safe UID range.</p>
     </div>
     <div class="feature">
       <strong>Declare</strong>
       <p>Load desired state from YAML, JSON, or Python dictionaries.</p>
     </div>
     <div class="feature">
       <strong>Plan</strong>
       <p>Build add / update / delete operations, with optional purge and protected users.</p>
     </div>
     <div class="feature">
       <strong>Apply</strong>
       <p>Manage accounts, SSH public keys, and sudoers entries together.</p>
     </div>
   </div>

.. toctree::
   :maxdepth: 2
   :caption: Guides
   :hidden:

   install
   usage

.. toctree::
   :maxdepth: 2
   :caption: API reference
   :hidden:

   api/users
   api/plan
   api/ssh
   api/utils

Quick start
-----------

Install from PyPI::

    $ pip install creds

Apply a desired user list from YAML::

    from creds.users import Users
    from creds.plan import create_plan, execute_plan

    existing = Users.from_passwd()
    proposed = Users.from_yaml('users.yml')

    plan = create_plan(existing_users=existing, proposed_users=proposed)
    execute_plan(plan=plan)

See :doc:`usage` for purge, protected users, and more.
