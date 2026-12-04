# ============================================================
# MESSAGEGUARD - DETECTION ENGINE
# ============================================================

import re

from patterns import (
    SUSPICIOUS_WORDS,
    SUSPICIOUS_PHRASES,
    CATEGORIES,
    LINK_SCORE
)


# ============================================================
# MESSAGE PREPROCESSING
# ============================================================

def preprocess_message(message):
    """
    Convert the message into a standard form
    so that pattern matching becomes easier.
    """

    message = message.lower()

    # Replace multiple spaces with one space
    message = re.sub(r"\s+", " ", message)

    return message.strip()


# ============================================================
# SUSPICIOUS WORD DETECTION
# ============================================================

def find_suspicious_words(message):
    """
    Find suspicious individual words in the message.
    """

    found_words = []

    # Extract individual words
    words = re.findall(r"\b[\w-]+\b", message)

    for word in SUSPICIOUS_WORDS:

        if word in words:
            found_words.append(word)

    return found_words


# ============================================================
# SUSPICIOUS PHRASE DETECTION
# ============================================================

def find_suspicious_phrases(message):
    """
    Find suspicious multi-word phrases.
    """

    found_phrases = []

    for phrase in SUSPICIOUS_PHRASES:

        if phrase in message:
            found_phrases.append(phrase)

    return found_phrases


# ============================================================
# LINK DETECTION
# ============================================================

def detect_links(message):
    """
    Detect common website links.
    """

    link_pattern = r"(https?://\S+|www\.\S+)"

    links = re.findall(link_pattern, message)

    return links


# ============================================================
# BEHAVIORAL SIGNAL DETECTION
# ============================================================

def detect_behavioral_signals(original_message, links):
    """
    Detect suspicious formatting and message behavior.
    """

    signals = []
    bonus_score = 0

    # --------------------------------------------------------
    # Excessive capitalization
    # --------------------------------------------------------

    letters = [
        character
        for character in original_message
        if character.isalpha()
    ]

    if len(letters) >= 8:

        uppercase_letters = [
            character
            for character in letters
            if character.isupper()
        ]

        uppercase_ratio = (
            len(uppercase_letters) / len(letters)
        )

        if uppercase_ratio >= 0.65:

            signals.append(
                "Excessive capitalization"
            )

            bonus_score += 10

    # --------------------------------------------------------
    # Excessive exclamation marks
    # --------------------------------------------------------

    exclamation_count = original_message.count("!")

    if exclamation_count >= 3:

        signals.append(
            "Excessive exclamation marks"
        )

        bonus_score += 5

    # --------------------------------------------------------
    # Multiple links
    # --------------------------------------------------------

    if len(links) >= 2:

        signals.append(
            "Multiple links detected"
        )

        bonus_score += 10

    return signals, bonus_score


# ============================================================
# CATEGORY COMBINATION DETECTION
# ============================================================

def detect_combinations(categories):
    """
    Detect combinations of suspicious categories.
    """

    combinations = []
    bonus_score = 0

    # --------------------------------------------------------
    # Financial + Personal Information
    # --------------------------------------------------------

    if (
        "Financial" in categories
        and "Personal Information" in categories
    ):

        combinations.append(
            "Financial + Personal Information"
        )

        bonus_score += 15

    # --------------------------------------------------------
    # Threat + Urgency
    # --------------------------------------------------------

    if (
        "Threatening Language" in categories
        and "Urgency" in categories
    ):

        combinations.append(
            "Threat + Urgency"
        )

        bonus_score += 15

    # --------------------------------------------------------
    # Rewards + Suspicious Links
    # --------------------------------------------------------

    if (
        "Rewards" in categories
        and "Suspicious Links" in categories
    ):

        combinations.append(
            "Reward + Suspicious Link"
        )

        bonus_score += 10

    # --------------------------------------------------------
    # Urgency + Personal Information
    # --------------------------------------------------------

    if (
        "Urgency" in categories
        and "Personal Information" in categories
    ):

        combinations.append(
            "Urgency + Personal Information"
        )

        bonus_score += 10

    # --------------------------------------------------------
    # Threat + Abuse
    # --------------------------------------------------------

    if (
        "Threatening Language" in categories
        and "Abusive Language" in categories
    ):

        combinations.append(
            "Threat + Abusive Language"
        )

        bonus_score += 10

    return combinations, bonus_score


# ============================================================
# CATEGORY DETECTION
# ============================================================

def detect_categories(found_words, found_phrases):
    """
    Determine which suspicious categories
    are present in the message.
    """

    categories_found = []

    for category, patterns in CATEGORIES.items():

        category_detected = False

        # Check suspicious words
        for word in found_words:

            if word in patterns:
                category_detected = True
                break

        # Check suspicious phrases
        if not category_detected:

            for phrase in found_phrases:

                for pattern in patterns:

                    if pattern in phrase:

                        category_detected = True
                        break

                if category_detected:
                    break

        if category_detected:
            categories_found.append(category)

    return categories_found


# ============================================================
# RISK SCORE CALCULATION
# ============================================================

