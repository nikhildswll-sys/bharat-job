/**
 * RozgarOne Official Live Bharat Market & Currency Database
 * Auto-synced real-time data for Sensex, Nifty, Forex Currencies, Gold, and Stocks.
 */

window.ROZGAR_MARKET = {
    "timestamp": "21 Oct 2026 | 04:06 PM IST",
    "market_status": {
        "status": "CLOSED",
        "badge_color": "slate",
        "message": "Market Closed (Showing Closing Rates • Opens next session at 9:15 AM IST)"
    },
    "indices": [
        {
            "name": "BSE SENSEX",
            "price": "73,709.69",
            "change": "-143.21",
            "percent": "-0.19%",
            "is_up": false
        },
        {
            "name": "NIFTY 50",
            "price": "22,811.35",
            "change": "-77.60",
            "percent": "-0.34%",
            "is_up": false
        },
        {
            "name": "BANK NIFTY",
            "price": "54,976.90",
            "change": "-511.20",
            "percent": "-0.92%",
            "is_up": false
        },
        {
            "name": "NIFTY IT",
            "price": "32,422.50",
            "change": "+906.20",
            "percent": "+2.88%",
            "is_up": true
        },
        {
            "name": "BSE MIDCAP",
            "price": "42,150.80",
            "change": "-95.40",
            "percent": "-0.23%",
            "is_up": false
        }
    ],
    "currencies": [
        {
            "name": "US Dollar (USD)",
            "code": "USD",
            "symbol": "$",
            "rate": 94.45,
            "change": "-0.32",
            "percent": "-0.34%",
            "is_up": false
        },
        {
            "name": "Euro (EUR)",
            "code": "EUR",
            "symbol": "€",
            "rate": 106.06,
            "change": "-0.45",
            "percent": "-0.43%",
            "is_up": false
        },
        {
            "name": "British Pound (GBP)",
            "code": "GBP",
            "symbol": "£",
            "rate": 126.51,
            "change": "-0.27",
            "percent": "-0.21%",
            "is_up": false
        },
        {
            "name": "UAE Dirham (AED)",
            "code": "AED",
            "symbol": "د.إ",
            "rate": 25.67,
            "change": "-0.09",
            "percent": "-0.33%",
            "is_up": false
        },
        {
            "name": "Canadian Dollar (CAD)",
            "code": "CAD",
            "symbol": "C$",
            "rate": 67.23,
            "change": "-0.15",
            "percent": "-0.22%",
            "is_up": false
        },
        {
            "name": "Australian Dollar (AUD)",
            "code": "AUD",
            "symbol": "A$",
            "rate": 66.38,
            "change": "-0.00",
            "percent": "-0.00%",
            "is_up": false
        },
        {
            "name": "Singapore Dollar (SGD)",
            "code": "SGD",
            "symbol": "S$",
            "rate": 73.93,
            "change": "-0.27",
            "percent": "-0.36%",
            "is_up": false
        },
        {
            "name": "Saudi Riyal (SAR)",
            "code": "SAR",
            "symbol": "﷼",
            "rate": 25.19,
            "change": "-0.08",
            "percent": "-0.32%",
            "is_up": false
        },
        {
            "name": "Kuwaiti Dinar (KWD)",
            "code": "KWD",
            "symbol": "KD",
            "rate": 306.96,
            "change": "-1.05",
            "percent": "-0.34%",
            "is_up": false
        }
    ],
    "commodities": [
        {
            "name": "Gold 24K (Pure)",
            "unit": "10 Grams",
            "price": "₹144,480",
            "raw_price": 144480.0,
            "percent": "-0.13%",
            "is_up": false
        },
        {
            "name": "Gold 22K (Jewellery)",
            "unit": "10 Grams",
            "price": "₹132,340",
            "raw_price": 132340.0,
            "percent": "-0.13%",
            "is_up": false
        },
        {
            "name": "Silver (99.9% Fine)",
            "unit": "1 Kilogram",
            "price": "₹195,490",
            "raw_price": 195490.0,
            "percent": "-0.90%",
            "is_up": false
        },
        {
            "name": "Brent Crude Oil",
            "unit": "1 Barrel",
            "price": "$110.93 (₹10,477)",
            "raw_price": 110.93,
            "percent": "+1.97%",
            "is_up": true
        }
    ],
    "stocks": [
        {
            "name": "State Bank of India",
            "sector": "Banking / PSU",
            "price": "₹963.00",
            "change": "-10.70",
            "percent": "-1.10%",
            "is_up": false
        },
        {
            "name": "Reliance Industries",
            "sector": "Energy & Telecom",
            "price": "₹1,209.00",
            "change": "+7.00",
            "percent": "+0.58%",
            "is_up": true
        },
        {
            "name": "Tata Consultancy Services",
            "sector": "IT Services",
            "price": "₹2,529.00",
            "change": "+68.10",
            "percent": "+2.77%",
            "is_up": true
        },
        {
            "name": "HDFC Bank",
            "sector": "Banking / Finance",
            "price": "₹706.95",
            "change": "-5.05",
            "percent": "-0.71%",
            "is_up": false
        },
        {
            "name": "IRCTC (Indian Railway)",
            "sector": "Railway PSU",
            "price": "₹450.65",
            "change": "-4.95",
            "percent": "-1.09%",
            "is_up": false
        }
    ]
};

if (typeof module !== 'undefined' && module.exports) {
    module.exports = window.ROZGAR_MARKET;
}
