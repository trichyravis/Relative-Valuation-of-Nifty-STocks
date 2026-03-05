# ─────────────────────────────────────────────────────────────
#  nifty50_data.py  |  The Mountain Path – World of Finance
#  Prof. V. Ravichandran
# ─────────────────────────────────────────────────────────────

NIFTY50_STOCKS = {
    # Financials
    "HDFCBANK.NS":   {"name": "HDFC Bank",             "sector": "Financials",             "industry": "Private Banks"},
    "ICICIBANK.NS":  {"name": "ICICI Bank",             "sector": "Financials",             "industry": "Private Banks"},
    "KOTAKBANK.NS":  {"name": "Kotak Mahindra Bank",    "sector": "Financials",             "industry": "Private Banks"},
    "AXISBANK.NS":   {"name": "Axis Bank",              "sector": "Financials",             "industry": "Private Banks"},
    "SBIN.NS":       {"name": "State Bank of India",    "sector": "Financials",             "industry": "Public Banks"},
    "BAJFINANCE.NS": {"name": "Bajaj Finance",          "sector": "Financials",             "industry": "NBFCs"},
    "BAJAJFINSV.NS": {"name": "Bajaj Finserv",          "sector": "Financials",             "industry": "NBFCs"},
    "HDFCLIFE.NS":   {"name": "HDFC Life Insurance",    "sector": "Financials",             "industry": "Insurance"},
    "SBILIFE.NS":    {"name": "SBI Life Insurance",     "sector": "Financials",             "industry": "Insurance"},
    # Information Technology
    "TCS.NS":        {"name": "Tata Consultancy Svcs",  "sector": "Information Technology", "industry": "IT Services"},
    "INFY.NS":       {"name": "Infosys",                "sector": "Information Technology", "industry": "IT Services"},
    "WIPRO.NS":      {"name": "Wipro",                  "sector": "Information Technology", "industry": "IT Services"},
    "HCLTECH.NS":    {"name": "HCL Technologies",       "sector": "Information Technology", "industry": "IT Services"},
    "TECHM.NS":      {"name": "Tech Mahindra",          "sector": "Information Technology", "industry": "IT Services"},
    "LTIM.NS":       {"name": "LTIMindtree",            "sector": "Information Technology", "industry": "IT Services"},
    # Energy
    "RELIANCE.NS":   {"name": "Reliance Industries",    "sector": "Energy",                 "industry": "Oil & Gas Integrated"},
    "ONGC.NS":       {"name": "ONGC",                   "sector": "Energy",                 "industry": "Oil & Gas E&P"},
    "BPCL.NS":       {"name": "BPCL",                   "sector": "Energy",                 "industry": "Oil & Gas Refining"},
    "POWERGRID.NS":  {"name": "Power Grid Corp",        "sector": "Energy",                 "industry": "Power Utilities"},
    "NTPC.NS":       {"name": "NTPC",                   "sector": "Energy",                 "industry": "Power Generation"},
    # Consumer Staples
    "HINDUNILVR.NS": {"name": "Hindustan Unilever",     "sector": "Consumer Staples",       "industry": "Personal Products"},
    "NESTLEIND.NS":  {"name": "Nestle India",           "sector": "Consumer Staples",       "industry": "Packaged Foods"},
    "BRITANNIA.NS":  {"name": "Britannia Industries",   "sector": "Consumer Staples",       "industry": "Packaged Foods"},
    "ITC.NS":        {"name": "ITC Ltd",                "sector": "Consumer Staples",       "industry": "Tobacco & FMCG"},
    "TATACONSUM.NS": {"name": "Tata Consumer Products", "sector": "Consumer Staples",       "industry": "Beverages & Food"},
    # Consumer Discretionary
    "TITAN.NS":      {"name": "Titan Company",          "sector": "Consumer Discretionary", "industry": "Jewellery & Watches"},
    "MARUTI.NS":     {"name": "Maruti Suzuki",          "sector": "Consumer Discretionary", "industry": "Passenger Vehicles"},
    "M&M.NS":        {"name": "Mahindra & Mahindra",    "sector": "Consumer Discretionary", "industry": "Utility Vehicles"},
    "TATAMOTORS.NS": {"name": "Tata Motors",            "sector": "Consumer Discretionary", "industry": "Commercial Vehicles"},
    "HEROMOTOCO.NS": {"name": "Hero MotoCorp",          "sector": "Consumer Discretionary", "industry": "Two-Wheelers"},
    "EICHERMOT.NS":  {"name": "Eicher Motors",          "sector": "Consumer Discretionary", "industry": "Two-Wheelers"},
    # Healthcare
    "SUNPHARMA.NS":  {"name": "Sun Pharmaceutical",     "sector": "Healthcare",             "industry": "Pharmaceuticals"},
    "DRREDDY.NS":    {"name": "Dr. Reddy's Labs",       "sector": "Healthcare",             "industry": "Pharmaceuticals"},
    "CIPLA.NS":      {"name": "Cipla",                  "sector": "Healthcare",             "industry": "Pharmaceuticals"},
    "DIVISLAB.NS":   {"name": "Divi's Laboratories",    "sector": "Healthcare",             "industry": "Active Pharma Ingr."},
    "APOLLOHOSP.NS": {"name": "Apollo Hospitals",       "sector": "Healthcare",             "industry": "Hospital Services"},
    # Materials
    "TATASTEEL.NS":  {"name": "Tata Steel",             "sector": "Materials",              "industry": "Steel"},
    "JSWSTEEL.NS":   {"name": "JSW Steel",              "sector": "Materials",              "industry": "Steel"},
    "HINDALCO.NS":   {"name": "Hindalco Industries",    "sector": "Materials",              "industry": "Aluminium"},
    "ULTRACEMCO.NS": {"name": "UltraTech Cement",       "sector": "Materials",              "industry": "Cement"},
    "GRASIM.NS":     {"name": "Grasim Industries",      "sector": "Materials",              "industry": "Cement & VSF"},
    "COALINDIA.NS":  {"name": "Coal India",             "sector": "Materials",              "industry": "Coal Mining"},
    "ASIANPAINT.NS": {"name": "Asian Paints",           "sector": "Materials",              "industry": "Paints & Coatings"},
    # Industrials
    "LT.NS":         {"name": "Larsen & Toubro",        "sector": "Industrials",            "industry": "Engineering & Infra"},
    "ADANIPORTS.NS": {"name": "Adani Ports & SEZ",      "sector": "Industrials",            "industry": "Ports & Logistics"},
    "ADANIENT.NS":   {"name": "Adani Enterprises",      "sector": "Industrials",            "industry": "Diversified"},
    # Communication
    "BHARTIARTL.NS": {"name": "Bharti Airtel",          "sector": "Communication Services", "industry": "Telecom Services"},
    # Materials - Metals
    "VEDL.NS":       {"name": "Vedanta",                "sector": "Materials",              "industry": "Diversified Metals"},
}

