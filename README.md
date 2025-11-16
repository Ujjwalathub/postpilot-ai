# 🤖 PostPilot - AI Content Strategist

**Transform chaos into a structured 7-day content calendar with AI**

PostPilot is an AI-powered agent that takes messy, unstructured marketing ideas and transforms them into a clean, structured, actionable content calendar with ready-to-use drafts.

![PostPilot Demo](https://img.shields.io/badge/Status-Prototype-green) ![Python](https://img.shields.io/badge/Python-3.8+-blue) ![License](https://img.shields.io/badge/License-MIT-yellow)

---

## 🎯 What Does It Do?

### The Problem
Marketing teams have:
- Random ideas scattered across Slack, emails, and meetings
- Trending topics to respond to
- Past performance data to leverage
- **But no structured plan to act on**

### The Solution
PostPilot takes three simple inputs and outputs:
1. **Input**: Messy text about team ideas, trends, and past winners
2. **Process**: AI analyzes patterns and opportunities
3. **Output**: A complete 7-day content calendar with ready-to-publish drafts

---

## ✨ Features

- 🧠 **AI-Powered Strategy**: Uses Google Gemini to analyze inputs and create coherent content plans
- 📅 **7-Day Calendar**: Structured daily content with specific channels and formats
- 📝 **Ready-to-Use Drafts**: Every calendar item includes a complete draft (blog outline, LinkedIn post, tweet thread, etc.)
- 🔥 **Live Trends** (Optional): Integrates with NewsAPI to fetch real-time trending topics
- 📊 **Multiple Formats**: Supports blog posts, LinkedIn posts, tweets, video scripts, and more
- 💾 **Export**: Download your plan as JSON for use in other tools

---

## 🚀 Quick Start

### Prerequisites
- Python 3.8 or higher
- Google Gemini API Key ([Get one here](https://aistudio.google.com/app/apikey))
- (Optional) NewsAPI Key ([Get one here](https://newsapi.org/))

### Installation

#### Option 1: Using Virtual Environment (Recommended) ⭐

1. **Navigate to the project**
   ```powershell
   cd "e:\Gen AI\PostPilot"
   ```

2. **Run the launch script**
   ```powershell
   .\launch_venv.ps1
   ```
   
   That's it! The script will:
   - ✓ Create a virtual environment (if needed)
   - ✓ Install all dependencies automatically
   - ✓ Launch the app in your browser

#### Option 2: Manual Setup

1. **Navigate to the project**
   ```powershell
   cd "e:\Gen AI\PostPilot"
   ```

2. **Create virtual environment**
   ```powershell
   python -m venv venv
   ```

3. **Install dependencies**
   ```powershell
   venv\Scripts\pip.exe install -r requirements.txt
   ```

4. **Run the app**
   ```powershell
   venv\Scripts\python.exe -m streamlit run app.py
   ```

5. **Open in browser**
   - The app will automatically open at `http://localhost:8501`
   - If not, navigate to the URL shown in the terminal

### First Use

1. Enter your **Google Gemini API Key** in the sidebar
2. (Optional) Enter your **NewsAPI Key** for live trend fetching
3. Fill in the three text areas with your raw data:
   - **Team Ideas**: Random notes from meetings, Slack, etc.
   - **Trending Topics**: Current news or competitor activities
   - **Past Winners**: What content has performed well
4. Click **"Generate My 7-Day Content Plan"**
5. Get your structured calendar with ready-to-use drafts!

---

## 📖 How It Works

### The Magic: The "Master Prompt"

PostPilot's intelligence comes from a carefully crafted prompt that:
1. Defines the AI's role as a world-class content strategist
2. Specifies the exact inputs it will receive
3. Forces structured JSON output for easy parsing
4. Ensures each content item includes a ready-to-use draft

### The Architecture

```
User Input (Chaos)
    ↓
Streamlit UI
    ↓
Google Gemini API (with forced JSON output)
    ↓
Structured 7-Day Calendar (Order)
    ↓
Display with expandable drafts
```

### Tech Stack

| Component | Technology | Why? |
|-----------|-----------|------|
| **Frontend** | Streamlit | Fast Python-based UI, perfect for prototypes |
| **AI Engine** | Google Gemini 2.5 Pro | Advanced model, forced JSON output, high-quality responses |
| **Live Data** | NewsAPI | Real-time trending topics (optional) |
| **Language** | Python 3.8+ | Universal, easy to understand |

---

## 🛠️ Project Structure

```
PostPilot/
│
├── app.py                 # Main Streamlit application
├── requirements.txt       # Python dependencies
├── .gitignore            # Git ignore file
└── README.md             # This file
```

---

## 🎨 Customization

### Modify the Master Prompt

To change the AI's behavior, edit the `SYSTEM_PROMPT` variable in `app.py`:

```python
SYSTEM_PROMPT = """You are "PostPilot," a world-class AI Content Strategist...
[Your custom instructions here]
"""
```

### Change the Number of Days

Modify the prompt to request a different calendar length:
```python
# In the prompt, change:
"Generate a 7-day content calendar"
# To:
"Generate a 14-day content calendar"
```

### Add New Content Formats

Update the prompt to include new formats:
```python
"""
   * For a 'instagram_reel', generate a 30-second script with visual cues.
   * For a 'podcast_outline', generate a 20-minute episode structure.
"""
```

---

## 🎯 Use Cases

### 1. Marketing Teams
Turn weekly planning meetings into immediate action plans.

### 2. Solo Creators
Transform scattered ideas into a consistent content schedule.

### 3. Agency Workflow
Generate client content strategies in minutes, not hours.

### 4. Product Launches
Coordinate multi-channel campaigns with structured planning.

---

## 🔑 API Keys Setup

### Google Gemini API Key

1. Go to [Google AI Studio](https://aistudio.google.com/app/apikey)
2. Sign in with your Google account
3. Click "Create API Key"
4. Copy and paste into the PostPilot sidebar

**Free Tier Limits**: 60 requests per minute, more than enough for prototyping.

### NewsAPI Key (Optional)

1. Go to [NewsAPI.org](https://newsapi.org/)
2. Sign up for a free account
3. Get your API key from the dashboard
4. Paste into the PostPilot sidebar

**Free Tier Limits**: 100 requests per day.

---

## 🐛 Troubleshooting

### "Error configuring Gemini API"
- Check that your API key is correct
- Ensure you have internet connectivity
- Verify the API key hasn't expired

### "Could not fetch live trends"
- Verify your NewsAPI key is valid
- Check that you haven't exceeded free tier limits
- The app will fall back to manual inputs automatically

### "Error parsing AI response as JSON"
- This is rare but can happen if the AI doesn't follow instructions
- Check the debug output shown in the error message
- Try regenerating or simplifying your inputs

### The app won't start
```powershell
# Make sure all dependencies are installed
pip install -r requirements.txt

# Try running with verbose output
streamlit run app.py --logger.level=debug
```

---

## 📊 Sample Output

After clicking "Generate", you'll see:

```
✅ Your 7-Day Content Plan is Ready!

🎯 This Week's Theme
"Building Trust Through Transparency: A Week of Customer-Centric Content"

💡 Key Insights
The team is focused on competitor differentiation while trends show high interest 
in AI ethics. Past data indicates storytelling performs best.

📅 Your 7-Day Content Calendar

Monday
📺 LinkedIn
Format: linkedin_post

"Why Transparency Beats Features: Our V3 Launch Story"
💭 Start the week strong with a personal, authentic story about the v3 feature

[Click to see full draft]

Tuesday
📺 Blog
Format: blog_post

"The Ultimate Comparison Guide: Us vs. Competitor X"
💭 Address the customer question directly with a helpful, non-salesy guide

[Click to see full draft]

...
```

---

## 🚀 Next Steps / Roadmap

This is a prototype. Here's how to extend it:

### Phase 2: Persistence
- [ ] Add SQLite database to save generated plans
- [ ] User authentication for multi-user support
- [ ] Plan history and favorites

### Phase 3: Real Integrations
- [ ] Slack integration to pull real team messages
- [ ] Google Analytics integration for past performance data
- [ ] Direct publishing to LinkedIn/Twitter

### Phase 4: Advanced AI
- [ ] Multi-model support (OpenAI, Claude, etc.)
- [ ] A/B testing content variations
- [ ] Automatic performance tracking and learning

---

## 📝 License

MIT License - feel free to use this for your hackathon, portfolio, or production app!

---

## 🤝 Contributing

This is a prototype, but contributions are welcome!

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Submit a pull request

---

## 💡 Tips for Demo/Presentation

1. **Show the Transformation**: Open with the three messy text boxes, then show the clean output
2. **Use the Live Trends**: If presenting live, use NewsAPI to show real-time data
3. **Expand the Drafts**: Show that every item has a complete, usable draft
4. **Explain the Value**: "This turns 3 text boxes into 7 days of planned, drafted content in 30 seconds"
5. **Talk About the Prompt**: The "Master Prompt" is 90% of the magic - show how it works

---

## 📞 Questions?

This is a complete, working prototype built for learning and demonstration. 

**Key Insight**: The power is in the prompt, not the code. The `response_mime_type="application/json"` 
parameter is what makes this reliable and production-ready.

---

**Built with ❤️ using Streamlit, Google Gemini, and NewsAPI**
