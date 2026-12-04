# ============================================================
# MESSAGEGUARD - PATTERN DATABASE
# ============================================================

# Suspicious individual words and their risk scores
SUSPICIOUS_WORDS = {

    # Financial
    "bank": 10,
    "payment": 10,
    "refund": 10,
    "cashback": 10,
    "money": 5,
    "transfer": 10,
    "investment": 10,
    "profit": 10,

    # Personal information
    "otp": 20,
    "password": 20,
    "pin": 20,
    "verify": 10,
    "verification": 10,

    # Urgency
    "urgent": 10,
    "immediately": 10,
    "limited": 10,
    "blocked": 15,
    "suspended": 15,

    # Rewards
    "winner": 15,
    "won": 15,
    "prize": 15,
    "reward": 10,
    "free": 10,
    "bonus": 10,
    "offer": 5,
    "claim": 10,

    # Suspicious links
    "click": 15,
    "link": 15,

    # Threatening language
    "threat": 25,
    "threaten": 25,
    "hurt": 25,
    "harm": 25,
    "attack": 25,
    "kill": 30,
    "destroy": 25,
    "revenge": 20,

    # Abusive / harassing language
    "idiot": 10,
    "stupid": 10,
    "fool": 10,
    "loser": 10,
    "useless": 10,
    "shut-up": 10
}


# Suspicious phrases receive additional scores
SUSPICIOUS_PHRASES = {

    # Scam phrases
    "click here": 15,
    "act now": 15,
    "claim your prize": 20,
    "verify your account": 20,
    "send your otp": 25,
    "limited time offer": 15,
    "you have won": 20,
    "account will be blocked": 20,

    # Threatening phrases
    "i will hurt you": 30,
    "i will harm you": 30,
    "i will attack you": 30,
    "you will regret this": 20,
    "you will pay for this": 20,

    # Abusive / harassment phrases
    "you are stupid": 15,
    "you are an idiot": 15,
    "shut up": 10
}


# Categories used by the detector
CATEGORIES = {

    "Financial": [
        "bank",
        "payment",
        "refund",
        "cashback",
        "money",
        "transfer",
        "investment",
        "profit"
    ],

    "Personal Information": [
        "otp",
        "password",
        "pin",
        "verify",
        "verification"
    ],

    "Urgency": [
        "urgent",
        "immediately",
        "limited",
        "blocked",
        "suspended"
    ],

    "Rewards": [
        "winner",
        "won",
        "prize",
        "reward",
        "free",
        "bonus",
        "offer",
        "claim"
    ],

    "Suspicious Links": [
        "click",
        "link"
    ],

    "Threatening Language": [
        "threat",
        "threaten",
        "hurt",
        "harm",
        "attack",
        "kill",
        "destroy",
        "revenge"
    ],

    "Abusive Language": [
        "idiot",
        "stupid",
        "fool",
        "loser",
        "useless",
        "shut-up"
    ]
}


# Extra score added when a suspicious link is detected
LINK_SCORE = 15