import pandas as pd
import sqlite3
import matplotlib.pyplot as plt
import seaborn as sns
from datetime import datetime
import os

# ============================
# Database Connection
# ============================
DB_FILE = "assistant_logs.db"
conn = sqlite3.connect(DB_FILE)

# Create folders if they don't exist
os.makedirs("charts", exist_ok=True)
os.makedirs("analytics", exist_ok=True)

# ============================
# Load Data
# ============================


def load_logs():
    df = pd.read_sql_query("SELECT * FROM command_logs", conn)
    df['timestamp'] = pd.to_datetime(df['timestamp'])
    return df


def load_reminders():
    df = pd.read_sql_query("SELECT * FROM reminders", conn)
    df['remind_time'] = pd.to_datetime(df['remind_time'])
    return df

# ============================
# Basic Analysis
# ============================


def basic_analysis(df):
    print("Total commands logged:", len(df))
    print("Unique commands:", df['command'].nunique())
    print("Most used commands:\n", df['command'].value_counts().head(5))

# ============================
# Commands Over Time
# ============================


def commands_over_time(df):
    df['date'] = df['timestamp'].dt.date
    daily_counts = df.groupby('date')['log_id'].count()

    plt.figure(figsize=(12, 5))
    sns.lineplot(x=daily_counts.index, y=daily_counts.values,
                 marker='o', color='#4285f4')
    plt.title("Commands Over Time", fontsize=16)
    plt.xlabel("Date")
    plt.ylabel("Number of Commands")
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.savefig("charts/commands_over_time.png", dpi=150)
    plt.close()

    # Save CSV for dashboard
    daily_counts.reset_index().rename(columns={'log_id': 'commands_count'}).to_csv(
        "analytics/commands_over_time.csv", index=False
    )

# ============================
# Top Users
# ============================


def top_users(df):
    top_users = df.groupby('user_id')['log_id'].count(
    ).sort_values(ascending=False).head(5)
    print("Top 5 Active Users:\n", top_users)

    plt.figure(figsize=(8, 5))
    sns.barplot(x=top_users.values, y=top_users.index, palette='viridis')
    plt.title("Top 5 Active Users", fontsize=16)
    plt.xlabel("Number of Commands")
    plt.ylabel("User ID")
    plt.tight_layout()
    plt.savefig("charts/top_users.png", dpi=150)
    plt.close()

    # Save CSV
    top_users.reset_index().rename(columns={'log_id': 'commands_count'}).to_csv(
        "analytics/top_users.csv", index=False
    )

# ============================
# Command Frequency Analysis
# ============================


def command_frequency(df):
    commands = df['command'].str.lower()
    words = pd.Series([word for cmd in commands.str.split() for word in cmd])
    top_words = words.value_counts().head(20)
    print("Top 20 words in commands:\n", top_words)

    plt.figure(figsize=(10, 5))
    sns.barplot(x=top_words.values, y=top_words.index, palette='Blues_r')
    plt.title("Top 20 Words in Commands", fontsize=16)
    plt.xlabel("Count")
    plt.ylabel("Word")
    plt.tight_layout()
    plt.savefig("charts/top_words.png", dpi=150)
    plt.close()

    # Save CSV
    top_words.reset_index().rename(columns={'index': 'word', 0: 'count'}).to_csv(
        "analytics/top_words.csv", index=False
    )

# ============================
# Reminder Analysis
# ============================


def reminder_analysis(rem_df):
    rem_df['hour'] = rem_df['remind_time'].dt.hour
    hourly_reminders = rem_df.groupby('hour')['reminder_id'].count()

    plt.figure(figsize=(10, 5))
    sns.barplot(x=hourly_reminders.index,
                y=hourly_reminders.values, palette='magma')
    plt.title("Reminders Distribution by Hour", fontsize=16)
    plt.xlabel("Hour of Day")
    plt.ylabel("Number of Reminders")
    plt.tight_layout()
    plt.savefig("charts/reminders_by_hour.png", dpi=150)
    plt.close()

    # Save CSV
    hourly_reminders.reset_index().rename(columns={'reminder_id': 'reminders_count'}).to_csv(
        "analytics/reminders_by_hour.csv", index=False
    )

# ============================
# ML-Ready Features
# ============================


def prepare_ml_features(df):
    df['hour'] = df['timestamp'].dt.hour
    features = df.groupby(['user_id', 'hour'])['log_id'].count().reset_index()
    features.rename(columns={'log_id': 'commands_count'}, inplace=True)
    print("ML-ready features preview:\n", features.head())
    features.to_csv("analytics/ml_features.csv", index=False)
    return features

# ============================
# Main Function
# ============================


def main():
    logs_df = load_logs()
    reminders_df = load_reminders()

    basic_analysis(logs_df)
    commands_over_time(logs_df)
    top_users(logs_df)
    command_frequency(logs_df)
    reminder_analysis(reminders_df)
    prepare_ml_features(logs_df)

    print("Analytics and ML features generated successfully!")


if __name__ == "__main__":
    main()
