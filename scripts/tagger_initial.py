# Keyword theme tagger, first version. English + common Hinglish/Hindi words.
import re
THEMES = {
 'Delivery speed': r"\blate\b|delay|on time|in time|fast|quick|speed|slow|\d+\s*(min|mins|minutes|hr|hrs|hour)|took .*(hour|min)|waited|waiting|instant|jaldi|der se|time pe",
 'Missing / wrong items': r"missing|not (received|deliver)|never (received|deliver|arrived)|didn'?t (receive|get|deliver)|wrong (item|product|parcel)|wrong order|incomplete|partial|half (order|of the items)|received only|marked (as )?delivered|showing delivered|shows delivered|item(s)? (are |is )?missing|nahi aaya|nhi aaya|gayab|gayb|stolen|empty box|less (weight|quantity)",
 'Product quality': r"expir|rotten|spoil|stale|damag|broken|leak|melt|fresh|quality|defect|faulty|smell|fungus|crush|torn|dirty|old stock|used|fake product|not working|kharab|sadi|bigdi|ganda",
 'Pricing / charges': r"price|pric|cost|expensive|costly|charge|fee|surge|handling|platform fee|delivery charg|cheap|rate|mrp|discount|offer|coupon|cashback|cash back|1 ?rs|₹1|rupee|tax|tip|mehenga|sasta|paise zyada",
 'Refunds': r"refund|return|replace|exchange|cancel|money back|paise wapis|wapas",
 'Customer support': r"support|customer care|customer service|helpline|chat|agent|executive|bot\b|chatbot|email|mail|complain|resolution|resolve|no response|not respond|ticket|c care|cc\b|sunwai|koi jawab|response",
 'App bugs / payment': r"app (is )?not (working|opening)|crash|glitch|bug|login|log in|sign ?up|otp|payment (fail|issue)|upi|paytm|cod\b|cash on delivery|change for|keep change|address|location (is )?wrong|account|cart|slow app|lag|update|not loading|ads?\b|advertis",
 'Out of stock': r"out of stock|sold out|unavailable|not available (items?|products?)|no stock|restock|items are not available|available nahi",
 'Delivery partner behaviour': r"delivery (boy|guy|man|person|partner|agent|executive)|rider|driver|rude|misbehav|behav|polite|courteous|attitude",
 'Praise': r"\bgood\b|great|excellent|amazing|awesome|best|nice|love|superb|satisf|happy|thank|helpful|convenient|reliable|perfect|badhiya|accha|acha|achha",
}
NEG_PRAISE = re.compile(r"not good|no good|not great|not satisf|not happy|worst|bad|poor|pathetic|fraud|scam", re.I)
def tag(text, stars):
    t = str(text).lower(); out = []
    for th, pat in THEMES.items():
        if th == 'Praise':
            if stars >= 4 and re.search(pat, t) and not NEG_PRAISE.search(t): out.append(th)
        elif re.search(pat, t): out.append(th)
    return out or ['Other']
def sentiment(stars):  # baseline: star rating
    return 'Negative' if stars <= 2 else ('Positive' if stars >= 4 else 'Mixed')
