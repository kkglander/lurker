import argparse
from lurker import Lurker

"""
the plan:
i need to integrate all this shit together into one useful cli
i'm gonna start with the arguments part then build the class around it

features to-be-implemented:
    config support
    cache
        -id's of usernames
        -time of token acquiry
    files as 'groups'?
        -like saved groups that it'll poll
        -proly replace file functionality with this as a 
    output editing
    search game or category

arguments:
    --followed
    --list/file [file]
    [username/id's]
    --set-file-default [file]
    --set-followed-default
"""
lurker = Lurker()


parser = argparse.ArgumentParser(prog="Lurker", description="checks stream status for followed or picked streamers on twitch")

parser.add_argument("streamers", nargs='*', help="Optional: streamers who's status will be fetched")
parser.add_argument("--followed", action='store_true')
#parser.add_argument("--file", action:

args = parser.parse_args()

if not args.streamers and not args.followed:
    print("arguments or flags required")

if args.streamers:
    #for streamer in args.streamers:
    #    lurker.get_user_from_login(streamer)
    response = lurker.get_streams(args.streamers)
    lurker.print_streams(response)

if args.followed:
    response = lurker.get_followed_streams()
    lurker.print_streams(response)

