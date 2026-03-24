# What is it?
Just a simple event listener for Twitch Channel Points redeems that can show text in OBS. A friend asked me to make it, so I did.

Heavily based on https://github.com/zfox23/twitchChatListener — if you want to do something similar, start there.

I'm plagued with microservices for life on top of being sick while writing this code, so I recommend not reading it at all.


to run the bot
1. Open `<twitchChatListener Repo Directory>\web\twitchChatListener.js` in your favorite text editor.
2. Look toward the top of the file for `const TWITCH_CHANNEL_NAME = "CHANGEME";`. Change `"CHANGEME"` to the name of your Twitch channel.
    - For me, I would change `"CHANGEME"` to `"NikPlayAnon"`.
3. Inside the definition of `CUSTOM_REWARD_ID_DICTIONARY`, you'll see `CUSTOM_REWARD_ID_01`. Replace `CUSTOM_REWARD_ID_01` with the `<Custom Reward ID>` that you saw in the developer console above. to get set id i used `https://github.com/instafluff/TwitchCustomRewardID`
4. Install Python and dependencies: `pip install -r requirements.txt`
5. run `run.bat`, it will open a few consoles, dont warry opensource mean safe! right?..
Run run.bat. It will open a few consoles and a web page — don’t close the web page; it runs in the background while open.
This project reads Twitch chat without using direct Twitch API keys; it was written that way in the zfox23 repo, and im too lazy to explain to everyone how to get api keys so i left is as is.
6. to see the message in your obs, just add it as a browser source `http://localhost:8000`

do with this code whatever you want