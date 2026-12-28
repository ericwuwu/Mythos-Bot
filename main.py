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

decks = {}
current_deck = {}
hands = {}
roll_history = {}

NUM_DECKS = 5
DEFAULT_HAND_SIZE = 6
DEFAULT_MAX_MP = 10
DEFAULT_MP_REGEN = 4
DEFAULT_DECK_NAME = "Deck"
MP_FLOOR = -100

# ============================================================
# HELPERS
# ============================================================

def get_player(uid):
    if uid not in current_deck:
        current_deck[uid] = 1
    if uid not in decks:
        decks[uid] = {}
        for i in range(1, NUM_DECKS + 1):
            decks[uid][i] = {
                "name": f"{DEFAULT_DECK_NAME} {i}",
                "cards": [],
                "hand_size": DEFAULT_HAND_SIZE,
                "max_mp": DEFAULT_MAX_MP,
                "mp_regen": DEFAULT_MP_REGEN,
                "mp": DEFAULT_MAX_MP,
            }
    return decks[uid][current_deck[uid]]

def get_current_id(uid):
    if uid not in current_deck:
        current_deck[uid] = 1
    return current_deck[uid]

def card_text(num):
    c = LIBRARY[num]
    mp = c["mp"]
    return f"{c['name']} - {mp} Mp" if isinstance(mp, int) else f"{c['name']} - {mp}"

def type_of(num):
    return LIBRARY[num]["type"]

def mp_cost(num):
    m = LIBRARY[num]["mp"]
    return m if isinstance(m, int) else 0

def mp_display(deck):
    # Always read live values from the deck dict
    return f"{deck['mp']}/{deck['max_mp']} (+{deck['mp_regen']} from MP regen)"

def format_hand(hand, deck):
    lines = [f"**MP:** {mp_display(deck)}", "**Cards:**"]
    for i, num in enumerate(hand, 1):
        lines.append(f"{i}. {card_text(num)}")
    return "\n".join(lines)

def format_deck(nums):
    if not nums:
        return "*(empty)*"
    return "\n".join(card_text(n) for n in nums)

