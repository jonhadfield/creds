#!/usr/bin/env python

import os
import re
import sys

from setuptools import find_packages, setup


if sys.argv[-1] == 'publish':
    # Prefer twine; setuptools `upload` is deprecated/removed.
    os.system('{0} setup.py sdist'.format(sys.executable))
    os.system('twine upload dist/*')
    sys.exit()

requires = []

with open('lib/creds/__init__.py', 'r', encoding='utf-8') as fd:
    version = re.search(r'^__version__\s*=\s*[\'"]([^\'"]*)[\'"]',
                        fd.read(), re.MULTILINE).group(1)

if not version:
    raise RuntimeError('Cannot find version information')

with open('README.rst', encoding='utf-8') as readme_file:
    long_description = readme_file.read()

setup(
    name='creds',
    version=version,
    description=(
        'Declarative management of Unix user accounts and SSH authorized_keys '
        'on Linux, FreeBSD, and OpenBSD.'
    ),
    long_description=long_description,
    long_description_content_type='text/x-rst',
    author='Jon Hadfield',
    author_email='jon@lessknown.co.uk',
    url='https://github.com/jonhadfield/creds',
    packages=find_packages('lib'),
    package_dir={'': 'lib'},
    include_package_data=True,
    install_requires=requires,
    python_requires='>=3.10',
    license='MIT',
    zip_safe=False,
    classifiers=[
        'Development Status :: 5 - Production/Stable',
        'Intended Audience :: System Administrators',
        'Intended Audience :: Developers',
        'Natural Language :: English',
        'License :: OSI Approved :: MIT License',
        'Operating System :: POSIX :: Linux',
        'Operating System :: POSIX :: BSD :: FreeBSD',
        'Operating System :: POSIX :: BSD :: OpenBSD',
        'Programming Language :: Python',
        'Programming Language :: Python :: 3',
        'Programming Language :: Python :: 3 :: Only',
        'Programming Language :: Python :: 3.10',
        'Programming Language :: Python :: 3.11',
        'Programming Language :: Python :: 3.12',
        'Programming Language :: Python :: Implementation :: CPython',
        'Topic :: System :: Systems Administration',
        'Topic :: System :: Systems Administration :: Authentication/Directory',
        'Topic :: Security',
    ],
    keywords=[
        'linux',
        'freebsd',
        'openbsd',
        'ssh',
        'authorized_keys',
        'user-management',
        'system-administration',
    ],
)
