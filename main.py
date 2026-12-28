import os
import discord
import random

intents = discord.Intents.default()
intents.message_content = True
client = discord.Client(intents=intents)

# ============================================================
# CARD LIBRARY
# ============================================================

LIBRARY = {
    # ELEMENTS
    1:  {"name": "Fire",       "mp": 3,  "type": "element", "info": "creates flames using mana"},
    2:  {"name": "Wind",       "mp": 3,  "type": "element", "info": "creates wind using mana"},
    3:  {"name": "Water",      "mp": 3,  "type": "element", "info": "creates water using mana"},
    4:  {"name": "Earth",      "mp": 3,  "type": "element", "info": "creates earth using mana"},
    5:  {"name": "Null",       "mp": 1,  "type": "element", "info": "solidifies pure mana, able to take on aspects of elements it comes in contact with"},
    6:  {"name": "Dark",       "mp": 4,  "type": "element", "info": "creates darkness using mana, weak physically unless condensed"},
    7:  {"name": "Light",      "mp": 4,  "type": "element", "info": "creates light using mana, weak physically unless condensed"},
    8:  {"name": "Magma",      "mp": 5,  "type": "element", "info": "creates magma, a fusion of <Fire> and <Earth> using mana"},
    9:  {"name": "Lightning",  "mp": 6,  "type": "element", "info": "creates lightning using mana, advanced form of <Fire> that strikes with clusters of electricity"},
    10: {"name": "Ice",        "mp": 5,  "type": "element", "info": "creates ice using mana, advanced form of <Water> that spreads its frozen touch"},
    11: {"name": "Storm",      "mp": 6,  "type": "element", "info": "creates miniature storms using mana, a fusion of <Wind> and <Water> (if condensed, chance of electricity generated is increased)"},
    12: {"name": "Sound",      "mp": 3,  "type": "element", "info": "creates sound using mana, advanced form of <Wind> that uses precise manipulation and could create shockwaves"},
    13: {"name": "Vacuum",     "mp": 6,  "type": "element", "info": "creates a vacuum using mana, advanced form of <Wind> that sucks out the very matter from a area"},
    14: {"name": "Metal",      "mp": 5,  "type": "element", "info": "creates metal using mana, advanced form of <Earth> that forms reinforced alloy several times stronger than stone (its traits can vary)"},
    15: {"name": "Gravity",    "mp": 6,  "type": "element", "info": "creates a gravity field using mana, advanced form of <Earth> that warps space towards a direction"},
    16: {"name": "Demonic",    "mp": 6,  "type": "element", "info": "summons demonic energy using mana, eats away at the one's flesh using their sins and leaving the wound difficult to heal (optional targeting)"},
    17: {"name": "Divine",     "mp": 6,  "type": "element", "info": "summons divine energy using mana, judges targets for their sins and mends the wounds of allies (optional targeting)"},
    18: {"name": "Hellfire",   "mp": 8,  "type": "element", "info": "creates hellfire using mana, a fusion of <Fire> and <Divine> that passes judgement on a target, burning for as long as their sins can fuel it (optional targeting, can heal allies)"},
    19: {"name": "Permafrost", "mp": 8,  "type": "element", "info": "creates permafrost using mana, a fusion of <Ice> and <Demonic> that corrodes one's skin, freezing it for as long as their sins can fuel it (optional targeting, hard to heal)"},
    20: {"name": "Void",       "mp": 10, "type": "element", "info": "creates a void, a tear in space using mana that rips apart anything it touches, its sheer power makes it difficult to manipulate as a element, causing elements, shapes, and trajectories added to be double cost (the void is slow moving but overwhelmingly powerful)"},
    # SHAPES
    21: {"name": "Ball",       "mp": 2, "type": "shape", "info": "condenses the element into a ball, rupturing when broken"},
    22: {"name": "Bolt",       "mp": 2, "type": "shape", "info": "condenses the element into a javelin, piercing those in its path"},
    23: {"name": "Wall",       "mp": 3, "type": "shape", "info": "condenses the element into a wall about 6 by 6 ft in length (able to be slightly changed)"},
    24: {"name": "Burst",      "mp": 3, "type": "shape", "info": "condenses the element that then explodes out in every direction with great force"},
    25: {"name": "Slash",      "mp": 2, "type": "shape", "info": "condenses the element into a crescent shape able to cut through those in its way"},
    26: {"name": "Pillar",     "mp": 4, "type": "shape", "info": "shoots out a element in a circular beam several feet wide from the ground/sky in a vertical direction for several seconds"},
    27: {"name": "Swamp",      "mp": 5, "type": "shape", "info": "spreads the element on the ground in a 10 feet diameter"},
    28: {"name": "Beam",       "mp": 4, "type": "shape", "info": "shoots out a element in a small circular beam like a laser for several seconds"},
    29: {"name": "Wire",       "mp": 2, "type": "shape", "info": "condenses the element into a single sharp thread, its length variable"},
    30: {"name": "Trail",      "mp": 2, "type": "shape", "info": "leaves a trail of a element as the spells move, the lingering effect is a weaker version of said element"},
    # COMMANDS
    31: {"name": "Forward",  "mp": 1,  "type": "command", "info": "propels a spell forward, its direction is varying"},
    32: {"name": "Down",     "mp": 1,  "type": "command", "info": "slams the spell downwards quickly"},
    33: {"name": "Spin",     "mp": 2,  "type": "command", "info": "spins the entire or parts of the spell around"},
    34: {"name": "Split",    "mp": 2,  "type": "command", "info": "splits a spell into smaller versions, number of splits varying"},
    35: {"name": "Reverse",  "mp": "ask", "type": "command", "info": "reverses the trajectory that went before it"},
    36: {"name": "Chain",    "mp": 3,  "type": "command", "info": "chain the spell's effect from one target to another near each other"},
    37: {"name": "Trap",     "mp": 4,  "type": "command", "info": "places a spell on the ground that is activated when something is over its surface"},
    38: {"name": "Arc",      "mp": 2,  "type": "command", "info": "propels a spell forward in a arc, its direction varying"},
    39: {"name": "Expand",   "mp": "ask", "type": "command", "info": "doubles the size of a spell, costing x2 more Mp each size double"},
    40: {"name": "Shrink",   "mp": "ask", "type": "command", "info": "halves the size of a spell, costing x2 more Mp each size is halved"},
    41: {"name": "Drill",    "mp": 4,  "type": "command", "info": "propel a spell forward in a arc, piercing through environments in its way"},
    42: {"name": "Turn",     "mp": 1,  "type": "command", "info": "a weaker <forward> used to make a spell redirect towards the target"},
    43: {"name": "Homing",   "mp": 3,  "type": "command", "info": "curves the spell towards a target slightly"},
    44: {"name": "Ripple",   "mp": 5,  "type": "command", "info": "sends out a spell in a 360 wave that ripples outward, fast at first but slows as it goes further (stops at environments blocking its way)"},
    45: {"name": "Delay",    "mp": 1,  "type": "command", "info": "delays the next cards in sequence for a spell, time delayed varying"},
    46: {"name": "Curse",    "mp": 5,  "type": "command", "info": "curses the target based on how much the spell hits them and activates the next spell"},
    47: {"name": "Soften",   "mp": "ask", "type": "command", "info": "softens the spell or spell shape, intensity based on amount of mp used"},
    48: {"name": "Harden",   "mp": "ask", "type": "command", "info": "hardens the spell or spell shape, intensity based on amount of mp used"},
    49: {"name": "External", "mp": 3,  "type": "command", "info": "gathers the element specified and allows the user to manipulate it with spell cards"},
    50: {"name": "Memory",   "mp": "ask", "type": "command", "info": "copies cards used recently, the cards costing the mirrored cards' total mp +1 mp per card"},
}