def ensure_category(hand, index, cards):
    removed = hand[index]
    remaining = [c for i, c in enumerate(hand) if i != index]
    present_types = {type_of(c) for c in remaining}
    needed_type = type_of(removed) if type_of(removed) not in present_types else None

    pool = [n for n in cards if n not in remaining]
    if not pool:
        pool = list(cards)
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
            "`$add # # #` — add card numbers to current deck\n"
            "`$cards` — show current deck\n"
            "`$copy` — copy current deck's spell list\n"
            "`$draw` — draw a hand from current deck\n"
            "`$x # # #` — use/discard cards and reroll them (costs MP)\n"
            "`$hand` — show current hand + MP\n"
            "`$r` — roll d20\n"
            "`$mp turn` — recover MP for the turn\n"
            "`$deck list` — list your 5 decks\n"
            "`$deck #` — switch to deck #\n"
            "`$deck settings name <text>` — rename current deck\n"
            "`$deck settings hand <#>` — set hand size\n"
            "`$deck settings maxmp <#>` — set max MP\n"
            "`$deck settings regen <#>` — set MP regen per turn\n"
            "`$reset` — clear current deck\n"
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
        deck = get_player(uid)
        added = []
        for n in nums:
            if n in LIBRARY:
                deck["cards"].append(n)
                added.append(n)
            else:
                await message.channel.send(f"Card {n} doesn't exist.")
                return
        await message.channel.send(
            f"Added to **{deck['name']}**: {', '.join(card_text(n) for n in added)}\n\n"
            f"**Deck now:**\n{format_deck(deck['cards'])}"
        )
        return

    # ---------- CARDS ----------
    if lower.startswith('$cards') or lower.startswith('/cards'):
        deck = get_player(uid)
        await message.channel.send(
            f"**{deck['name']}** (Hand {deck['hand_size']} | Max MP {deck['max_mp']} | Regen {deck['mp_regen']})\n"
            f"{format_deck(deck['cards'])}"
        )
        return

    # ---------- COPY ----------
    if lower.startswith('$copy') or lower.startswith('/copy'):
        deck = get_player(uid)
        if not deck["cards"]:
            await message.channel.send("Your deck is empty — use `$add` first.")
            return
        await message.channel.send("```\n" + "\n".join(card_text(n) for n in deck["cards"]) + "\n```")
        return

    # ---------- DRAW ----------
    if lower.startswith('$draw') or lower.startswith('/draw'):
        deck = get_player(uid)
        hs = deck["hand_size"]
        if len(deck["cards"]) < hs:
            await message.channel.send(f"Deck needs at least {hs} cards to draw a hand (you have {len(deck['cards'])}).")
            return
        hand = random.sample(deck["cards"], hs)
        hands[uid] = hand
        await message.channel.send(f"{message.author.mention}, here are your cards:\n{format_hand(hand, deck)}")
        return

    # ---------- HAND ----------
    if lower.startswith('$hand') or lower.startswith('/hand'):
        if uid not in hands:
            await message.channel.send("No hand yet — use `$draw`.")
            return
        deck = get_player(uid)
        await message.channel.send(format_hand(hands[uid], deck))
        return

    # ---------- X (use/discard + reroll, costs MP) ----------
    if lower.startswith('$x') or lower.startswith('/x'):
        if uid not in hands:
            await message.channel.send("You need to `$draw` first.")
            return
        parts = content.split()[1:]
        if not parts:
            await message.channel.send("Use: `$x # # #` (card positions)")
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

        deck = get_player(uid)
        total_cost = sum(mp_cost(hand[i]) for i in idxs)
        new_mp = deck["mp"] - total_cost

        if new_mp < MP_FLOOR:
            await message.channel.send(f"Can't go below {MP_FLOOR} MP! Need {total_cost}, have {deck['mp']}.")
            return

        deck["mp"] = new_mp

        for i in idxs:
            hand[i] = ensure_category(hand, i, deck["cards"])

        hands[uid] = hand
        await message.channel.send(
            f"{message.author.mention}, used {total_cost} MP.\n{format_hand(hand, deck)}"
        )
        return

    # ---------- R (d20) ----------
    if lower.startswith('$r') or lower.startswith('/r'):
        r = roll_d20_with_rarity(uid)
        await message.channel.send(f"You rolled a d20 and got **{r}**")
        return

    # ---------- MP TURN ----------
    if lower.startswith('$mp turn') or lower.startswith('/mp turn'):
        deck = get_player(uid)
        rec = deck["mp_regen"]
        deck["mp"] = min(deck["max_mp"], deck["mp"] + rec)
        await message.channel.send(f"Recovered {rec} MP. **MP:** {mp_display(deck)}")
        return

    # ---------- DECK (system) ----------
    if lower.startswith('$deck') or lower.startswith('/deck'):
        parts = content.split()
        if len(parts) >= 2 and parts[1].lower() == "list":
            get_player(uid)
            lines = ["**Your decks:**"]
            for i in range(1, NUM_DECKS + 1):
                d = decks[uid][i]
                marker = " ⬅️ current" if i == get_current_id(uid) else ""
                lines.append(f"{i}. {d['name']} — {len(d['cards'])} cards, hand {d['hand_size']}, max MP {d['max_mp']}, regen {d['mp_regen']}{marker}")
            await message.channel.send("\n".join(lines))
            return
        if len(parts) >= 3 and parts[1].lower() == "settings":
            deck = get_player(uid)
            key = parts[2].lower()
            if key == "name":
                new_name = " ".join(parts[3:]).strip()
                if not new_name:
                    await message.channel.send("Use: `$deck settings name <text>`")
                    return
                deck["name"] = new_name
                await message.channel.send(f"Deck renamed to **{new_name}**.")
                return
            if key == "hand" and len(parts) >= 4 and parts[3].isdigit():
                deck["hand_size"] = int(parts[3])
                await message.channel.send(f"Hand size set to {deck['hand_size']}.")
                return
            if key == "maxmp" and len(parts) >= 4 and parts[3].isdigit():
                deck["max_mp"] = int(parts[3])
                if deck["mp"] > deck["max_mp"]:
                    deck["mp"] = deck["max_mp"]
                await message.channel.send(f"Max MP set to {deck['max_mp']}.")
                return
            if key == "regen" and len(parts) >= 4 and parts[3].isdigit():
                deck["mp_regen"] = int(parts[3])
                await message.channel.send(f"MP regen set to {deck['mp_regen']}.")
                return
            await message.channel.send(
                "Use: `$deck settings name <text>` | `hand <#>` | `maxmp <#>` | `regen <#>`"
            )
            return
        if len(parts) >= 2 and parts[1].isdigit():
            n = int(parts[1])
            if 1 <= n <= NUM_DECKS:
                get_player(uid)
                current_deck[uid] = n
                d = decks[uid][n]
                await message.channel.send(
                    f"Switched to **{d['name']}** (deck {n}).\n"
                    f"Cards: {len(d['cards'])} | Hand {d['hand_size']} | Max MP {d['max_mp']} | Regen {d['mp_regen']} | MP {mp_display(d)}"
                )
            else:
                await message.channel.send(f"Deck number must be 1-{NUM_DECKS}.")
            return
        deck = get_player(uid)
        await message.channel.send(
            f"**{deck['name']}** (deck {get_current_id(uid)})\n"
            f"Cards: {len(deck['cards'])} | Hand {deck['hand_size']} | Max MP {deck['max_mp']} | Regen {deck['mp_regen']} | MP {mp_display(deck)}"
        )
        return

    # ---------- RESET ----------
    if lower.startswith('$reset') or lower.startswith('/reset'):
        parts = content.split()
        if len(parts) >= 2 and parts[1].lower() == "all":
            decks.clear()
            current_deck.clear()
            hands.clear()
            roll_history.clear()
            await message.channel.send("All temp files reset for everybody.")
            return
        deck = get_player(uid)
        deck["cards"] = []
        if uid in hands:
            hands[uid] = []
        await message.channel.send(f"Cleared **{deck['name']}**'s cards.")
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
