import requests, argparse
from pathlib import Path
#[TODO] config file w/ channels that you can change (w/ commands)
#[TODO] user login to update channels

"""
i check for a config file at the location, 
and if an add command is written it creates one for you
"""


if Path("~/.config/lurker/config.txt").is_file():
    confile = True;



parser = argparse.ArgumentParser(description="fetch twitch live status")

parser.add_argument("channelname", help="twitch channel name", nargs='*')
parser.add_argument("--file", help="reads twitch names from file")
#add config editors


args = parser.parse_args()
channels = []


if args.file:
    with open(f"{args.file}", "r") as file:
        for line in file:
            channels.append(line)

for arg in args.channelname:
    if len(args.channelname) == 0 and confile:
        with open("~/.config/lurker/config.txt", "r") as file:
            for line in file:
                channels.append(line)
    channels.append(arg)


session = requests.Session()

def get(path):
    return session.get(f"https://decapi.me/twitch/{path}").text

def fetch(ch):
    uptime = get(f"uptime/{ch}?offline_msg=0")
    if uptime == "0":
        return (ch, "OFFLINE", "", "", "")
    return (ch, "LIVE", get(f"game/{ch}"), uptime)

print(f"channel\tstatus\tgame\tuptime")
for channel in channels:
    status = ""
    uptime = ""
    game = ""

    payload = fetch(channel.strip())
    print(f"{payload[0]}\t{payload[1]}\t{payload[2]}\t{payload[3]}")
    