# ============================================================
# STATE
# ============================================================

decks = {}          # user_id -> [card_numbers]
players = {}        # user_id -> {"mp", "cap", "recovery"}
hands = {}          # user_id -> [card_numbers]
roll_history = {}   # user_id -> [rolls]

DEFAULT_RECOVERY = 4
HAND_SIZE = 6
MP_FLOOR = -100

# ============================================================
# HELPERS
# ============================================================

def get_player(uid):
    if uid not in players:
        players[uid] = {"mp": 0, "cap": 100, "recovery": DEFAULT_RECOVERY}
    return players[uid]

def get_deck(uid):
    if uid not in decks:
        decks[uid] = []
    return decks[uid]

def card_text(num):
    c = LIBRARY[num]
    mp = c["mp"]
    return f"{c['name']} - {mp} Mp" if isinstance(mp, int) else f"{c['name']} - {mp}"

def type_of(num):
    return LIBRARY[num]["type"]

def mp_cost(num):
    m = LIBRARY[num]["mp"]
    return m if isinstance(m, int) else 0

def format_hand(hand):
    lines = ["**Cards:**"]
    for i, num in enumerate(hand, 1):
        lines.append(f"{i}. {card_text(num)}")
    return "\n".join(lines)

def format_deck(nums):
    if not nums:
        return "*(empty)*"
    return "\n".join(card_text(n) for n in nums)

