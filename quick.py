import json, requests, sys

def main(data):
    streams = data.get("data", [])
 
    rows = []
    for s in streams:
        row = [str(s.get(key, "")) for key, _ in FIELDS]
        if len(row[-1]) > MAX_TITLE:  # truncate long titles
            row[-1] = row[-1][:MAX_TITLE - 1] + "…"
        rows.append(row)
 
    headers = [h for _, h in FIELDS]
    widths = [max(len(r[i]) for r in [headers] + rows) for i in range(len(FIELDS))]
 
    def fmt(r):
        # right-align the numeric viewers column, left-align the rest
        return "  ".join(c.rjust(w) if i == 2 else c.ljust(w)
                         for i, (c, w) in enumerate(zip(r, widths))).rstrip()
 
    print(fmt(headers))
    print("  ".join("-" * w for w in widths))
    for r in rows:
        print(fmt(r))

client_id = "mhvo79lk8hqzyb3h8o09q9xu9vb5xi"
access_token = "k79ezumg8etklgxu921ucbmnvh8sky"

response = requests.get("https://api.twitch.tv/helix/streams/followed",
                        headers={
                            "Authorization" : f"Bearer {access_token}",
                            "Client-Id" : client_id,
                        },
                        params={
                            "user_id" : "263667712"
                        },
                        )

data = response.json()
print(type(data))

 
FIELDS = [("user_name", "STREAMER"), ("game_name", "GAME"),
          ("viewer_count", "VIEWERS"), ("language", "LANG"), ("title", "TITLE")]
MAX_TITLE = 50

main(data)
