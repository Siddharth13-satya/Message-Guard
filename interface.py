# ============================================================
# MESSAGEGUARD - GRAPHICAL USER INTERFACE
# ============================================================

import tkinter as tk
from tkinter import messagebox
import csv
import os

from detector import analyze_message


# ============================================================
# COLORS
# ============================================================

BG_COLOR = "#0B141D"
PANEL_COLOR = "#162532"
INPUT_COLOR = "#FFFFFF"
TEXT_COLOR = "#FFFFFF"
SECONDARY_TEXT = "#AEBBC6"
ACCENT_COLOR = "#00D9FF"
DARK_COLOR = "#0A1118"
BUTTON_COLOR = "#243A4A"


# ============================================================
# HISTORY FILE
# ============================================================

HISTORY_FILE = os.path.join(
    os.path.dirname(__file__),
    "data",
    "history.csv"
)


# ============================================================
# SAVE ANALYSIS HISTORY
# ============================================================

def save_history(message, result):
    """
    Save the analysis result to history.csv.
    """

    os.makedirs(
        os.path.dirname(HISTORY_FILE),
        exist_ok=True
    )

    file_exists = os.path.exists(HISTORY_FILE)

    with open(
        HISTORY_FILE,
        "a",
        newline="",
        encoding="utf-8"
    ) as file:

        writer = csv.writer(file)

        if not file_exists:
            writer.writerow([
                "Message",
                "Risk Score",
                "Risk Level",
                "Categories"
            ])

        writer.writerow([
            message,
            result["score"],
            result["risk"],
            ", ".join(result["categories"])
        ])


# ============================================================
# SHOW HISTORY
# ============================================================

def show_history():
    """
    Display previous message analysis results.
    """

    history_window = tk.Toplevel(root)

    history_window.title(
        "MessageGuard - Analysis History"
    )

    history_window.geometry("1000x600")

    history_window.configure(
        bg=BG_COLOR
    )

    # --------------------------------------------------------
    # Title
    # --------------------------------------------------------

    title = tk.Label(
        history_window,
        text="📋  ANALYSIS HISTORY",
        font=("Arial", 24, "bold"),
        fg=ACCENT_COLOR,
        bg=BG_COLOR
    )

    title.pack(
        pady=20
    )

    # --------------------------------------------------------
    # Table frame
    # --------------------------------------------------------

    table_frame = tk.Frame(
        history_window,
        bg=PANEL_COLOR
    )

    table_frame.pack(
        fill="both",
        expand=True,
        padx=20,
        pady=10
    )

    # --------------------------------------------------------
    # Text display
    # --------------------------------------------------------

    history_text = tk.Text(
        table_frame,
        bg=DARK_COLOR,
        fg=TEXT_COLOR,
        font=("Arial", 12),
        wrap="none",
        padx=10,
        pady=10
    )

    history_text.pack(
        fill="both",
        expand=True
    )

    # --------------------------------------------------------
    # Read history
    # --------------------------------------------------------

    if not os.path.exists(HISTORY_FILE):

        history_text.insert(
            tk.END,
            "No analysis history available."
        )

        history_text.config(
            state="disabled"
        )

        return

    try:

        with open(
            HISTORY_FILE,
            "r",
            encoding="utf-8"
        ) as file:

            reader = csv.reader(file)

            rows = list(reader)

        if len(rows) <= 1:

            history_text.insert(
                tk.END,
                "No analysis history available."
            )

        else:

            for row in rows:

                history_text.insert(
                    tk.END,
                    "    ".join(row) + "\n"
                )

    except Exception as error:

        history_text.insert(
            tk.END,
            f"Could not load history: {error}"
        )

    history_text.config(
        state="disabled"
    )


# ============================================================
# RISK COLOR
# ============================================================

def get_risk_color(risk):

    if risk == "LOW":
        return "#00FF88"

    elif risk == "MEDIUM":
        return "#FFD166"

    elif risk == "HIGH":
        return "#FF8C42"

    else:
        return "#FF4D6D"


# ============================================================
# UPDATE RISK METER
# ============================================================

def update_risk_meter(score, risk):

    risk_color = get_risk_color(risk)

    risk_meter.delete(
        "all"
    )

    # Background
    risk_meter.create_rectangle(
        0,
        0,
        1000,
        25,
        fill=DARK_COLOR,
        outline=""
    )

    # Score bar
    bar_width = int(
        1000 * score / 100
    )

    risk_meter.create_rectangle(
        0,
        0,
        bar_width,
        25,
        fill=risk_color,
        outline=""
    )


