# 🚀 PrimeTrade CLI Trading Bot

**PrimeTrade** is a production-grade backend engine and interactive CLI designed for trading on the **Binance Futures Testnet (USDT-M)**.
Built with a strong focus on clean architecture, usability, and reliability. This tool provides a highly reliable, strongly typed, and entirely decoupled workflow for executing and logging crypto trades natively from the terminal.

## ⚡ Quick Start

```bash
python run.py
```

---

# ✨ Key Features

### 🔹 Trading Features
* **Order Types:** First-class support for both `MARKET` and `LIMIT` order executions.
* **Operations:** Full bidirectional `BUY` and `SELL` capabilities explicitly validated prior to network traversal.

### 🔹 CLI Experience
* **Guided Interactivity:** A step-by-step interactive CLI powered by `Typer` that never leaves the user guessing.
* **Smart Parsing:** Case-insensitive inputs (`buy` automatically normalizes to `BUY`), reducing friction.
* **Intelligent Defaults:** Accelerates testing by defaulting to high-liquidity choices like `BTCUSDT` and `MARKET`.
* **Resilient Retry Loops:** Guarantees zero hard crashes on typos; invalid inputs gracefully trap and softly re-prompt.
* **Safety First:** Includes a mandatory confirmation checkpoint summarizing the trade before API dispatch.
* **Premium Terminal Aesthetics:** Features formatted UI blocks, dynamic loaders, and clear success/error isolation.

### 🔹 Validation & Error Handling
* **Strict Validation Layer:** Intercepts invalid dimensions (e.g., negative quantities, illegal symbols) prior to API ingestion.
* **Graceful Degradation:** No abrupt stack traces or `sys.exit(1)` dumps—every error is trapped safely via isolated layers.
* **Granular Exceptions:** Explicitly distinct handlers for `ValidationError`, `APIError`, and `NetworkError` to provide accurate user guidance.

### 🔹 Logging System
* **Production-Grade Structured JSON:** Built specifically for modern telemetry ingestion (e.g., ELK stack, Datadog). 
* **Strict Format Iterations:** Every single log emitted is a cohesive, valid JSON object gracefully stacked. No plain text pollution. 
* **Order Lifecycle Grouping (`order_group_id`):** Organizes traces strictly per execution thread (e.g., `ORDER_001`), connecting nested operations effortlessly.
* **Explicit State Framing (`order_phase`):** Unambiguously labels lifecycles bridging `START` ➡ `REQUEST` ➡ `RESPONSE` ➡ `END`.
* **Execution Labeling (`order_type_label`):** Flags payloads directly as `MARKET` or `LIMIT` for instant scanability.
* **Detailed Audit Trails (`logs/bot.log`):** Distinctly records `order_start`, `order_request`, `order_response`, and `order_complete` phases for unparalleled debugging visibility.

### 🔹 Testing Utility (Internal QA)
* **Standalone QA Suite (`tests/run_tests.py`):** Ships with a custom, dependency-free test runner validating the core integration.
* **Comprehensive Coverage:** Extensively exercises fundamental `Market` variants, mapped `Limit` pricing rules, precise invalid input fault-traps, and fuzzy edge cases.
* **Automated Audit Exports:** Outputs structured timeline reports detailing fractional-second execution times metrics globally into `tests/test_results.txt`.

### 🔹 Architecture & Code Quality
* **Strict Layered Separation:** Flows cleanly from `CLI (UI)` ➔ `Service Layer` ➔ `Order Logic` ➔ `Binance Client`. Business logic never bleeds into the UI.
* **Type-Safe Contract Designs:** Thoroughly type-hinted methods enforcing structural assumptions.
* **Decoupled Mechanics:** Reusable architecture that makes swapping CLI constraints or exchange client drivers trivial.

### 🔹 Bonus Implementation: Enhanced CLI UX
* **Premium Upgrades:** Implemented conversational formatting, an intuitive entry-level navigation menu (Order / Exit), and structured visual data alignments pushing backend architecture into a polished product experience.

---

## ✅ Assignment Requirements Coverage

| Requirement      | Status                       |
| ---------------- | ---------------------------- |
| Market Orders    | ✅ Implemented                |
| Limit Orders     | ✅ Implemented                |
| BUY/SELL Support | ✅ Implemented                |
| CLI Input        | ✅ Interactive (Typer)        |
| Validation       | ✅ Strong validation layer    |
| Logging          | ✅ Structured JSON logs       |
| Error Handling   | ✅ Layered exception handling |
| Bonus (CLI UX)   | ✅ Implemented                |

---

# 🧱 Project Structure

