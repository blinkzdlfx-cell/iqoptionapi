# IQ Option API — Python Library

This repository contains a third-party Python client for communicating with IQ Option services. It exposes account, market-data, candle-streaming, instrument, and trading-related methods.

> **Important:** This is an unofficial client. It relies on IQ Option's private HTTP and WebSocket interfaces, which may change without notice. It is not an official IQ Option API and its availability or compatibility is not guaranteed.

## What this library provides

- Authentication and session management, including SMS-based two-factor authentication.
- Account information and balance-mode operations.
- Available instruments, assets, market schedules, and payout information.
- Historical candlestick retrieval and real-time candle streams.
- Trader sentiment and technical-indicator data.
- Position, order, and trading-history methods.
- Binary, digital, and other order-related methods exposed by the underlying client.

## Installation

Clone the repository and install its dependencies:

```bash
git clone https://github.com/blinkzdlfx-cell/iqoptionapi.git
cd iqoptionapi
python -m pip install -r requirements.txt
```

If a `requirements.txt` file is not present in your checkout, install the dependencies declared in `setup.py`.

## Configuration

Copy `.env.example` to `.env` and add your IQ Option credentials:

```dotenv
IQ_EMAIL=your_email@example.com
IQ_PASSWORD=your_password
```

Keep `.env` private. Never commit credentials, session cookies, or authentication tokens.

## Basic connection example

```python
from iqoptionapi.stable_api import IQ_Option

email = "your_email@example.com"
password = "your_password"

client = IQ_Option(email, password)
connected, reason = client.connect()

if connected:
    print("Connected.")
else:
    print(f"Connection failed: {reason}")
```

## Market-data example: historical candles

The client exposes historical candle retrieval. This example reads data only; it does not place an order.

```python
import time
from iqoptionapi.stable_api import IQ_Option

client = IQ_Option("your_email@example.com", "your_password")
connected, reason = client.connect()

if not connected:
    raise RuntimeError(f"Connection failed: {reason}")

candles = client.get_candles("EURUSD", 60, 100, time.time())

for candle in candles:
    print(candle)
```

## Main API areas

### 1. Connection and session

- `register(country_id=30, first_name="", last_name="")`: Attempts account registration through the exposed registration endpoint.
- `connect(sms_code=None)`: Connects and returns a success flag and a reason or error value.
- `connect_2fa(sms_code)`: Continues authentication using an SMS verification code.
- `check_connect()`: Checks the client's WebSocket connection state.
- `set_session(header, cookie)`: Sets custom HTTP headers and cookies.

### 2. Account information

- `get_balance()`: Reads the active account balance.
- `get_balance_mode()`: Reads the active account type, such as `REAL`, `PRACTICE`, or `TOURNAMENT`.
- `get_currency()`: Reads the account currency.
- `change_balance(Balance_MODE)`: Changes the active account type.
- `reset_practice_balance()`: Requests a practice-balance reset.

### 3. Assets and instruments

- `update_ACTIVES_OPCODE()`: Refreshes the asset-code mapping.
- `get_all_ACTIVES_OPCODE()`: Returns the known asset-code mapping.
- `get_instruments(type)`: Retrieves instruments for a supported category such as `crypto`, `forex`, or `cfd`.
- `get_name_by_activeId(activeId)`: Looks up an asset name by its ID.
- `get_all_open_time()`: Retrieves market availability information.

### 4. Historical and real-time market data

- `get_candles(ACTIVES, interval, count, endtime)`: Retrieves historical candles.
  - `ACTIVES`: Asset symbol.
  - `interval`: Candle duration in seconds (for example, `60` for one minute).
  - `count`: Number of candles requested.
  - `endtime`: End timestamp for the requested history.
- `start_candles_stream(ACTIVE, size, maxdict)`: Starts a real-time candle stream.
- `stop_candles_stream(ACTIVE, size)`: Stops a candle stream.
- `get_realtime_candles(ACTIVE, size)`: Reads candles currently held by the stream.

### 5. Sentiment and indicators

- `start_mood_stream(active)` / `stop_mood_stream(active)`: Subscribe to or stop trader-sentiment updates.
- `get_traders_mood(active)`: Reads the available sentiment value.
- `get_technical_indicators(active)`: Retrieves technical-indicator data exposed by the service.

### 6. Trading and position methods

The library also exposes order placement, order cancellation, position closing, payout, and trade-history methods. Examples include `buy`, `buy_digital_spot`, `buy_blitz`, `sell_option`, `check_win_v4`, and `get_position_history`.

These methods can place or manage trades. **Do not call them in a signal-only application.** A signal bot should consume market data and publish analysis; it should not submit orders.

## Signal-bot use case

For a signal-only system, the useful parts of this library are primarily:

1. Connecting to the data service.
2. Retrieving historical candles.
3. Subscribing to real-time candle updates.
4. Reading instrument availability and market schedules.
5. Passing normalized OHLCV data to a separate analysis and signal-generation module.

Keep signal generation separate from the IQ Option client. The signal module should produce a structured result such as asset, timeframe, direction, setup, entry reference, invalidation level, timestamp, and explanation. Sending a signal to Telegram or another channel should be a separate delivery component.

A signal is not a guarantee of future price movement. Validate strategies with historical data and forward testing before relying on them.

## Test script warning

`test_all_methods.py` is an API audit script, not a signal-bot example. It exercises account and trading methods and contains order-placement tests. It is designed to stop if the active account is not in `PRACTICE`, but it can still submit practice orders. Do not run it as part of a signal-only workflow.

## Security and compatibility notes

- This project is unofficial and depends on undocumented service interfaces.
- Protect credentials, cookies, and session tokens.
- Review the HTTP certificate-verification behavior before using the client in a sensitive environment.
- Some methods in the current implementation use polling loops and may wait indefinitely if a response never arrives.
- Verify compatibility against the current IQ Option service before building production workflows.

## License and attribution

This repository is distributed under the GNU General Public License v2.0. Preserve the original copyright and license notices when modifying or redistributing the code. See [LICENSE](LICENSE).
