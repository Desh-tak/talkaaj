"""
Talkaaj website content.

Saara content yahin se aata hai. Aap apni khabrein/articles yahan aasani se
add ya edit kar sakte hain. Har article ek dict hai aur 'category' field uske
category ke `slug` se match hona chahiye (CATEGORIES me se).

Image ke liye 'image' field me URL ya /static/img/... path daal sakte hain.
Agar image na ho to ek placeholder apne aap dikh jayega.
"""

# Site-wide settings (header logo, footer text, social links)
SITE = {
    "name": "Talkaaj",
    "tagline": "ताज़ा हिंदी खबरों का विश्वसनीय स्रोत",
    "logo_text": "टॉक आज",
    "about": (
        "ताज़ा हिंदी खबरों का विश्वसनीय स्रोत — Talkaaj पर पढ़ें राष्ट्रीय, "
        "अंतर्राष्ट्रीय, राजनीति, खेल, मनोरंजन, व्यवसाय, शिक्षा और टेक्नोलॉजी से "
        "जुड़ी हर ज़रूरी अपडेट। हम देते हैं तेज़, सटीक और निष्पक्ष खबरें, वह भी "
        "सरल और स्पष्ट भाषा में, ताकि आप हमेशा अपडेटेड रहें।"
    ),
    "social": {
        "whatsapp": "https://www.whatsapp.com/",
        "facebook": "https://www.facebook.com/",
        "twitter": "https://x.com/",
        "instagram": "https://www.instagram.com/",
        "youtube": "https://www.youtube.com/",
        "telegram": "https://web.telegram.org/a/",
    },
}

# Top navigation (red bar). 'slug' category page se link hota hai.
CATEGORIES = [
    {"slug": "weather", "name": "मौसम"},
    {"slug": "politics", "name": "राजनीति"},
    {"slug": "sports", "name": "खेल"},
    {"slug": "entertainment", "name": "मनोरंजन"},
    {"slug": "international", "name": "अंतरराष्ट्रीय"},
    {"slug": "money", "name": "धन"},
    {"slug": "web-stories", "name": "वेब स्टोरी"},
]

# Secondary nav bar (gray strip). Sirf links/tags hain.
TOPICS = [
    "क्रिकेट", "ऑपरेशन सिंदूर", "स्पोर्ट्स", "बॉलीवुड", "जॉब - एजुकेशन",
    "बिजनेस", "लाइफस्टाइल", "देश", "विदेश", "राशिफल", "आध्यात्मिक", "अन्य",
]

# Static pages (footer Quick Links). 'body' me apna text daal dein.
PAGES = {
    "about-us": {
        "title": "About Us",
        "body": (
            "Talkaaj ek hindi news platform hai. (Yahan apna About Us content "
            "daalein.)"
        ),
    },
    "contact-us": {
        "title": "Contact Us",
        "body": "Email: info@talkaaj.com\n(Yahan apni contact details daalein.)",
    },
    "disclaimer": {
        "title": "Disclaimer",
        "body": "(Yahan apna Disclaimer content daalein.)",
    },
    "privacy-policy": {
        "title": "Privacy Policy",
        "body": "(Yahan apni Privacy Policy daalein.)",
    },
}


def _article(slug, title, category, author, date, excerpt, image="", body="",
             summary="", highlights=None, tags=None, author_bio=""):
    """Ek article banata hai.

    Extra (optional) fields jo single article page par dikhte hain:
      summary     -> title ke neeche bold intro paragraph
      highlights  -> "HIGHLIGHTS" box ke points (list of strings)
      tags        -> article ke neeche tags (list of strings)
      author_bio  -> author box me chhota intro
    body me aap subheadings bhi daal sakte hain:
      "## " se line shuru karein -> bada subheading (H2)
      "### " se line shuru karein -> chhota subheading (H3)
      baaki lines normal paragraph banti hain (khaali line se alag karein).
    """
    return {
        "slug": slug,
        "title": title,
        "category": category,
        "author": author,
        "date": date,
        "excerpt": excerpt,
        "image": image,
        "summary": summary,
        "highlights": highlights or [],
        "tags": tags or [],
        "author_bio": author_bio,
        "body": body or excerpt,
    }


