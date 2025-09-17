# **Project Overview**

---

## Challenge 2: Data Science (Cryptocurrency) Assessment

Challenge Overview

Write a Python script(s) or Jupyter Notebook(s) that:

Fetches historical cryptocurrency data
Performs simple analysis
Output key insights/metrics

Task Description

Task One

Use a public blockchain API (e.g. Etherscan or Blockchain.com) to:

Query recent transactions of a crypto wallet address (of your choice)

Plot a simple graph:

    Nodes = Wallet addresses
    Edges = Transactions
    Focus on a small subset (e.g. 10–20 transactions) for clarity

(Bonus) Provide insights on the activity / detection of possible illicit activity

Task Two

Perform basic forensics analysis:

Select a crypto token of your choice where there is a time period (e.g. 7-day or 30-day) with possible unusual market activity / illicit activity (e.g. pump and dump) involved

Highlight movements that are potential red flags

Results can be in the form of:

Time series with highlighted anomalies (e.g. volume spikes) and/or;

Histograms of transaction sizes or times and/or;

Wallet-level heatmaps and/or;

Annotated charts with labels like “suspicious activity detected”

## **Installation Steps**

---
    pip install requests pandas matplotlib networkx

## **Example usage (i.e. show to run the code)**

---
Install required files based on installation steps shown above.

    1. Click on main.py and run

OR

    2. run py .\main.py on terminal

To run the code according to the wallet of choice, change the WALLET_ADDRESS in main.py.

Example output:

    === Bitcoin Wallet Transaction Analysis ===
    Total transactions analyzed: 15
    Transactions over 10 BTC: 6
    Potential suspicious activity detected in the following transactions:
    TX Hash: 9f4e60f7664e45c99010150af165ac69de50607fe937607fe38e960cbe0bfada | Value: 13.9447215 BTC
    TX Hash: ef4d0b8e1c390fa17e1d23f9958315c182ef994831c17e62deb58964d6a799fc | Value: 100.46095005 BTC
    TX Hash: 362dd97002753353b71dbc1c6d4dfd3d0b2ce5a0c06ecef2bc86895e9cb93097 | Value: 102.5971168 BTC
    TX Hash: 971db680317b02a0c091405fc10f72db332d9d2456f5eb1f66b6e1f9affa1e1b | Value: 101.47604222 BTC
    TX Hash: 9c162840482faf31ad98a0016ce140017035aa64c4f4571d55910723f75193d8 | Value: 103.2674106 BTC
    TX Hash: 6c97073a35844f8ae0dc44eba6608ccdcba12f2e6425c116bef8b52b888973a1 | Value: 102.49261552 BTC
    
    === Market Forensics Analysis ===
    Volume spikes detected: 0
    Price spikes detected: 1
    Price spike on 2025-08-22 15:02

The 2 images below are produced after running the code.
![myplot.png](myplot.png)
![myplot2.png](myplot2.png)

## **Documentation**

---
WALLET_ADDRESS: Target Bitcoin wallet address for analysis.

TX_LIMIT: Maximum number of transactions to analyze (for clarity and performance).

TOKEN_ID: CoinGecko token identifier (e.g., "bitcoin", "ethereum").

DAYS: Number of days of historical data to fetch.

VOLUME_SPIKE_THRESHOLD: Volume is flagged if it exceeds this multiplier of a rolling average.

PRICE_CHANGE_THRESHOLD: Fractional change in price used to flag anomalies (e.g., 0.03 = 3%).

### Functions

#### 1. fetch_btc_transactions(wallet_address, tx_limit=15)

##### Purpose:

Fetch recent Bitcoin transactions for a wallet using Blockchain.info public API.

**Inputs:**

`wallet_address` (str): Bitcoin wallet address.

`tx_limit` (int): Maximum number of transactions to fetch.

**Outputs:**

List of transactions (dictionaries) from Blockchain.info.

**Notes:**

Handles JSON decode errors. Returns empty list if request fails.

#### 2. plot_transaction_graph(transactions)

##### Purpose:

Visualize wallet interactions as a directed graph:

Nodes = wallet addresses

Edges = transactions

Edge weight = BTC amount transferred

**Inputs:**

`transactions` (list): List of transactions fetched from `fetch_btc_transactions`.

**Outputs:**

    Displays a matplotlib plot of the transaction graph.

**Implementation Notes:**

Multiple inputs/outputs per transaction are handled.

Node layout uses `spring_layout` for readability.

#### 3. analyze_wallet_activity(transactions)

##### Purpose:

Perform basic analysis to detect large transactions.

**Inputs:**

`transactions` (list): List of wallet transactions.

**Outputs:**

    Prints:
    
    Total transactions analyzed
    
    Number of transactions over 10 BTC
    
    Hash and value of potentially suspicious transactions

#### 4. fetch_historical_data(token_id, days)

##### Purpose:

Fetch historical price and volume data for a cryptocurrency from CoinGecko.

**Inputs:**

`token_id` (str): CoinGecko token ID (e.g., "`bitcoin`").

`days` (int): Number of days of historical data to fetch.

**Outputs:**

pandas DataFrame with columns:

`timestamp` (datetime)

`price` (USD)

`volume` (USD)

#### 5. detect_anomalies(df)

##### Purpose:

Detect anomalous market activity in historical data.

**Inputs:**

`df` (DataFrame): Output from `fetch_historical_data`.

**Outputs:**

DataFrame with additional columns:

`volume_avg`: rolling average of volume (5-day window)

`volume_spike`: boolean flag for volume spikes

`price_change`: percent change of price from previous period

`price_spike`: boolean flag for price spikes/drops

Logic:

Volume spike: `volume > VOLUME_SPIKE_THRESHOLD * rolling_average`

Price spike: `abs(price_change) > PRICE_CHANGE_THRESHOLD`

#### 6. plot_market_activity(df, token_name)

##### Purpose:

Visualize price and detected anomalies (volume & price spikes).

**Inputs:**

`df` (DataFrame): Output from `detect_anomalies`.

`token_name` (str): Name of the token for the chart title.

**Outputs:**

    Displays a matplotlib plot:
    
        Blue line = price
        
        Red dots = volume spikes
        
        Orange dots = price spikes/drops

#### Main Execution (__main__)

##### 1. Fetch and analyze wallet transactions:

Build transaction graph

Print suspicious transaction info

##### 2. Fetch and analyze market data:

Detect volume and price anomalies

Plot results

Print timestamps of detected spikes

## Results(Screenshots)

---
![result.png](result.png)
![myplot.png](myplot.png)
![myplot2.png](myplot2.png)
