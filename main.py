import requests
import networkx as nx
import matplotlib.pyplot as plt
import pandas as pd

# ===============================
# CONFIGURATION
# ===============================
WALLET_ADDRESS = "1Ay8vMC7R1UbyCCZRVULMV7iQpHSAbguJP"  # Bitcoin wallet(change here if necessary)
TX_LIMIT = 15  # Number of recent transactions to fetch
TOKEN_ID = "bitcoin"  # CoinGecko ID of the token for market analysis
DAYS = 30  # Time period in days for market analysis
VOLUME_SPIKE_THRESHOLD = 1.5  # Lowered threshold to detect more spikes
PRICE_CHANGE_THRESHOLD = 0.03  # 3% price change considered unusual


# ===============================
# TASK ONE: Fetch Wallet Transactions
# ===============================
def fetch_btc_transactions(wallet_address, tx_limit=15):
    url = f"https://blockchain.info/rawaddr/{wallet_address}"
    response = requests.get(url)
    try:
        data = response.json()
    except ValueError:
        print("Error: Response is not valid JSON")
        return []

    transactions = data.get("txs", [])[:tx_limit]
    return transactions


# ===============================
# TASK ONE: Build Transaction Graph
# ===============================
def plot_transaction_graph(transactions):
    G = nx.DiGraph()
    for tx in transactions:
        inputs = [i['prev_out']['addr'] for i in tx['inputs'] if 'prev_out' in i and 'addr' in i['prev_out']]
        outputs = [o['addr'] for o in tx['out'] if 'addr' in o]
        for sender in inputs:
            for receiver in outputs:
                value_btc = sum(o['value'] for o in tx['out'] if o.get('addr') == receiver) / 1e8
                G.add_edge(sender, receiver, weight=value_btc)
    plt.figure(figsize=(10, 8))
    pos = nx.spring_layout(G, k=0.5)
    nx.draw(G, pos, with_labels=True, node_color="skyblue", node_size=1500, font_size=8, arrows=True)
    labels = nx.get_edge_attributes(G, "weight")
    nx.draw_networkx_edge_labels(G, pos, edge_labels={k: f"{v:.4f} BTC" for k, v in labels.items()})
    plt.title("Bitcoin Wallet Transaction Graph")
    plt.show()


# ===============================
# TASK ONE: Basic Analysis
# ===============================
def analyze_wallet_activity(transactions):
    large_tx = []
    for tx in transactions:
        total_out = sum(o['value'] for o in tx['out']) / 1e8
        if total_out > 10:
            large_tx.append((tx['hash'], total_out))
    print(f"Total transactions analyzed: {len(transactions)}")
    print(f"Transactions over 10 BTC: {len(large_tx)}")
    if large_tx:
        print("Potential suspicious activity detected in the following transactions:")
        for h, val in large_tx:
            print(f"TX Hash: {h} | Value: {val} BTC")


# ===============================
# TASK TWO: Fetch Historical Market Data
# ===============================
def fetch_historical_data(token_id, days):
    url = f"https://api.coingecko.com/api/v3/coins/{token_id}/market_chart" # fetch market data using coingecko
    params = {"vs_currency": "usd", "days": days}
    response = requests.get(url, params=params)
    data = response.json()
    prices = pd.DataFrame(data["prices"], columns=["timestamp", "price"])
    prices["timestamp"] = pd.to_datetime(prices["timestamp"], unit="ms")
    volumes = pd.DataFrame(data["total_volumes"], columns=["timestamp", "volume"])
    volumes["timestamp"] = pd.to_datetime(volumes["timestamp"], unit="ms")
    df = pd.merge(prices, volumes, on="timestamp")
    return df


# ===============================
# TASK TWO: Detect Anomalies
# ===============================
def detect_anomalies(df):
    # Volume spikes
    df["volume_avg"] = df["volume"].rolling(window=5).mean()
    df["volume_spike"] = df["volume"] > VOLUME_SPIKE_THRESHOLD * df["volume_avg"]

    # Price jumps/drops
    df["price_change"] = df["price"].pct_change()
    df["price_spike"] = df["price_change"].abs() > PRICE_CHANGE_THRESHOLD

    return df


# ===============================
# TASK TWO: Plot Market Activity
# ===============================
def plot_market_activity(df, token_name):
    plt.figure(figsize=(12, 6))
    plt.plot(df["timestamp"], df["price"], label="Price (USD)", color="blue")

    # Highlight volume spikes
    volume_spikes = df[df["volume_spike"]]
    plt.scatter(volume_spikes["timestamp"], volume_spikes["price"], color="red", label="Volume Spike", s=50)

    # Highlight price spikes
    price_spikes = df[df["price_spike"]]
    plt.scatter(price_spikes["timestamp"], price_spikes["price"], color="orange", label="Price Spike", s=50)

    plt.xlabel("Date")
    plt.ylabel("Price (USD)")
    plt.title(f"{token_name.capitalize()} Price with Detected Anomalies")
    plt.legend()
    plt.show()


# ===============================
# MAIN
# ===============================
if __name__ == "__main__":
    print("=== Bitcoin Wallet Transaction Analysis ===")
    txs = fetch_btc_transactions(WALLET_ADDRESS, TX_LIMIT)
    if txs:
        plot_transaction_graph(txs)
        analyze_wallet_activity(txs)
    else:
        print("No transactions found or failed to fetch wallet data.")

    print("\n=== Market Forensics Analysis ===")
    df = fetch_historical_data(TOKEN_ID, DAYS)
    df = detect_anomalies(df)
    plot_market_activity(df, TOKEN_ID)

    # Print anomalies
    volume_spikes = df[df["volume_spike"]]
    price_spikes = df[df["price_spike"]]
    print(f"Volume spikes detected: {len(volume_spikes)}")
    for date in volume_spikes["timestamp"]:
        print(f"Volume spike on {date.strftime('%Y-%m-%d %H:%M')}")
    print(f"Price spikes detected: {len(price_spikes)}")
    for date in price_spikes["timestamp"]:
        print(f"Price spike on {date.strftime('%Y-%m-%d %H:%M')}")
