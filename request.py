import json, requests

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
print(data)
with open("response.json", "w") as file:
    file.write(json.dumps(data))


