import requests, threading
from pathlib import Path
from urllib.parse import parse_qs
from http.server import HTTPServer, BaseHTTPRequestHandler


PAGE_HTML = """
<!DOCTYPE html>
<html>
    <script> 
    const fragments = window.location.hash;
    const response = fetch("http://localhost:3000/token", {
    method: "POST",
    headers: { "Content-Type": "text/plain" },
    body: fragments
    });
    console.log("complete?");
    </script>
    <body>validation complete you may return to your terminal.</body>
</html>
"""

class Serv(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path.startswith("/catch"):
            self.send_response(200)
            self.send_header("Content-type", "text/html")
            self.end_headers()

            self.wfile.write(PAGE_HTML.encode("utf-8"))
            return

    def do_POST(self):
        if self.path.startswith("/token"):
            content_length = int(self.headers.get('Content-Length', 0))
            post_body = self.rfile.read(content_length).decode('utf-8')
            print(f"Payload: {post_body}")

            self.server.recieved_data = post_body

            self.send_response(200)

            threading.Thread(target=self.server.shutdown, daemon=True).start()

 
class Lurker:
    FIELDS = [("user_name", "STREAMER"), ("game_name", "GAME"),
          ("viewer_count", "VIEWERS"), ("language", "LANG"), ("title", "TITLE")]
    MAX_TITLE = 50
    CLIENT_ID = "mhvo79lk8hqzyb3h8o09q9xu9vb5xi"

    def __init__(self):
        with open("token.txt", "r") as file:
            self.access_token = file.read()

    
    def __imp_grant(self):
        client_id = "mhvo79lk8hqzyb3h8o09q9xu9vb5xi"
        redirect_uri = "http://localhost:3000/catch"
        scope = "user:read:follows"
        params = f"response_type=token&client_id={client_id}&redirect_uri={redirect_uri}&scope={scope}"
        link = f"https://id.twitch.tv/oauth2/authorize?{params}"
        
        print(f"visit this link to login:\n\n{link}")

    def __get_token(self):
        serv = HTTPServer(("localhost", 3000), Serv)
        
        try:
            serv.serve_forever()
        finally:
            serv.server_close()
        
        fragments = parse_qs(serv.recieved_data[1:])
        return fragments.get("access_token")[0] 

    def implicit_grant_flow(self):
        self.__imp_grant()
        token = self.__get_token()

        if token:
            self.access_token = token
            with open("token.txt", "w") as file:
                file.write(token)

            return True

        else:
            return False


    def __validate(self):
        token = ""
        with open("token.txt", "r") as file:
            token = file.read()

        if token == "":
            return False
        else:
            response = requests.get("https://id.twitch.tv/oauth2/validate",
                        headers={
                        "Authorization" : f"Bearer {token}"
                        }
                        )
            return response.json()


    def __get_status(self, data):
        return data.get("status")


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
                                    "authorization" : f"Bearer {self.access_token}",
                                    "client-id" : Lurker.CLIENT_ID,
                                },
                                params={
                                    "user_id" : "263667712"
                                },
                                )
        if self.__get_status(response.json()) == 401:
            self.implicit_grant_flow()
        return response.json()

    def get_user_from_login(self, login):
        response = requests.get("https://api.twitch.tv/helix/users",
                                headers={
                                    "authorization" : f"Bearer {self.access_token}",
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
                                    "authorization" : f"Bearer {self.access_token}",
                                    "client-id" : Lurker.CLIENT_ID,
                                },
                                params={
                                    "user_login" : ids
                                },
                                )
        if self.__get_status(response.json()) == 401:
            self.implicit_grant_flow()
        return response.json()





