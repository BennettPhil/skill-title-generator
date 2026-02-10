import sys
import json
import re
import random

text = sys.stdin.read().strip()
count = int(sys.argv[1]) if len(sys.argv) > 1 else 5
style = sys.argv[2] if len(sys.argv) > 2 else "mixed"
fmt = sys.argv[3] if len(sys.argv) > 3 else "text"

# Extract keywords from the input
stop_words = {
    "a", "an", "the", "is", "are", "was", "were", "be", "been", "being",
    "have", "has", "had", "do", "does", "did", "will", "would", "could",
    "should", "may", "might", "shall", "can", "need", "dare", "ought",
    "used", "to", "of", "in", "for", "on", "with", "at", "by", "from",
    "as", "into", "through", "during", "before", "after", "above", "below",
    "between", "out", "off", "over", "under", "again", "further", "then",
    "once", "here", "there", "when", "where", "why", "how", "all", "each",
    "every", "both", "few", "more", "most", "other", "some", "such", "no",
    "not", "only", "own", "same", "so", "than", "too", "very", "just",
    "because", "but", "and", "or", "if", "while", "about", "that", "this",
    "these", "those", "it", "its", "i", "me", "my", "we", "our", "you",
    "your", "he", "she", "they", "them", "what", "which", "who", "whom",
    "use", "using", "get", "getting", "make", "making", "like", "also",
    "given", "take", "go", "going", "come", "see", "know", "think",
    "thing", "things", "way", "ways", "really", "much", "many", "well",
    "even", "still", "already", "put", "give", "new", "old", "good",
    "great", "big", "small", "long", "right", "first", "last", "next",
}

words = re.findall(r"\b[a-zA-Z]{2,}\b", text.lower())
keywords = [w for w in words if w not in stop_words]

# Get unique keywords preserving order
seen = set()
unique_keywords = []
for kw in keywords:
    if kw not in seen:
        seen.add(kw)
        unique_keywords.append(kw)

# Extract the core topic (first 3-5 meaningful keywords)
topic_words = unique_keywords[:5]
topic = " ".join(topic_words).title() if topic_words else "This Topic"

# Short topic for compact titles
short_topic = " ".join(topic_words[:3]).title() if topic_words else "This"

# Detect if input looks like a full article vs short idea
is_long_form = len(words) > 50

# Title formula patterns by style
formulas = {
    "professional": [
        f"The Complete Guide to {topic}",
        f"Understanding {topic}: What You Need to Know",
        f"{short_topic}: A Practical Framework",
        f"Rethinking {short_topic} in {random.choice(['2026', 'Modern Practice', 'a New Context'])}",
        f"What {short_topic} Reveals About {random.choice(['the Industry', 'Best Practices', 'Our Approach'])}",
        f"The Case for {topic}",
        f"{short_topic}: Lessons from {random.choice(['the Field', 'Real Projects', 'Experience'])}",
        f"A Measured Take on {topic}",
        f"Why {short_topic} Deserves More Attention",
        f"{short_topic} and the Path Forward",
    ],
    "casual": [
        f"So You Want to Know About {topic}",
        f"Let's Talk About {short_topic}",
        f"Here's the Deal with {topic}",
        f"What I Learned About {short_topic} (The Hard Way)",
        f"{short_topic}? It's Not What You Think",
        f"The {short_topic} Rabbit Hole",
        f"Okay But Why Does {short_topic} Matter?",
        f"My Honest Take on {topic}",
        f"Everything I Wish I Knew About {short_topic}",
        f"The {short_topic} Story Nobody Tells",
    ],
    "provocative": [
        f"Why Most People Get {short_topic} Wrong",
        f"The Uncomfortable Truth About {topic}",
        f"{short_topic} Is Broken. Here's How to Fix It",
        f"Stop Doing {short_topic} Like It's {random.choice(['2010', 'the Stone Age', 'Yesterday'])}",
        f"The {short_topic} Myth That Refuses to Die",
        f"What Everyone Misses About {topic}",
        f"The Hidden Cost of Ignoring {short_topic}",
        f"We Need to Talk About {short_topic}",
        f"The {short_topic} Paradox Nobody Discusses",
        f"Why {short_topic} Will Change Everything",
    ],
    "how-to": [
        f"How to Master {topic} in {random.choice(['5 Steps', '10 Minutes', 'One Week'])}",
        f"A Step-by-Step Guide to {topic}",
        f"How to Get Started with {short_topic} (Even If You're a Beginner)",
        f"{random.choice(['7', '5', '10'])} Ways to Improve Your {short_topic}",
        f"The Beginner's Roadmap to {topic}",
        f"How {short_topic} Works (And How to Use It)",
        f"From Zero to {short_topic}: A Practical Walkthrough",
        f"How to Avoid the Most Common {short_topic} Mistakes",
        f"The Only {short_topic} Tutorial You'll Ever Need",
        f"How to Think About {short_topic} Like a Pro",
    ],
}

# Select patterns based on style
if style == "mixed":
    all_patterns = []
    for patterns in formulas.values():
        all_patterns.extend(patterns)
else:
    all_patterns = formulas.get(style, [])
    if not all_patterns:
        for patterns in formulas.values():
            all_patterns.extend(patterns)

# Generate titles
random.shuffle(all_patterns)
titles = all_patterns[:count]

# Output
if fmt == "json":
    result = []
    for title in titles:
        # Determine which style it came from
        detected_style = "mixed"
        for s, patterns in formulas.items():
            if title in patterns:
                detected_style = s
                break
        result.append({"title": title, "style": detected_style})
    print(json.dumps(result, indent=2))
else:
    for i, title in enumerate(titles, 1):
        print(f"{i}. {title}")
