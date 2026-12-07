# Keyword theme tagger, final version (after tuning round 2). English + common Hinglish/Hindi words.
import re
THEMES = {
 'Delivery speed': r"\blate\b|delay|on time|in time|fast|quick|speed|slow delivery|\d+\s*(min|mins|minutes|hr|hrs|hour)|took .*(hour|min)|waited|waiting|instant|jaldi|der se|time pe|time pai|too long|takes long|more time|delivery time|long time|half hour|slow service|timing|after 10 pm",
 'Missing / wrong items': r"missing|missed|not (received|deliver)|never (received|deliver|arrived)|didn'?t (receive|get)|wrong (item|product|parcel)|wrong order|incomplete|partial|half (order|of the items)|received only|only \d+ .*deliver|marked (as )?delivered|showing delivered|shows delivered|nahi aaya|nhi aaya|nahi mil|nhi mil|gayab|gayb|stolen|stole|empty box|less (weight|quantity)|not matching|instead of|galat saman|galt (saman|product)|without (the )?(tap|item|product)|received \d+ items|haven'?t received|not dilever|not deliver|will not get to|messed up|not in listed",
 'Product quality': r"expir|rotten|spoil|stale|damag|broken|leak|melt|fresh|quality|defect|faulty|smell|fungus|crush|torn|dirty|old stock|used|fake|duplicate|not working|misleading|misquote|not exactly|bad product|bed product|worst product|kharab|खराब|sadi|bigdi|ganda|old product|not chil|cold nhi|fata|packaging|carry bag|cary bag|size is",
 'Pricing / charges': r"price|pric|cost|expensive|costly|charge|fee|fess|surge|handling|cheap|rate|mrp|discount|offer|coupon|cashback|cash back|1 ?rs|₹1|rupee|tax|tip\b|minimum|free delivery|extra money|membership|premium|priority|super saver|mehenga|mehnga|mahnga|sasta|paise zyada|paisa|promo|charging more|displayed amount",
 'Refunds': r"refund|return|replace|exchange|cancel|money back|take back|paise wapis|wapas|accept nahi",
 'Customer support': r"support|customer care|customer service|helpline|chat|agent|executive|bot\b|chatbot|email|mail|complain|resolution|resolve|no response|not respond|ticket|c care|cc\b|sunwai|koi jawab|response|no one listens|excuse|query|entertain|unresponsive|no reply|not responding|no one is responding|assistant|cce\b",
 'App bugs / payment': r"app (is )?not (working|opening|open)|doesn'?t open|not (even )?opening|not open|install|loading|crash|glitch|bug|login|log in|sign ?up|otp|payment|debit|deduct|amount (got )?cut|order (is |was )?not placed|didn'?t go through|order ni hua|upi|paytm|cod\b|cash on delivery|\bchange\b|wrong address|address (issue|problem)|(change|select|set) .*address|location|account (is )?(on hold|hold|block|flag|delet)|delete .*account|cart (reset|remov|empty)|automatically (remove|add)|refer|reffr|reffer|invoice|bill\b|talk ?back|screen|\bads?\b|advertis|commercial link|cash delivery|coins|address not|make my account|disappear",
 'Out of stock': r"out of stock|sold out|stocked out|unavailable|not available|weren'?t available|no stock|restock|available nahi|don'?t have (some|the|any) (item|product)|don'?t even have the products|more items|not visible",
 'Delivery partner behaviour': r"delivery (boy|guy|man|person|partner|agent|executive|worker)|rider|driver|rude|misbehav|behav|polite|courteous|attitude",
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
def sentiment(stars):
    return 'Negative' if stars <= 2 else ('Positive' if stars >= 4 else 'Mixed')
