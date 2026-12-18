Installation
============

Requirements
------------

* Python **3.10** or newer
* A supported OS: **Linux**, **FreeBSD**, or **OpenBSD**
* Standard account tools on ``PATH`` (``useradd`` / ``usermod`` / ``userdel``,
  or FreeBSD ``pw``)
* Optional: `PyYAML <https://pyyaml.org/>`_ for YAML input

From PyPI
---------

::

    $ pip install creds

From source
-----------

::

    $ git clone https://github.com/jonhadfield/creds
    $ cd creds
    $ pip install .

Verify
------

::

    $ python -c "import creds; print(creds.__version__)"