# ============================================================
# ANALYZE MESSAGE
# ============================================================

def analyze():

    message = message_input.get(
        "1.0",
        tk.END
    ).strip()

    # --------------------------------------------------------
    # Empty message
    # --------------------------------------------------------

    if not message:

        messagebox.showwarning(
            "MessageGuard",
            "Please enter a message to analyze."
        )

        return

    # --------------------------------------------------------
    # Analyze message
    # --------------------------------------------------------

    result = analyze_message(
        message
    )

    score = result["score"]
    risk = result["risk"]

    categories = result["categories"]
    words = result["words"]
    phrases = result["phrases"]
    links = result["links"]

    behavioral_signals = result[
        "behavioral_signals"
    ]

    combinations = result[
        "combinations"
    ]

    recommendation = result[
        "recommendation"
    ]

    # --------------------------------------------------------
    # Risk score
    # --------------------------------------------------------

    score_text.set(
        f"Risk Score: {score} / 100"
    )

    # --------------------------------------------------------
    # Risk level
    # --------------------------------------------------------

    risk_text.set(
        f"Risk Level: {risk}"
    )

    risk_label.config(
        fg=get_risk_color(risk)
    )

    # --------------------------------------------------------
    # Risk meter
    # --------------------------------------------------------

    update_risk_meter(
        score,
        risk
    )

    # --------------------------------------------------------
    # Categories
    # --------------------------------------------------------

    if categories:

        category_text.set(
            "Categories: "
            + ", ".join(categories)
        )

    else:

        category_text.set(
            "Categories: None detected"
        )

    # --------------------------------------------------------
    # Statistics
    # --------------------------------------------------------

    stats_text.set(
        f"Words: {result['word_count']}    "
        f"Characters: {result['character_count']}    "
        f"Links: {len(links)}"
    )

    # --------------------------------------------------------
    # Detected patterns
    # --------------------------------------------------------

    patterns_output.delete(
        "1.0",
        tk.END
    )

    if words:

        patterns_output.insert(
            tk.END,
            "Suspicious Words:\n",
            "heading"
        )

        patterns_output.insert(
            tk.END,
            ", ".join(words)
            + "\n\n"
        )

    if phrases:

        patterns_output.insert(
            tk.END,
            "Suspicious Phrases:\n",
            "heading"
        )

        for phrase in phrases:

            patterns_output.insert(
                tk.END,
                "• " + phrase + "\n"
            )

        patterns_output.insert(
            tk.END,
            "\n"
        )

    if links:

        patterns_output.insert(
            tk.END,
            "Suspicious Links:\n",
            "heading"
        )

        for link in links:

            patterns_output.insert(
                tk.END,
                "• " + link + "\n"
            )

        patterns_output.insert(
            tk.END,
            "\n"
        )

    if behavioral_signals:

        patterns_output.insert(
            tk.END,
            "Behavioral Signals:\n",
            "heading"
        )

        for signal in behavioral_signals:

            patterns_output.insert(
                tk.END,
                "• " + signal + "\n"
            )

        patterns_output.insert(
            tk.END,
            "\n"
        )

    if combinations:

        patterns_output.insert(
            tk.END,
            "Risk Combinations:\n",
            "heading"
        )

        for combination in combinations:

            patterns_output.insert(
                tk.END,
                "• " + combination + "\n"
            )

    if (
        not words
        and not phrases
        and not links
        and not behavioral_signals
        and not combinations
    ):

        patterns_output.insert(
            tk.END,
            "No suspicious patterns detected."
        )

    # --------------------------------------------------------
    # Recommendation
    # --------------------------------------------------------

    recommendation_output.config(
        text=recommendation
    )

    # --------------------------------------------------------
    # Save history
    # --------------------------------------------------------

    save_history(
        message,
        result
    )


# ============================================================
# CLEAR MESSAGE
# ============================================================

def clear_message():

    message_input.delete(
        "1.0",
        tk.END
    )

    score_text.set(
        "Risk Score: -- / 100"
    )

    risk_text.set(
        "Risk Level: --"
    )

    risk_label.config(
        fg=TEXT_COLOR
    )

    category_text.set(
        "Categories: --"
    )

    stats_text.set(
        "Statistics: --"
    )

    patterns_output.delete(
        "1.0",
        tk.END
    )

    recommendation_output.config(
        text="Enter a message and click Analyze."
    )

    risk_meter.delete(
        "all"
    )

    risk_meter.create_rectangle(
        0,
        0,
        1000,
        25,
        fill=DARK_COLOR,
        outline=""
    )


