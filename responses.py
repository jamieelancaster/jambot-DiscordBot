def get_response(message) -> str:
    p_message = message.lower()

    if "1984" in p_message:
        return "<:1984:1051269758164668497>"

    if p_message == ".help":
        return "`I can't help you, you think i have a clue what's going on around here???? I'm just a poorly made " \
               "discord bot.` "

    if "<@1058557503534792814>" in p_message:
        return "piss off, dont @ me nerd"

    if "-ban" in p_message or "-kick" in p_message or "-warn" in p_message:
        return "<:1984:1051269758164668497>"

    if "ban" in p_message and "jambot" in p_message:
        return "L + Ratio + Bozo + Shut it moron"