def article_blocks(body):
    """Plain-text body ko HTML blocks me todta hai (## = h2, ### = h3, baaki p)."""
    blocks = []
    for raw in body.split("\n"):
        line = raw.strip()
        if not line:
            continue
        if line.startswith("### "):
            blocks.append({"tag": "h3", "text": line[4:].strip()})
        elif line.startswith("## "):
            blocks.append({"tag": "h2", "text": line[3:].strip()})
        else:
            blocks.append({"tag": "p", "text": line})
    return blocks


# ---------------------------------------------------------------------------
# ARTICLES — yahan apne articles add/edit karein.
# ---------------------------------------------------------------------------
ARTICLES = [
    _article(
        "sample-politics-1",
        "यहाँ अपनी राजनीति की हेडलाइन लिखें — यह एक सैंपल लेख है",
        "politics", "Suman Ghorui", "June 10, 2025",
        "यह एक सैंपल एक्सर्प्ट है। आप content.py फाइल में जाकर अपना असली कंटेंट डाल सकते हैं।",
        summary=(
            "यह टाइटल के नीचे दिखने वाला बोल्ड इंट्रो है। यहाँ खबर का सबसे ज़रूरी "
            "हिस्सा 1-2 लाइन में लिखें ताकि पाठक को तुरंत मुख्य बात समझ आ जाए।"
        ),
        highlights=[
            "यह पहला मुख्य बिंदु है",
            "दूसरा अहम बिंदु यहाँ लिखें",
            "तीसरा बिंदु — सबसे ज़रूरी जानकारी",
            "चौथा बिंदु (वैकल्पिक)",
        ],
        tags=["राजनीति", "देश", "सैंपल"],
        author_bio=(
            "Experienced content creator. यहाँ लेखक का छोटा परिचय आता है। "
            "content.py में author_bio बदलकर इसे अपडेट करें।"
        ),
        body=(
            "यह लेख का मुख्य भाग है। आप यहाँ जितने चाहें उतने पैराग्राफ लिख सकते हैं। "
            "हर पैराग्राफ को एक खाली लाइन से अलग करें।\n\n"
            "## यहाँ एक बड़ा सबहेडिंग आता है\n"
            "इस सबहेडिंग के नीचे का पैराग्राफ। आप '##' से बड़ा और '###' से छोटा "
            "सबहेडिंग बना सकते हैं — बिल्कुल असली न्यूज़ आर्टिकल की तरह।\n\n"
            "### यह एक छोटा सबहेडिंग है\n"
            "और यह उसके नीचे का टेक्स्ट। इस तरह आप पूरी खबर को व्यवस्थित ढंग से "
            "लिख सकते हैं।"
        ),
    ),
    _article(
        "sample-politics-2",
        "राजनीति की दूसरी बड़ी खबर यहाँ आएगी",
        "politics", "Talkaaj Desk", "June 10, 2025",
        "अपनी खबर का छोटा सारांश यहाँ लिखें ताकि कार्ड में अच्छा दिखे।",
    ),
    _article(
        "sample-politics-3",
        "तीसरी राजनीतिक हेडलाइन — सैंपल",
        "politics", "Talkaaj Desk", "June 10, 2025",
        "यह प्लेसहोल्डर टेक्स्ट है, इसे अपने कंटेंट से बदल दें।",
    ),
    _article(
        "sample-politics-4",
        "चौथी राजनीतिक हेडलाइन — सैंपल",
        "politics", "Talkaaj Desk", "June 10, 2025",
        "यह प्लेसहोल्डर टेक्स्ट है, इसे अपने कंटेंट से बदल दें।",
    ),
    _article(
        "sample-sports-1",
        "खेल जगत की बड़ी खबर — सैंपल हेडलाइन",
        "sports", "Talkaaj Desk", "June 10, 2025",
        "क्रिकेट, फुटबॉल या किसी भी खेल की खबर यहाँ डालें।",
    ),
    _article(
        "sample-sports-2",
        "मैच रिपोर्ट या खिलाड़ी की खबर — सैंपल",
        "sports", "Talkaaj Desk", "June 10, 2025",
        "अपनी खेल खबर का सारांश यहाँ लिखें।",
    ),
    _article(
        "sample-sports-3",
        "टूर्नामेंट अपडेट — सैंपल हेडलाइन",
        "sports", "Talkaaj Desk", "June 10, 2025",
        "यह प्लेसहोल्डर टेक्स्ट है।",
    ),
    _article(
        "sample-sports-4",
        "खेल की चौथी खबर — सैंपल",
        "sports", "Talkaaj Desk", "June 10, 2025",
        "यह प्लेसहोल्डर टेक्स्ट है।",
    ),
    _article(
        "sample-intl-1",
        "अंतरराष्ट्रीय खबर — सैंपल हेडलाइन",
        "international", "Talkaaj Desk", "June 10, 2025",
        "दुनिया भर की खबरें यहाँ डालें।",
    ),
    _article(
        "sample-intl-2",
        "विदेश से जुड़ी खबर — सैंपल",
        "international", "Talkaaj Desk", "June 10, 2025",
        "अपनी अंतरराष्ट्रीय खबर का सारांश यहाँ लिखें।",
    ),
    _article(
        "sample-intl-3",
        "ग्लोबल अपडेट — सैंपल हेडलाइन",
        "international", "Talkaaj Desk", "June 10, 2025",
        "यह प्लेसहोल्डर टेक्स्ट है।",
    ),
    _article(
        "sample-intl-4",
        "अंतरराष्ट्रीय की चौथी खबर — सैंपल",
        "international", "Talkaaj Desk", "June 10, 2025",
        "यह प्लेसहोल्डर टेक्स्ट है।",
    ),
    _article(
        "sample-ent-1",
        "मनोरंजन जगत की खबर — सैंपल हेडलाइन",
        "entertainment", "Talkaaj Desk", "June 10, 2025",
        "बॉलीवुड, टीवी या OTT की खबरें यहाँ डालें।",
    ),
    _article(
        "sample-ent-2",
        "फिल्म रिव्यू या सेलिब्रिटी खबर — सैंपल",
        "entertainment", "Talkaaj Desk", "June 10, 2025",
        "अपनी मनोरंजन खबर का सारांश यहाँ लिखें।",
    ),
    _article(
        "sample-ent-3",
        "मनोरंजन की तीसरी खबर — सैंपल",
        "entertainment", "Talkaaj Desk", "June 10, 2025",
        "यह प्लेसहोल्डर टेक्स्ट है।",
    ),
    _article(
        "sample-ent-4",
        "मनोरंजन की चौथी खबर — सैंपल",
        "entertainment", "Talkaaj Desk", "June 10, 2025",
        "यह प्लेसहोल्डर टेक्स्ट है।",
    ),
    _article(
        "sample-money-1",
        "बिजनेस और पैसों से जुड़ी खबर — सैंपल",
        "money", "Talkaaj Desk", "June 10, 2025",
        "शेयर बाजार, बैंक या बिजनेस की खबरें यहाँ डालें।",
    ),
    _article(
        "sample-money-2",
        "बाजार अपडेट — सैंपल हेडलाइन",
        "money", "Talkaaj Desk", "June 10, 2025",
        "अपनी बिजनेस खबर का सारांश यहाँ लिखें।",
    ),
    _article(
        "sample-weather-1",
        "मौसम का हाल — सैंपल हेडलाइन",
        "weather", "Talkaaj Desk", "June 10, 2025",
        "बारिश, गर्मी या ठंड की खबरें यहाँ डालें।",
    ),
    _article(
        "sample-weather-2",
        "मॉनसून अपडेट — सैंपल",
        "weather", "Talkaaj Desk", "June 10, 2025",
        "अपनी मौसम खबर का सारांश यहाँ लिखें।",
    ),
]


# ---- Helper functions (templates/app inhe use karte hain) ------------------

def category_by_slug(slug):
    for c in CATEGORIES:
        if c["slug"] == slug:
            return c
    return None


def category_name(slug):
    c = category_by_slug(slug)
    return c["name"] if c else slug


def articles_in(slug, limit=None):
    items = [a for a in ARTICLES if a["category"] == slug]
    return items[:limit] if limit else items


def article_by_slug(slug):
    for a in ARTICLES:
        if a["slug"] == slug:
            return a
    return None


def latest_articles(limit=11):
    return ARTICLES[:limit]
