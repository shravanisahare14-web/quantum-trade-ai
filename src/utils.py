import os


# -----------------------------------
# CREATE PROJECT FOLDERS
# -----------------------------------

def create_folders():

    folders = [

        "data/raw",

        "data/processed",

        "outputs/charts",

        "outputs/exports",

        "outputs/reports"
    ]

    for folder in folders:

        os.makedirs(
            folder,
            exist_ok=True
        )


# -----------------------------------
# SAVE RAW DATA
# -----------------------------------

def save_raw_data(df, ticker):

    path = f"data/raw/{ticker}_raw.csv"

    df.to_csv(path)

    return path


# -----------------------------------
# SAVE PROCESSED DATA
# -----------------------------------

def save_processed_data(df, ticker):

    path = (
        f"data/processed/"
        f"{ticker}_processed.csv"
    )

    df.to_csv(path)

    return path


# -----------------------------------
# EXPORT ANALYSIS
# -----------------------------------

def export_analysis(df, ticker):

    path = (
        f"outputs/exports/"
        f"{ticker}_analysis.csv"
    )

    df.to_csv(path)

    return path


# -----------------------------------
# FORMAT PRICE
# -----------------------------------

def format_price(value):

    return f"${value:.2f}"


# -----------------------------------
# FORMAT PERCENTAGE
# -----------------------------------

def format_percentage(value):

    return f"{value:.2f}%"


# -----------------------------------
# FORMAT VOLUME
# -----------------------------------

def format_volume(value):

    if value >= 1_000_000:

        return (
            f"{value / 1_000_000:.2f}M"
        )

    elif value >= 1_000:

        return (
            f"{value / 1_000:.2f}K"
        )

    return str(value)