# ============================================================
# MAIN GUI
# ============================================================

def create_interface():

    global root
    global message_input
    global score_text
    global risk_text
    global risk_label
    global category_text
    global stats_text
    global patterns_output
    global recommendation_output
    global risk_meter

    # --------------------------------------------------------
    # Main window
    # --------------------------------------------------------

    root = tk.Tk()

    root.title(
        "MessageGuard - Suspicious Message Detection System"
    )

    root.geometry(
        "1250x850"
    )

    root.minsize(
        1000,
        700
    )

    root.configure(
        bg=BG_COLOR
    )

    # --------------------------------------------------------
    # Header
    # --------------------------------------------------------

    header = tk.Frame(
        root,
        bg=BG_COLOR
    )

    header.pack(
        fill="x",
        pady=(20, 10)
    )

    title = tk.Label(
        header,
        text="🛡 MESSAGEGUARD",
        font=("Arial", 32, "bold"),
        fg=ACCENT_COLOR,
        bg=BG_COLOR
    )

    title.pack()

    subtitle = tk.Label(
        header,
        text="Suspicious Message Detection System",
        font=("Arial", 17),
        fg=TEXT_COLOR,
        bg=BG_COLOR
    )

    subtitle.pack(
        pady=(5, 15)
    )

    # --------------------------------------------------------
    # Message input panel
    # --------------------------------------------------------

    input_panel = tk.Frame(
        root,
        bg=PANEL_COLOR
    )

    input_panel.pack(
        fill="x",
        padx=30,
        pady=10
    )

    input_title = tk.Label(
        input_panel,
        text="ENTER MESSAGE",
        font=("Arial", 18, "bold"),
        fg=ACCENT_COLOR,
        bg=PANEL_COLOR
    )

    input_title.pack(
        anchor="w",
        padx=20,
        pady=(15, 8)
    )

    message_input = tk.Text(
        input_panel,
        height=6,
        bg=INPUT_COLOR,
        fg="#111111",
        font=("Arial", 15),
        wrap="word",
        relief="solid",
        borderwidth=1
    )

    message_input.pack(
        fill="x",
        padx=20,
        pady=(0, 20)
    )

    # --------------------------------------------------------
    # Buttons
    # --------------------------------------------------------

    button_frame = tk.Frame(
        root,
        bg=BG_COLOR
    )

    button_frame.pack(
        pady=15
    )

    analyze_button = tk.Button(
        button_frame,
        text="🔍  ANALYZE MESSAGE",
        command=analyze,
        font=("Arial", 15, "bold"),
        bg=BUTTON_COLOR,
        fg=TEXT_COLOR,
        activebackground="#34566A",
        activeforeground=TEXT_COLOR,
        padx=35,
        pady=12,
        cursor="hand2"
    )

    analyze_button.pack(
        side="left",
        padx=10
    )

    clear_button = tk.Button(
        button_frame,
        text="🧹  CLEAR",
        command=clear_message,
        font=("Arial", 15, "bold"),
        bg=BUTTON_COLOR,
        fg=TEXT_COLOR,
        activebackground="#34566A",
        activeforeground=TEXT_COLOR,
        padx=30,
        pady=12,
        cursor="hand2"
    )

    clear_button.pack(
        side="left",
        padx=10
    )

    history_button = tk.Button(
        button_frame,
        text="📋  HISTORY",
        command=show_history,
        font=("Arial", 15, "bold"),
        bg=BUTTON_COLOR,
        fg=TEXT_COLOR,
        activebackground="#34566A",
        activeforeground=TEXT_COLOR,
        padx=30,
        pady=12,
        cursor="hand2"
    )

    history_button.pack(
        side="left",
        padx=10
    )

    # --------------------------------------------------------
    # Result panel
    # --------------------------------------------------------

    result_panel = tk.Frame(
        root,
        bg=PANEL_COLOR
    )

    result_panel.pack(
        fill="both",
        expand=True,
        padx=30,
        pady=(5, 20)
    )

    result_title = tk.Label(
        result_panel,
        text="ANALYSIS RESULT",
        font=("Arial", 18, "bold"),
        fg=ACCENT_COLOR,
        bg=PANEL_COLOR
    )

    result_title.pack(
        anchor="w",
        padx=20,
        pady=(15, 10)
    )

    # --------------------------------------------------------
    # Score
    # --------------------------------------------------------

    score_text = tk.StringVar(
        value="Risk Score: -- / 100"
    )

    score_label = tk.Label(
        result_panel,
        textvariable=score_text,
        font=("Arial", 22, "bold"),
        fg=TEXT_COLOR,
        bg=PANEL_COLOR
    )

    score_label.pack(
        anchor="w",
        padx=20
    )

    # --------------------------------------------------------
    # Risk
    # --------------------------------------------------------

    risk_text = tk.StringVar(
        value="Risk Level: --"
    )

    risk_label = tk.Label(
        result_panel,
        textvariable=risk_text,
        font=("Arial", 22, "bold"),
        fg=TEXT_COLOR,
        bg=PANEL_COLOR
    )

    risk_label.pack(
        anchor="w",
        padx=20,
        pady=(5, 10)
    )

    # --------------------------------------------------------
    # Risk meter
    # --------------------------------------------------------

    risk_meter = tk.Canvas(
        result_panel,
        height=25,
        bg=DARK_COLOR,
        highlightthickness=0
    )

    risk_meter.pack(
        fill="x",
        padx=20,
        pady=(0, 15)
    )

    risk_meter.create_rectangle(
        0,
        0,
        1000,
        25,
        fill=DARK_COLOR,
        outline=""
    )

    # --------------------------------------------------------
    # Categories
    # --------------------------------------------------------

    category_text = tk.StringVar(
        value="Categories: --"
    )

    category_label = tk.Label(
        result_panel,
        textvariable=category_text,
        font=("Arial", 14),
        fg=TEXT_COLOR,
        bg=PANEL_COLOR,
        anchor="w"
    )

    category_label.pack(
        fill="x",
        padx=20,
        pady=3
    )

    # --------------------------------------------------------
    # Statistics
    # --------------------------------------------------------

    stats_text = tk.StringVar(
        value="Statistics: --"
    )

    stats_label = tk.Label(
        result_panel,
        textvariable=stats_text,
        font=("Arial", 13),
        fg=SECONDARY_TEXT,
        bg=PANEL_COLOR,
        anchor="w"
    )

    stats_label.pack(
        fill="x",
        padx=20,
        pady=3
    )

    # --------------------------------------------------------
    # Detected patterns title
    # --------------------------------------------------------

    detected_title = tk.Label(
        result_panel,
        text="Detected Patterns",
        font=("Arial", 15, "bold"),
        fg=ACCENT_COLOR,
        bg=PANEL_COLOR
    )

    detected_title.pack(
        anchor="w",
        padx=20,
        pady=(12, 5)
    )

    # --------------------------------------------------------
    # Detected patterns output
    # --------------------------------------------------------

    patterns_output = tk.Text(
        result_panel,
        height=8,
        bg=DARK_COLOR,
        fg=TEXT_COLOR,
        font=("Arial", 12),
        wrap="word",
        relief="solid",
        borderwidth=1
    )

    patterns_output.pack(
        fill="x",
        padx=20
    )

    patterns_output.tag_config(
        "heading",
        foreground=ACCENT_COLOR,
        font=("Arial", 12, "bold")
    )

    # --------------------------------------------------------
    # Recommendation
    # --------------------------------------------------------

    recommendation_title = tk.Label(
        result_panel,
        text="Recommendation",
        font=("Arial", 15, "bold"),
        fg=ACCENT_COLOR,
        bg=PANEL_COLOR
    )

    recommendation_title.pack(
        anchor="w",
        padx=20,
        pady=(12, 5)
    )

    recommendation_output = tk.Label(
        result_panel,
        text="Enter a message and click Analyze.",
        font=("Arial", 12),
        fg=TEXT_COLOR,
        bg=DARK_COLOR,
        wraplength=1100,
        justify="left",
        anchor="w",
        padx=12,
        pady=10
    )

    recommendation_output.pack(
        fill="x",
        padx=20,
        pady=(0, 15)
    )

    # --------------------------------------------------------
    # Start application
    # --------------------------------------------------------

    root.mainloop()


# ============================================================
# COMPATIBILITY FUNCTION
# ============================================================

def run_app():
    """
    Alternative function name for main.py.
    """

    create_interface()


# ============================================================
# DIRECT EXECUTION
# ============================================================

if __name__ == "__main__":
    create_interface()