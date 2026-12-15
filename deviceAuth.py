import requests

"""
i'm doing the device auth flow now?
i post the client id and the scopes to the device oauth page
get back device code and other shit
show link and code for user to go authenticate
then GET from the token oauth page with the deviceid as well as scopes and client id again
so that we can have the acces token

I think this'll be okay for now but i should maybe try the lookback shell server thing beacuse it seems easier on the user
WAIT
i could lowk make something called a serverless function which would make it so that i could use a private app and they wouldn't need to login
but still use the official twitch api i think i can get away with the free tier but also that would mean i have to keep that up
which sounds like a lot of work
maybe not this time
"""