def calculate_score(found_words, found_phrases, links):
    """
    Calculate the base risk score.
    """

    score = 0

    # --------------------------------------------------------
    # Score suspicious words
    # --------------------------------------------------------

    for word in found_words:

        score += SUSPICIOUS_WORDS[word]

    # --------------------------------------------------------
    # Score suspicious phrases
    # --------------------------------------------------------

    for phrase in found_phrases:

        score += SUSPICIOUS_PHRASES[phrase]

    # --------------------------------------------------------
    # Score suspicious links
    # --------------------------------------------------------

    if links:

        score += LINK_SCORE

    # Keep base score within 100
    score = min(score, 100)

    return score


# ============================================================
# RISK CLASSIFICATION
# ============================================================

def classify_risk(score):
    """
    Convert numerical score into a risk level.
    """

    if score <= 25:

        return "LOW"

    elif score <= 50:

        return "MEDIUM"

    elif score <= 75:

        return "HIGH"

    else:

        return "VERY HIGH"


# ============================================================
# RECOMMENDATION GENERATOR
# ============================================================

def generate_recommendation(categories, risk):
    """
    Generate a recommendation based on
    detected suspicious categories.
    """

    recommendations = []

    # Financial messages
    if "Financial" in categories:

        recommendations.append(
            "Do not share banking or payment information."
        )

    # Personal information
    if "Personal Information" in categories:

        recommendations.append(
            "Never share OTPs, passwords or PINs."
        )

    # Suspicious links
    if "Suspicious Links" in categories:

        recommendations.append(
            "Avoid opening unknown links."
        )

    # Rewards
    if "Rewards" in categories:

        recommendations.append(
            "Verify the offer through an official source."
        )

    # Urgency
    if "Urgency" in categories:

        recommendations.append(
            "Do not make decisions under pressure."
        )

    # Threatening language
    if "Threatening Language" in categories:

        recommendations.append(
            "Do not engage with threatening messages."
        )

    # Abusive language
    if "Abusive Language" in categories:

        recommendations.append(
            "Consider blocking or reporting abusive messages."
        )

    # No suspicious category
    if not recommendations:

        if risk == "LOW":

            return "No major suspicious patterns were detected."

        return "Be cautious and verify the sender."

    return " ".join(recommendations)


# ============================================================
# MAIN ANALYSIS FUNCTION
# ============================================================

def analyze_message(message):
    """
    Main function that performs the complete analysis.
    """

    # Keep the original message for behavioral analysis
    original_message = message

    # --------------------------------------------------------
    # Validate input
    # --------------------------------------------------------

    if not isinstance(message, str):

        message = str(message)

    if not message.strip():

        return {
            "score": 0,
            "risk": "LOW",
            "words": [],
            "phrases": [],
            "categories": [],
            "links": [],
            "word_count": 0,
            "character_count": 0,
            "behavioral_signals": [],
            "combinations": [],
            "recommendation": "Please enter a message to analyze."
        }

    # --------------------------------------------------------
    # Preprocess message
    # --------------------------------------------------------

    message = preprocess_message(message)

    # --------------------------------------------------------
    # Detect suspicious words
    # --------------------------------------------------------

    found_words = find_suspicious_words(message)

    # --------------------------------------------------------
    # Detect suspicious phrases
    # --------------------------------------------------------

    found_phrases = find_suspicious_phrases(message)

    # --------------------------------------------------------
    # Detect links
    # --------------------------------------------------------

    links = detect_links(message)

    # --------------------------------------------------------
    # Detect behavioral signals
    # --------------------------------------------------------

    behavioral_signals, behavioral_bonus = (
        detect_behavioral_signals(
            original_message,
            links
        )
    )

    # --------------------------------------------------------
    # Detect categories
    # --------------------------------------------------------

    categories = detect_categories(
        found_words,
        found_phrases
    )

    # --------------------------------------------------------
    # Detect combinations
    # --------------------------------------------------------

    combinations, combination_bonus = (
        detect_combinations(categories)
    )

    # --------------------------------------------------------
    # Calculate base score
    # --------------------------------------------------------

    score = calculate_score(
        found_words,
        found_phrases,
        links
    )

    # --------------------------------------------------------
    # Add behavioral bonus
    # --------------------------------------------------------

    score += behavioral_bonus

    # --------------------------------------------------------
    # Add combination bonus
    # --------------------------------------------------------

    score += combination_bonus

    # --------------------------------------------------------
    # Keep final score within 0-100
    # --------------------------------------------------------

    score = min(score, 100)

    # --------------------------------------------------------
    # Determine risk level
    # --------------------------------------------------------

    risk = classify_risk(score)

    # --------------------------------------------------------
    # Generate recommendation
    # --------------------------------------------------------

    recommendation = generate_recommendation(
        categories,
        risk
    )

    # --------------------------------------------------------
    # Calculate message statistics
    # --------------------------------------------------------

    word_count = len(message.split())

    character_count = len(message)

    # --------------------------------------------------------
    # Return complete analysis
    # --------------------------------------------------------

    return {
        "score": score,
        "risk": risk,
        "words": found_words,
        "phrases": found_phrases,
        "categories": categories,
        "links": links,
        "word_count": word_count,
        "character_count": character_count,
        "behavioral_signals": behavioral_signals,
        "combinations": combinations,
        "recommendation": recommendation
    }