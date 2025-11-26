import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Set visual style
sns.set_theme(style="whitegrid")

def load_and_process_data():
    # 1. Load Data
    print("Loading datasets...")
    try:
        df_sentiment = pd.read_csv('fear_greed_index.csv')
        df_trades = pd.read_csv('historical_data.csv')
    except FileNotFoundError as e:
        print(f"Error: {e}")
        print("Make sure 'fear_greed_index.csv' and 'historical_data.csv' are in the same folder.")
        return pd.DataFrame()

    # 2. Date Processing
    # Fear & Greed: Convert 'date' to datetime
    df_sentiment['date'] = pd.to_datetime(df_sentiment['date'])

    # Trades: Parse 'Timestamp IST' (format DD-MM-YYYY HH:MM)
    # We use dayfirst=True because the sample data is 02-12-2024
    df_trades['datetime'] = pd.to_datetime(df_trades['Timestamp IST'], dayfirst=True)
    df_trades['date'] = df_trades['datetime'].dt.floor('D') # Remove time to match sentiment

    # 3. Merge Datasets
    # Inner join to keep only trades that have matching sentiment data
    merged_df = pd.merge(df_trades, df_sentiment, on='date', how='inner')
    
    return merged_df

def analyze_performance(df):
    if df.empty:
        return pd.DataFrame()

    # Filter for closed trades (where PnL is realized, i.e., non-zero)
    closed_trades = df[df['Closed PnL'] != 0].copy()
    
    # Calculate 'Win' (1 if profit > 0, else 0)
    closed_trades['is_winner'] = closed_trades['Closed PnL'] > 0

    print(f"\nAnalyzing {len(closed_trades)} closed trades...")

    # Aggregation by Sentiment
    sentiment_stats = closed_trades.groupby('classification').agg({
        'Closed PnL': ['count', 'sum', 'mean'], # Volume, Total PnL, Efficiency
        'is_winner': 'mean',                     # Win Rate
        'Size USD': 'mean'                       # Avg Position Size (Proxy for Conviction)
    }).reset_index()

    # Flatten columns
    sentiment_stats.columns = ['Sentiment', 'Trade_Count', 'Total_PnL', 'Avg_PnL', 'Win_Rate', 'Avg_Position_Size']

    # Sort Logic: Custom sort by emotional intensity if possible, otherwise by PnL
    order = ['Extreme Fear', 'Fear', 'Neutral', 'Greed', 'Extreme Greed']
    # Filter only sentiments that exist in the data to avoid errors
    existing_order = [o for o in order if o in sentiment_stats['Sentiment'].values]
    
    sentiment_stats['Sentiment'] = pd.Categorical(sentiment_stats['Sentiment'], categories=existing_order, ordered=True)
    sentiment_stats = sentiment_stats.sort_values('Sentiment')

    print("\n--- Performance by Market Sentiment ---")
    print(sentiment_stats)

    return sentiment_stats

def plot_insights(stats):
    if stats.empty:
        print("No data to plot.")
        return

    plt.figure(figsize=(14, 6))

    # Plot 1: Win Rate vs Sentiment
    plt.subplot(1, 3, 1)
    # FIX: Added hue='Sentiment' and legend=False
    sns.barplot(data=stats, x='Sentiment', y='Win_Rate', hue='Sentiment', palette='Blues', legend=False)
    plt.title('Win Rate by Sentiment')
    plt.ylim(0, 1)
    plt.xticks(rotation=45)
    plt.ylabel('Win Rate (0-1)')

    # Plot 2: Average PnL per Trade (Efficiency)
    plt.subplot(1, 3, 2)
    # FIX: Added hue='Sentiment' and legend=False
    sns.barplot(data=stats, x='Sentiment', y='Avg_PnL', hue='Sentiment', palette='RdYlGn', legend=False)
    plt.title('Avg Profit per Trade ($)')
    plt.xticks(rotation=45)
    plt.ylabel('Avg PnL (USD)')

    # Plot 3: Conviction (Position Size)
    plt.subplot(1, 3, 3)
    # FIX: Added hue='Sentiment' and legend=False
    sns.barplot(data=stats, x='Sentiment', y='Avg_Position_Size', hue='Sentiment', palette='Purples', legend=False)
    plt.title('Avg Position Size (Conviction)')
    plt.xticks(rotation=45)
    plt.ylabel('Size (USD)')

    plt.tight_layout()
    plt.savefig('trader_behavior_insights.png')
    print("\nChart saved as 'trader_behavior_insights.png'")

if __name__ == "__main__":
    merged_data = load_and_process_data()
    insights = analyze_performance(merged_data)
    plot_insights(insights)