def ensure_category(hand, index, deck):
    """Replace hand[index] with a card from the player's deck,
    keeping at least one of each category present in the hand."""
    removed = hand[index]
    remaining = [c for i, c in enumerate(hand) if i != index]
    present_types = {type_of(c) for c in remaining}
    needed_type = type_of(removed) if type_of(removed) not in present_types else None

    pool = [n for n in deck if n not in remaining]
    if not pool:
        pool = list(deck)
    if needed_type:
        typed = [n for n in pool if type_of(n) == needed_type]
        if typed:
            pool = typed

    return random.choice(pool)

def roll_d20_with_rarity(uid):
    history = roll_history.setdefault(uid, [])
    streak = 0
    for r in reversed(history):
        if r <= 5:
            streak += 1
        else:
            break
    weights = []
    for v in range(1, 21):
        if v <= 5:
            w = 1.0 / (2 ** streak)
        else:
            w = 1.0 + streak * 0.5
        weights.append(w)
    result = random.choices(range(1, 21), weights=weights, k=1)[0]
    history.append(result)
    if len(history) > 20:
        history.pop(0)
    return result

# ============================================================
# EVENTS
# ============================================================

@client.event
async def on_ready():
    print('We have logged in as {0.user}'.format(client))

@client.event
async def on_message(message):
    if message.author == client.user:
        return

    content = message.content.strip()
    lower = content.lower()
    uid = str(message.author.id)

    # ---------- HELP ----------
    if lower.startswith('/help') or lower.startswith('$help'):
        await message.channel.send(
            "**Commands:**\n"
            "`$library all/element/shape/command` — browse cards\n"
            "`$info #` — card info\n"
            "`$add # # #` — add card numbers to your deck\n"
            "`$cards` — show your deck\n"
            "`$copy` — copy your deck's spell list\n"
            "`$draw` — draw a hand from your deck\n"
            "`$x # # #` — use/discard cards and reroll them (costs MP)\n"
            "`$hand` — show current hand\n"
            "`$r` — roll d20\n"
            "`$mp turn` — recover MP for the turn\n"
            "`$settings turn #` — set MP recovery (default 4)\n"
            "`$reset all` — reset all temp files for everyone"
        )
        return

    # ---------- LIBRARY ----------
    if lower.startswith('$library') or lower.startswith('/library'):
        parts = content.split()
        cat = parts[1].lower() if len(parts) > 1 else "all"
        if cat not in ("all", "element", "shape", "command"):
            await message.channel.send("Use: `$library all/element/shape/command`")
            return
        lines = ["**Library:**"]
        for n, c in LIBRARY.items():
            if cat == "all" or c["type"] == cat:
                lines.append(f"{n}. {c['name']} - {c['mp']} Mp")
        await message.channel.send("\n".join(lines))
        return

    # ---------- INFO ----------
    if lower.startswith('$info') or lower.startswith('/info'):
        parts = content.split()
        if len(parts) < 2 or not parts[1].isdigit() or int(parts[1]) not in LIBRARY:
            await message.channel.send("Use: `$info #` (valid card number)")
            return
        n = int(parts[1])
        c = LIBRARY[n]
        await message.channel.send(
            f"**{n}. {c['name']} - {c['mp']} Mp**\n"
            f"Type: {c['type']}\n"
            f"Info: [{c['info']}]"
        )
        return

    # ---------- ADD ----------
    if lower.startswith('$add') or lower.startswith('/add'):
        parts = content.split()[1:]
        nums = [int(p) for p in parts if p.isdigit()]
        if not nums:
            await message.channel.send("Use: `$add # # #` (card numbers only, one line)")
            return
        deck = get_deck(uid)
        added = []
        for n in nums:
            if n in LIBRARY:
                deck.append(n)
                added.append(n)
            else:
                await message.channel.send(f"Card {n} doesn't exist.")
                return
        await message.channel.send(f"Added to deck: {', '.join(card_text(n) for n in added)}\n\n**Deck now:**\n{format_deck(deck)}")
        return

    # ---------- CARDS ----------
    if lower.startswith('$cards') or lower.startswith('/cards'):
        await message.channel.send(f"**Your deck:**\n{format_deck(get_deck(uid))}")
        return

    # ---------- COPY ----------
    if lower.startswith('$copy') or lower.startswith('/copy'):
        deck = get_deck(uid)
        if not deck:
            await message.channel.send("Your deck is empty — use `$add` first.")
            return
        await message.channel.send("```\n" + "\n".join(card_text(n) for n in deck) + "\n```")
        return

    # ---------- DRAW ----------
    if lower.startswith('$draw') or lower.startswith('/draw'):
        deck = get_deck(uid)
        if len(deck) < HAND_SIZE:
            await message.channel.send(f"Deck needs at least {HAND_SIZE} cards to draw a hand (you have {len(deck)}).")
            return
        hand = random.sample(deck, HAND_SIZE)
        hands[uid] = hand
        await message.channel.send(f"{message.author.mention}, here are your cards:\n{format_hand(hand)}")
        return

    # ---------- HAND ----------
    if lower.startswith('$hand') or lower.startswith('/hand'):
        if uid not in hands:
            await message.channel.send("No hand yet — use `$draw`.")
            return
        await message.channel.send(format_hand(hands[uid]))
        return

    # ---------- X (use/discard + reroll, costs MP) ----------
    if lower.startswith('$x') or lower.startswith('/x'):
        if uid not in hands:
            await message.channel.send("You need to `$draw` first.")
            return
        parts = content.split()[1:]
        if not parts:
            await message.channel.send("Use: `$x # # #` (card positions 1-6)")
            return
        hand = hands[uid].copy()
        try:
            idxs = sorted({int(p) - 1 for p in parts})
        except ValueError:
            await message.channel.send("Use numbers only, e.g. `$x 1 3`.")
            return
        if any(i < 0 or i >= len(hand) for i in idxs):
            await message.channel.send(f"Card numbers must be 1-{len(hand)}.")
            return

        player = get_player(uid)
        total_cost = sum(mp_cost(hand[i]) for i in idxs)
        new_mp = player["mp"] - total_cost

        if new_mp < MP_FLOOR:
            await message.channel.send(f"Can't go below {MP_FLOOR} MP! Need {total_cost}, have {player['mp']}.")
            return

        warning = ""
        if player["mp"] >= 0 and new_mp < 0:
            warning = "\n⚠️ **You've gone negative — you can't cast anything until your MP is above 0.**"

        player["mp"] = new_mp

        deck = get_deck(uid)
        for i in idxs:
            hand[i] = ensure_category(hand, i, deck)

        hands[uid] = hand
        await message.channel.send(
            f"{message.author.mention}, used {total_cost} MP (now {player['mp']} MP).{warning}\n"
            f"{format_hand(hand)}"
        )
        return

    # ---------- R (d20) ----------
    if lower.startswith('$r') or lower.startswith('/r'):
        r = roll_d20_with_rarity(uid)
        await message.channel.send(f"You rolled a d20 and got **{r}**")
        return

    # ---------- MP TURN ----------
    if lower.startswith('$mp turn') or lower.startswith('/mp turn'):
        player = get_player(uid)
        rec = player["recovery"]
        player["mp"] = min(player["cap"], player["mp"] + rec)
        await message.channel.send(f"Recovered {rec} MP. You now have {player['mp']} MP.")
        return

    # ---------- SETTINGS ----------
    if lower.startswith('$settings') or lower.startswith('/settings'):
        parts = content.split()
        if len(parts) >= 3 and parts[1].lower() == "turn" and parts[2].isdigit():
            target = message.author
            for m in message.mentions:
                target = m
                break
            t_uid = str(target.id)
            p = get_player(t_uid)
            p["recovery"] = int(parts[2])
            await message.channel.send(f"{target.mention}'s MP recovery per turn set to {p['recovery']}.")
        else:
            await message.channel.send("Use: `$settings turn #` (default 4)")
        return

    # ---------- RESET ALL ----------
    if lower.startswith('$reset all') or lower.startswith('/reset all'):
        decks.clear()
        hands.clear()
        players.clear()
        roll_history.clear()
        await message.channel.send("All temp files reset for everybody.")
        return

    # ---------- EXISTING KEEPERS ----------
    if message.content.startswith('roll d20'):
        roll_result = random.randint(1, 20)
        if roll_result < 2:
            await message.channel.send(f'You rolled a d20 and got {roll_result} dm, kill this mf.')
        elif roll_result < 10:
            await message.channel.send(f'You rolled a d20 and got {roll_result} get fucked lmao!')
        elif roll_result < 20:
            await message.channel.send(f'You rolled a d20 and got {roll_result} not bad!')
        else:
            await message.channel.send(f'You rolled a d20 and got {roll_result} sheeeesh')

    if ":sob:" in message.content:
        await message.channel.send("L")

# ============================================================
# RUN
# ============================================================

try:
    token = os.getenv("DISCORD_BOT_TOKEN") or "YOUR_BOT_TOKEN_HERE"
    if token == "YOUR_BOT_TOKEN_HERE":
        print("ERROR: set DISCORD_BOT_TOKEN env var. Never commit real tokens!")
    else:
        client.run(token)
except discord.HTTPException as e:
    if e.status == 429:
        print("Rate limited by Discord. See https://stackoverflow.com/questions/66724687")
    else:
        raise e
