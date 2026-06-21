# Nova Automata — AI Automation Agency

Your complete AI automation agency starter kit, built for Dubai businesses.

## What's Included

```
ai_agency/
├── index.html                    # Professional landing page (portfolio website)
├── demo/
│   ├── app.py                    # FastAPI chatbot backend
│   ├── requirements.txt          # Python dependencies
│   ├── .env.example             # API key configuration
│   └── static/
│       └── index.html            # WhatsApp-style chatbot UI (client demo)
└── sales-kit/
    ├── pricing.md                # Pricing tiers
    ├── proposal-template.md      # Client proposal template
    ├── outreach-strategy.md      # Find & close clients in Dubai
    ├── case-study-template.md    # Client success story template
    └── roi-calculator.html       # Interactive ROI calculator tool
```

## Quick Start

### 1. Portfolio Website
Open `index.html` in any browser — it's a fully self-contained landing page. No server needed.

### 2. Live Chatbot Demo (Show This to Clients)

```bash
cd ai_agency/demo

# Install dependencies
pip install -r requirements.txt

# Configure your AI provider
cp .env.example .env
# Edit .env with your API key

# Run the demo server
python app.py
```

Then open http://localhost:8000 to see the live chatbot demo.

You can use any AI provider:
- **OpenAI** — most reliable
- **Groq** — free, very fast (llama-3.3-70b or deepseek)
- **DeepSeek** — cheap, good quality
- **Claude** — best for Arabic

### 3. Sales Kit
All the documents you need are in `sales-kit/`:
- **pricing.md** — Clear pricing to show clients
- **proposal-template.md** — Professional proposal format
- **outreach-strategy.md** — Exactly how to find & close clients

## Your Pitch

> *"We build custom AI agents that automate your customer inquiries, lead qualification, and document processing — so your team can focus on what matters. English + Arabic. 2-week delivery. Free proof-of-concept."*

## First Clients — Go After These

| Industry | Pain Point | Your Solution |
|----------|-----------|---------------|
| Real estate | Hundreds of WhatsApp inquiries | Auto-qualify & respond 24/7 |
| E-commerce | Customer service overload | AI handles 80% of inquiries |
| Trading/logistics | Document processing | Auto-extract invoice data |
| SME services | Appointment management | Auto-booking bot |

## Pricing Summary

| Tier | Setup | Monthly | Best For |
|------|-------|---------|----------|
| Starter | $3,000 | $300 | Basic chatbot |
| Growth | $5,000 | $500 | Lead qualification + CRM |
| Enterprise | $8,000 | $800 | Full workflow automation |

## Next Steps

1. Put your API key in `demo/.env`
2. Open `index.html` in your browser — this is your portfolio
3. Run `python demo/app.py` — this is your live demo
4. Go through `sales-kit/outreach-strategy.md` and start contacting businesses
5. You're in business!

---

**Built for:** Umer Afroz — Dubai, UAE
**Contact:** +971502904419 | afraznainar101@gmail.com
