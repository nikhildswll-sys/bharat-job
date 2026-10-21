/**
 * RozgarOne Live Sensex, Nifty & Indian Financial Market Feed
 * Auto-synced real-time index values.
 */

window.ROZGAR_MARKET = {
    "timestamp": "21 Oct 2026 | 03:50 PM IST",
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
            "name": "USD / INR",
            "price": "₹94.45",
            "change": "-0.32",
            "percent": "-0.34%",
            "is_up": false
        },
        {
            "name": "GOLD (24K/10g)",
            "price": "₹129,020",
            "change": "-250",
            "percent": "-0.19%",
            "is_up": false
        }
    ]
};

if (typeof module !== 'undefined' && module.exports) {
    module.exports = window.ROZGAR_MARKET;
}
