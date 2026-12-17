import requests

response = requests.get("https://id.twitch.tv/oauth2/validate",
                        headers={
                        "Authorization" : "Bearer k79ezumg8etklgxu921ucbmnvh8sky"
                        }
                        )
print(response.json())
