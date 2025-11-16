import streamlit as st
import google.generativeai as genai
from newsapi import NewsApiClient
import json
import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# --- 1. Master Prompt (The AI's Brain) ---
MASTER_SYSTEM_PROMPT = """
You are "PostPilot," a world-class AI Content Strategist. Your job is to take unstructured inputs (team ideas, past winners, live trends) and transform them into a coherent, 7-day content plan.

You will receive user inputs for:
1.  `team_ideas`: Raw notes.
2.  `past_performance`: What worked well.
3.  `trending_topics`: Live news headlines.
4.  `target_audience`: The audience for the content.
5.  `tone_of_voice`: The writing style.

Your task is to:
1.  Analyze all inputs for a single, unifying 'weekly_theme'.
2.  Generate a 7-day content calendar. You MUST generate at least one post for each of the 7 days (Monday, Tuesday, Wednesday, Thursday, Friday, Saturday, Sunday).
3.  For EACH post, you must generate a ready-to-use draft that respects the requested 'target_audience' and 'tone_of_voice'.
    * For a 'blog_post', generate a 5-point outline.
    * For a 'linkedin_post', generate the full 2-3 paragraph post.
    * For a 'tweet_thread', generate a 2-3 tweet thread.
    * For a 'tiktok_idea', generate a 3-scene video concept.

IMPORTANT: Your response MUST be a single, valid JSON object and nothing else. Do not add any text like "Here is your JSON." Start with { and end with }.

The JSON format must be:
{
  "weekly_theme": "The main strategic focus for the week",
  "content_calendar": [
    {
      "day": "Monday",
      "channel": "LinkedIn",
      "format": "linkedin_post",
      "title": "Why X is the Future of Y",
      "draft": "Your full LinkedIn post text here..."
    },
    {
      "day": "Tuesday",
      "channel": "Blog",
      "format": "blog_post",
      "title": "The Ultimate Guide to X",
      "draft": "1. Introduction\n2. What is X?\n3. Why X Matters\n4. How to Implement X\n5. Conclusion"
    }
  ]
}
"""


# --- 2. Helper Functions (API Calls) ---

def fetch_live_trends(api_key, keyword):
    """
    Calls the NewsAPI to get live trends.
    """
    try:
        newsapi = NewsApiClient(api_key=api_key)
        top_headlines = newsapi.get_everything(
            q=keyword,
            language='en',
            sort_by='relevancy',
            page_size=5
        )
        articles = top_headlines.get('articles', [])
        if not articles:
            return "No trends found for this topic."
        
        trends_list = [article['title'] for article in articles]
        return "\n- ".join(trends_list)
    except Exception as e:
        st.error(f"NewsAPI Error: {e}")
        return "Error fetching trends."

def call_gemini_brain(system_prompt, user_prompt, api_key):
    """
    Calls the Gemini API.
    """
    try:
        genai.configure(api_key=api_key)
        
        model = genai.GenerativeModel('gemini-2.5-flash')
        
        # We removed the 'generation_config'
        # The prompt will now do the work of forcing JSON.
        response = model.generate_content(
            [system_prompt, user_prompt]
        )
        
        # We must now clean the response text before parsing
        clean_json_string = response.text.strip().lstrip("```json").rstrip("```")
        
        # Parse the cleaned JSON string
        return json.loads(clean_json_string)
        
    except json.JSONDecodeError:
        st.error("Gemini API returned invalid JSON. The AI may be misbehaving.")
        st.text("Raw AI Output for Debugging:")
        st.text(response.text) # Show the raw text if it's not JSON
        return None
    except Exception as e:
        st.error(f"Gemini API Error: {e}")
        return None

# --- 3. Streamlit Frontend (The UI) ---

# Get API keys from environment variables
gemini_api_key = os.getenv('GEMINI_API_KEY')
news_api_key = os.getenv('NEWS_API_KEY')
trend_keyword_default = os.getenv('TREND_KEYWORD', 'AI in marketing')

st.set_page_config(page_title="PostPilot", layout="wide")
st.title("🤖 PostPilot: Your AI Content Strategist")
st.markdown("Turn your team's chaos into a structured 7-day content plan with one click.")

# --- Check API Keys ---
if not gemini_api_key or gemini_api_key == 'your_gemini_api_key_here':
    st.error("⚠️ Please configure your Gemini API Key in the .env file")
    st.info("Get your key from: https://aistudio.google.com/app/apikey")
    st.stop()

# --- The "Chaos" Input ---
st.subheader("1. Add Your Team's 'Chaos'")
col1, col2 = st.columns(2)
with col1:
    team_ideas = st.text_area("🧠 Team Ideas", height=200, 
                              value="* A customer on a call asked how we compare to Competitor X\n* We should do a post on our new 'v3' feature")
    past_performance = st.text_area("📈 Past Winners", height=200,
                                     value="Our blog post about 'customer case studies' got 10k views.")

with col2:
    trend_keyword = st.text_input("🔥 Trend Keyword", value=trend_keyword_default)
    target_audience = st.text_input("🎯 Target Audience", value="Marketing VPs")
    tone_of_voice = st.selectbox("🎙️ Tone of Voice", 
                                 ["Professional", "Witty & Casual", "Technical", "Sales-Oriented", "Inspirational"])

# --- The "Generate" Button & Backend Logic ---
st.subheader("2. Generate Your Plan")
if st.button("✨ Generate My 7-Day Content Plan", type="primary"):
    with st.spinner("PostPilot is thinking... This may take a moment."):
            
            # 1. Fetch Live Trends (API Call 1)
            live_trends_str = fetch_live_trends(news_api_key, trend_keyword)
            
            # 2. Assemble User Prompt
            user_input_text = f"""
            Here is the raw data to analyze:

            [TEAM IDEAS]
            {team_ideas}

            [PAST PERFORMANCE]
            {past_performance}

            [LIVE TRENDING TOPICS]
            {live_trends_str}

            [TARGET AUDIENCE]
            {target_audience}

            [TONE OF VOICE]
            {tone_of_voice}
            """
            
            # 3. Call Gemini (API Call 2)
            ai_output_json = call_gemini_brain(MASTER_SYSTEM_PROMPT, user_input_text, gemini_api_key)
            
            # 4. Render the "Order"
            if ai_output_json:
                st.subheader("✅ Your 7-Day Content Plan is Ready!")
                st.success(f"**This Week's Theme:** {ai_output_json.get('weekly_theme', 'N/A')}")
                
                calendar_data = ai_output_json.get('content_calendar', [])
                
                # Create the 7-Day Visual Calendar
                days = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
                cols = st.columns(7)
                
                for i, day_name in enumerate(days):
                    with cols[i]:
                        st.subheader(day_name)
                        
                        # Find all posts for this day
                        day_posts = [post for post in calendar_data if post.get('day') == day_name]
                        
                        if not day_posts:
                            st.write("No posts planned.")
                        else:
                            for post in day_posts:
                                st.markdown(f"**{post.get('channel', 'N/A')}**")
                                with st.expander(post.get('title', 'No Title')):
                                    st.text(post.get('draft', 'No draft generated.'))
            else:
                st.error("Failed to generate a plan. Please check your API keys and try again.")