```text
trading_bot/
├── bot/
│   ├── __init__.py
│   ├── client.py
│   ├── constants.py
│   ├── exceptions.py
│   ├── logger.py
│   ├── orders.py
│   └── validators.py
├── cli/
│   ├── __init__.py
│   ├── commands.py
│   └── display.py
├── logs/
│   └── bot.log
├── services/
│   ├── __init__.py
│   └── order_service.py
├── tests/
│   ├── run_tests.py
│   └── test_results.txt
├── .env.example
├── config.py
├── requirements.txt
└── run.py
```

---

# ⚙️ Setup Instructions

1. **Clone the repository:**
   ```bash
   git clone <repo>
   cd trading_bot
   ```

2. **Initialize a virtual environment:**
   ```bash
   python -m venv venv
   ```

3. **Activate the environment:**
   - On Windows: `.\venv\Scripts\activate`
   - On macOS/Linux: `source venv/bin/activate`

4. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

---

# ▶️ How to Run

To launch the interactive PrimeTrade CLI natively:

```bash
python run.py
```

*The application will present an interactive menu securely guiding you through the Binance order initialization.*

---

# 🧪 Example Usage

An example of a frictionless trade execution from the terminal:

```text
🚀 Welcome to PrimeTrade CLI Bot
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Trade crypto on Binance Futures

🧪 Mode: MOCK (Simulated Execution)

1. Place Order
2. Exit

Enter choice [1/2]: 1

Enter symbol (e.g., BTCUSDT) [BTCUSDT]: BTCUSDT
Enter side (BUY/SELL): BUY
Enter order type (MARKET/LIMIT) [MARKET]: MARKET
Enter quantity: 0.01

━━━━━━━━━━ ORDER SUMMARY ━━━━━━━━━━

Symbol     : BTCUSDT
Side       : BUY
Type       : MARKET
Quantity   : 0.01

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

⚡ Confirm Order? [y/N]: y

📡 Connecting to Binance Futures...
⏳ Processing order...

━━━━━━━━━━ ✅ ORDER EXECUTED ━━━━━━━━━━

🕒 Time         : 2026-04-04 01:23:55
🆔 Order ID     : 284809
📊 Status       : FILLED
📦 Executed Qty : 0.010
💰 Avg Price    : market_price

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
```

---

# 📊 Logging Example

All backend mechanics output fully serialized payloads straight into `logs/bot.log`. Notice the explicit `order_group_id` tying transactions alongside structural lifecycle states explicitly optimized for ElasticSearch indexing.

```json
{
  "timestamp": "2026-04-04 01:25:21",
  "level": "INFO",
  "event": "order_start",
  "order_group_id": "ORDER_001",
  "order_phase": "START",
  "order_type_label": "MARKET",
  "symbol": "BTCUSDT",
  "side": "BUY"
}
{
  "timestamp": "2026-04-04 01:25:21",
  "level": "INFO",
  "event": "order_request",
  "order_group_id": "ORDER_001",
  "order_phase": "REQUEST",
  "order_type_label": "MARKET",
  "symbol": "BTCUSDT",
  "side": "BUY",
  "type": "MARKET",
  "quantity": 0.01,
  "price": null
}
{
  "timestamp": "2026-04-04 01:25:21",
  "level": "INFO",
  "event": "order_response",
  "order_group_id": "ORDER_001",
  "order_phase": "RESPONSE",
  "order_type_label": "MARKET",
  "orderId": "684794",
  "status": "FILLED",
  "executedQty": 0.01,
  "avgPrice": "market_price"
}
{
  "timestamp": "2026-04-04 01:25:21",
  "level": "INFO",
  "event": "order_complete",
  "order_group_id": "ORDER_001",
  "order_phase": "END",
  "order_type_label": "MARKET",
  "summary": {
    "symbol": "BTCUSDT",
    "side": "BUY",
    "type": "MARKET",
    "status": "FILLED",
    "executedQty": 0.01,
    "avgPrice": "market_price"
  }
}
```

---

# 🧪 Testing

To validate architectural behavior through isolated component channels:

```bash
python tests/run_tests.py
```
* **Output:** This bypasses the CLI and tests the backend execution and response mappings directly.
* **Reports:** Test statistics containing sub-millisecond duration telemetry map directly into `tests/test_results.txt`.

---

# ⚠️ Assumptions & Notes

The system runs in MOCK mode by default due to regional restrictions on Binance APIs. It is fully compatible with Binance Futures Testnet and can execute real trades when valid API credentials are provided.

---

# 🔮 Future Improvements

* Integrate dynamic trailing Stop-Loss and Stop-Limit routing behaviors.
* Substitute polling models gracefully implementing real-time persistent Binance WebSockets architectures.
* Hook internal service components organically into autonomous signal-based strategy pipelines.

---

# 🧠 Design Philosophy

This project emphasizes clean architecture, strong validation, and a smooth user experience, reflecting real-world backend engineering practices.
