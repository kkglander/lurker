import threading
from urllib.parse import parse_qs
from http.server import HTTPServer, BaseHTTPRequestHandler

"""
heres what needs to happen:
1. I give the user my link that has the correct params
2. I spin up the server on localhost:3030/catch and /token
    -catch being a webpage that takes the link and then repackages it and POST's it to /token
    -token will already be listening waiting for the access_token
3. Once I have the access token from /token I'm all good


think about doing a state string for safety and shit
"""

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

        


#link crafting
client_id = "mhvo79lk8hqzyb3h8o09q9xu9vb5xi"
redirect_uri = "http://localhost:3000/catch"
scope = "user:read:follows"
params = f"response_type=token&client_id={client_id}&redirect_uri={redirect_uri}&scope={scope}"
link = f"https://id.twitch.tv/oauth2/authorize?{params}"

print(f"visit this link to login:\n\n{link}")

serv = HTTPServer(("localhost", 3000), Serv)

try:
    serv.serve_forever()
finally:
    serv.server_close()

fragments = parse_qs(serv.recieved_data[1:])
print(fragments)
print(f"\n\n{fragments.get("access_token")[0]}")
