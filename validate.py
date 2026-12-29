import requests
token = ""
response = requests.get("https://id.twitch.tv/oauth2/validate",
                        headers={
                        "Authorization" : f"Bearer {token}"
                        }
                        )
print(response.json())
