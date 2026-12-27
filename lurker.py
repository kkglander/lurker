import requests

class Lurker:
    FIELDS = [("user_name", "STREAMER"), ("game_name", "GAME"),
          ("viewer_count", "VIEWERS"), ("language", "LANG"), ("title", "TITLE")]
    MAX_TITLE = 50
    CLIENT_ID = "mhvo79lk8hqzyb3h8o09q9xu9vb5xi"
    ACCESS_TOKEN = "k79ezumg8etklgxu921ucbmnvh8sky"

    
    def imp_grant():
        client_id = "mhvo79lk8hqzyb3h8o09q9xu9vb5xi"
        redirect_uri = "http://localhost:3000/catch"
        scope = "user:read:follows"
        params = f"response_type=token&client_id={client_id}&redirect_uri={redirect_uri}&scope={scope}"
        link = f"https://id.twitch.tv/oauth2/authorize?{params}"
        
        print(f"visit this link to login:\n\n{link}")

    def print_streams(self, data):
        streams = data.get("data", [])
        
        rows = []
        for s in streams:
            row = [str(s.get(key, "")) for key, _ in Lurker.FIELDS]
            if len(row[-1]) > Lurker.MAX_TITLE:  # truncate long titles
                row[-1] = row[-1][:Lurker.MAX_TITLE - 1] + "…"
            rows.append(row)
    
        headers = [h for _, h in Lurker.FIELDS]
        widths = [max(len(r[i]) for r in [headers] + rows) for i in range(len(Lurker.FIELDS))]
    
        def fmt(r):
            # right-align the numeric viewers column, left-align the rest
            return "  ".join(c.rjust(w) if i == 2 else c.ljust(w)
                            for i, (c, w) in enumerate(zip(r, widths))).rstrip()
    
        print(fmt(headers))
        print("  ".join("-" * w for w in widths))
        for r in rows:
            print(fmt(r))

    def get_followed_streams(self):
        
        response = requests.get("https://api.twitch.tv/helix/streams/followed",
                                headers={
                                    "authorization" : f"Bearer {Lurker.ACCESS_TOKEN}",
                                    "client-id" : Lurker.CLIENT_ID,
                                },
                                params={
                                    "user_id" : "263667712"
                                },
                                )
        return response.json()

    def get_user_from_login(self, login):
        response = requests.get("https://api.twitch.tv/helix/users",
                                headers={
                                    "authorization" : f"Bearer {Lurker.ACCESS_TOKEN}",
                                    "client-id" : Lurker.CLIENT_ID,
                                },
                                params={
                                    "login" : f"{login}"
                                },
                                )
        #print(response.json().get("data")[0].get("id"))
        return response.json().get("data")[0].get("id")
    
    
    def get_streams(self, ids):
        response = requests.get("https://api.twitch.tv/helix/streams",
                                headers={
                                    "authorization" : f"Bearer {Lurker.ACCESS_TOKEN}",
                                    "client-id" : Lurker.CLIENT_ID,
                                },
                                params={
                                    "user_login" : ids
                                },
                                )
        return response.json()





