================================================================================
gease - gITHUB RELease
================================================================================


.. image:: https://codecov.io/github/moremoban/gease/coverage.png
   :target: https://codecov.io/github/moremoban/gease
.. image:: https://badge.fury.io/py/gease.svg
   :target: https://pypi.org/project/gease

.. image:: https://pepy.tech/badge/gease/month
   :target: https://pepy.tech/project/gease

.. image:: https://img.shields.io/github/stars/moremoban/gease.svg?style=social&maxAge=3600&label=Star
    :target: https://github.com/moremoban/gease/stargazers

.. image:: https://img.shields.io/static/v1?label=continuous%20templating&message=%E6%A8%A1%E7%89%88%E6%9B%B4%E6%96%B0&color=blue&style=flat-square
    :target: https://moban.readthedocs.io/en/latest/#at-scale-continous-templating-for-open-source-projects

.. image:: https://img.shields.io/static/v1?label=coding%20style&message=black&color=black&style=flat-square
    :target: https://github.com/psf/black



It's understood that you may use github cli, however **gease** simply makes a git release using github api v3.

.. image:: https://github.com/moremoban/gease/raw/master/images/cli.png
   :width: 600px


Installation
================================================================================


You can install gease via pip:

.. code-block:: bash

    $ pip install gease


or clone it and install it:

.. code-block:: bash

    $ git clone https://github.com/moremoban/gease.git
    $ cd gease
    $ python setup.py install

Setup and Configuration
================================================================================

First, please create `personal access token` for yourself
`on github <https://help.github.com/articles/creating-a-personal-access-token-for-the-command-line/>`_.

.. image:: https://github.com/moremoban/gease/raw/master/images/generate_token.png

Next, please create a gease file(`.gease`) in your home directory and place the
token inside it. Gease file is a simple json file. Here is an example::

   {"user":"chfw","personal_access_token":"AAFDAFASDFADFADFADFADFADF"}

Organisation
----------------

In order to make a release for your organisation, "read:org" right is required:

.. image:: https://user-images.githubusercontent.com/4280312/33229231-0220f60e-d1c3-11e7-8c95-3e1207415929.png

Command Line
================================================================================

::

   Usage: gease [--target REF] repo tag [release message]

   --target selects the branch or commit SHA for a new tag. GitHub uses
   the default branch if omitted and leaves existing tags unchanged.
   The release message is optional and may contain spaces.

   Examples:

      gease myrepo v0.0.1 first great release
      gease --target master myrepo v0.0.2 "second great release"



::
contributors list the contributors of a repo. version 0.0.4

Usage: contributors user/org repo

Where:
   user/org is the your github username or orgnisation name
   repo is the repository name

Examples:

    contributors pyexcel pyexcel-io


License
================================================================================

MIT
