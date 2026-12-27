"""
gease
~~~~~~~~~~~~~~~~~~~

Make github release at command line

:copyright: (c) 2017 by Onni Software Ltd.
:license: MIT License, see LICENSE for more details

"""

import getopt
import sys

import crayons

import gease.utils as utils
import gease.constants as constants
import gease.exceptions as exceptions
from gease.release import EndPoint
from gease._version import __version__, __description__

HELP = """%s. version %s

Usage: %s

where:

   --target selects the branch or commit SHA for a new tag. GitHub uses
   the default branch if omitted and leaves existing tags unchanged.
   The release message is optional and may contain spaces.

Examples:

   gease myrepo v0.0.1 first great release
   gease --target master myrepo v0.0.2 "second great release"
""" % (
    crayons.yellow("gease " + __description__),
    crayons.magenta(__version__, bold=True),
    crayons.yellow(
        "gease [--target REF] repo tag [release message]", bold=True
    ),
)


def main():
    try:
        options, args = getopt.getopt(sys.argv[1:], "", ["target="])
    except getopt.GetoptError as exc:
        fatal(str(exc))

    if len(args) < 2:
        if args or options:
            error(constants.NOT_ENOUGH_ARGS)
        print(HELP)
        sys.exit(-1)

    repo, tag = args[:2]
    msg = " ".join(args[2:]) or constants.DEFAULT_RELEASE_MESSAGE
    release_data = dict(tag_name=tag, name=tag, body=msg)
    for option, target in options:
        if option == "--target":
            if not target.strip():
                fatal("--target requires a branch or commit SHA")
            release_data["target_commitish"] = target
    try:
        user = get_default_user()
        release = EndPoint(user, repo)
        url = release.publish(**release_data)
        print(constants.MESSAGE_FMT_RELEASED % crayons.green(url))
    except exceptions.RepoNotFoundError:
        fatal("%s does not exist!" % repo)
    except exceptions.AbnormalGithubResponse as e:
        fatal(str(e))
    except exceptions.NoGeaseConfigFound as e:
        fatal(str(e))
    except exceptions.ReleaseExistException:
        fatal("Release %s exists" % tag)
    except KeyError as e:
        fatal("Key %s is not found" % str(e))


def get_default_user():
    return utils.get_info(constants.KEY_GEASE_USER)


def error(message):
    print("Error: %s" % crayons.red(message))


def fatal(message):
    error(message)
    sys.exit(-1)


if __name__ == "__main__":
    main()