SECTORS = sorted(set(v["sector"] for v in NIFTY50_STOCKS.values()))

MULTIPLES = {
    "P/E":       {"yf_key": "trailingPE",                   "label": "P/E Ratio",    "good_low": True,
                  "desc": "Price / Trailing 12M EPS — core earnings multiple."},
    "Fwd P/E":   {"yf_key": "forwardPE",                    "label": "Forward P/E",  "good_low": True,
                  "desc": "Price / Next-12M estimated EPS — forward-looking."},
    "P/B":       {"yf_key": "priceToBook",                  "label": "Price/Book",   "good_low": True,
                  "desc": "Price / Book Value per share — key for banks."},
    "EV/EBITDA": {"yf_key": "enterpriseToEbitda",           "label": "EV/EBITDA",    "good_low": True,
                  "desc": "Enterprise Value / EBITDA — capital-structure neutral."},
    "EV/Rev":    {"yf_key": "enterpriseToRevenue",          "label": "EV/Revenue",   "good_low": True,
                  "desc": "EV / Revenue — useful for loss-making companies."},
    "P/S":       {"yf_key": "priceToSalesTrailing12Months", "label": "Price/Sales",  "good_low": True,
                  "desc": "Market Cap / Annual Revenue — revenue multiple."},
    "Div Yield": {"yf_key": "dividendYield",                "label": "Div Yield %",  "good_low": False,
                  "desc": "Annual dividend / Price × 100 — higher = better income."},
    "PEG":       {"yf_key": "pegRatio",                     "label": "PEG Ratio",    "good_low": True,
                  "desc": "P/E / EPS Growth Rate — PEG < 1 = potentially undervalued."},
}

EXTRA_YF = {
    "currentPrice":          "Price",
    "marketCap":             "MCap_raw",
    "returnOnEquity":        "ROE",
    "returnOnAssets":        "ROA",
    "grossMargins":          "Gross Margin",
    "operatingMargins":      "Op Margin",
    "revenueGrowth":         "Rev Growth",
    "earningsGrowth":        "EPS Growth",
    "debtToEquity":          "D/E",
    "trailingEps":           "EPS",
    "bookValue":             "Book Val",
    "52WeekChange":          "52W Chg",
    "fiftyTwoWeekHigh":      "52W High",
    "fiftyTwoWeekLow":       "52W Low",
    "beta":                  "Beta",
}
