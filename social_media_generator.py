# AI Social Media Content Generator
# Generates platform-optimized posts, captions, and hashtags using LLMs

import openai
import json
from datetime import datetime
from typing import Optional

openai.api_key = "YOUR_OPENAI_API_KEY"

# Platform character limits
PLATFORM_LIMITS = {
    "twitter": 280,
    "linkedin": 3000,
    "instagram": 2200,
    "facebook": 63206
}

# ============================================================
# 1. CONTENT GENERATOR
# ============================================================
def generate_content(topic: str, platform: str, tone: str = "professional",
                     include_hashtags: bool = True, include_emoji: bool = True) -> dict:
    """Generate platform-specific social media content."""
    char_limit = PLATFORM_LIMITS.get(platform, 500)
    hashtag_instruction = "Include 3-7 relevant hashtags." if include_hashtags else "Do not include hashtags."
    emoji_instruction = "Use appropriate emojis to boost engagement." if include_emoji else "No emojis."

    prompt = f"""Create a {tone} {platform} post about: {topic}
    
    Rules:
    - Max {char_limit} characters
    - {hashtag_instruction}
    - {emoji_instruction}
    - Optimize for {platform} audience and algorithm
    - Include a clear call to action
    
    Return JSON with keys: post_text, hashtags (list), character_count (int), cta (call to action text)"""

    response = openai.chat.completions.create(
        model="gpt-3.5-turbo",
        messages=[
            {"role": "system", "content": f"You are a social media expert specializing in {platform} content creation."},
            {"role": "user", "content": prompt}
        ],
        response_format={"type": "json_object"}
    )
    return json.loads(response.choices[0].message.content)


# ============================================================
# 2. BULK CONTENT CALENDAR GENERATOR
# ============================================================
def generate_content_calendar(topics: list, platforms: list, days: int = 7) -> dict:
    """Generate a week-long social media content calendar."""
    calendar = {}
    for i, topic in enumerate(topics[:days]):
        date_key = f"Day {i+1}"
        calendar[date_key] = {}
        for platform in platforms:
            calendar[date_key][platform] = {
                "topic": topic,
                "status": "pending"  # Would be replaced with actual generation
            }
    return calendar


# ============================================================
# DEMO OUTPUT (Simulated)
# ============================================================
if __name__ == "__main__":
    print("AI SOCIAL MEDIA CONTENT GENERATOR")
    print("=" * 60)
    print(f"Generated At: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")

    # Simulated outputs for different platforms and topics
    DEMO_OUTPUTS = [
        {
            "topic": "AI automation in software development",
            "platform": "LinkedIn",
            "tone": "professional",
            "post": """AI is transforming how we build software in 2026.

Here's what I've observed after integrating AI automation into my workflow:

✔ Code review time reduced by 60%
✔ Bug detection improved by 40%
✔ Documentation writes itself
✔ Test cases auto-generated from code

The developers who thrive won't be those who avoid AI - they'll be those who master it.

Are you leveraging AI in your development workflow? Share your experience below! 👇""",
            "hashtags": ["#AIAutomation", "#SoftwareDevelopment", "#MachineLearning", "#FutureOfWork", "#Python", "#TechInnovation"],
            "char_count": 487
        },
        {
            "topic": "Machine Learning project tips",
            "platform": "Twitter",
            "tone": "casual",
            "post": "🧠 ML tip of the day: Always split your data BEFORE any preprocessing. Leaking validation data into training = false confidence in your model. Simple mistake, huge impact on real-world performance. #MachineLearning #DataScience #MLTips",
            "hashtags": ["#MachineLearning", "#DataScience", "#MLTips"],
            "char_count": 239
        },
        {
            "topic": "Python coding tutorial",
            "platform": "Instagram",
            "tone": "educational",
            "post": "🐍 Python List Comprehensions - Write Cleaner Code! \n\nInstead of:\nresult = []\nfor x in range(10):\n    result.append(x**2)\n\nTry this:\nresult = [x**2 for x in range(10)]\n\nSame output, 3x cleaner! ✨\n\nSave this for your next project! What's your favorite Python trick? Comment below 👇",
            "hashtags": ["#Python", "#CodingTips", "#LearnToCode", "#Programming", "#PythonProgramming", "#100DaysOfCode", "#CodeLife"],
            "char_count": 318
        }
    ]

    for item in DEMO_OUTPUTS:
        print(f"{'='*60}")
        print(f"PLATFORM: {item['platform'].upper()} | TONE: {item['tone']}")
        print(f"TOPIC: {item['topic']}")
        print(f"CHAR COUNT: {item['char_count']}/{PLATFORM_LIMITS.get(item['platform'].lower(), 500)}")
        print(f"{'='*60}")
        print(f"\n[GENERATED POST]")
        print(item['post'])
        print(f"\n[HASHTAGS]")
        print(" ".join(item['hashtags']))
        print()

    print(f"{'='*60}")
    print(f"CONTENT CALENDAR PREVIEW (7 days)")
    topics = ["AI tools", "Python tips", "Career advice", "ML projects", "Open source", "Tech trends", "Interview prep"]
    for i, t in enumerate(topics, 1):
        print(f"  Day {i}: {t}")
    print(f"{'='*60}")
