# The 20-day daily AI practice plan, one entry per day.
# "reading_link" left blank means: re-read/review your own notes from earlier days.

W1 = "Week 1: Talking to Models"
W2 = "Week 2: Building Agents"
W3 = "Week 3: Data & Evals"
W4 = "Week 4: Product Surfaces"

PLAN = [
    {
        "day": 1, "week": W1, "tool": "Claude",
        "steps": [
            "Open Claude and start a fresh chat.",
            'Write a system prompt for a "meeting-notes summarizer" persona: define tone, max length, and what to exclude.',
            "Run it against 3 sample transcripts (real ones, or any long text you have) and compare the three outputs.",
        ],
        "reading_title": "Anthropic's prompt engineering guide",
        "reading_link": "https://docs.claude.com/en/docs/build-with-claude/prompt-engineering/overview",
        "insight": "Output quality is a system-prompt/scaffolding problem as much as a model-capability problem — this is the lever you'll pull most as a PM reviewing AI features.",
    },
    {
        "day": 2, "week": W1, "tool": "ChatGPT",
        "steps": [
            "Open ChatGPT and write a rough one-paragraph feature brief.",
            "Ask it to draft a one-page PRD from that brief.",
            "Ask it to generate acceptance criteria from the PRD, and compare against what you'd have written.",
        ],
        "reading_title": "How AI is changing product management (Lenny's Newsletter)",
        "reading_link": "https://www.lennysnewsletter.com/",
        "insight": "Notice exactly where the draft is good enough to ship as-is and where it silently skips edge cases — that boundary is what you're paid to know as a PM.",
    },
    {
        "day": 3, "week": W1, "tool": "Perplexity",
        "steps": [
            "Pick a competitor and a recent feature they shipped.",
            "Research it in Perplexity using its cited search.",
            "Build a one-page comparison table, citing at least 3 sources.",
        ],
        "reading_title": "Article on retrieval-grounded LLMs and citation reliability",
        "reading_link": "https://www.perplexity.ai/hub",
        "insight": "Grounding cuts hallucination but doesn't guarantee correct citations — always spot-check at least one source before it goes in a doc.",
    },
    {
        "day": 4, "week": W1, "tool": "NotebookLM",
        "steps": [
            "Gather 3-5 source docs (e.g. this week's reading links, saved as text/PDF).",
            "Upload them to NotebookLM as a new notebook.",
            "Generate the audio overview, then ask it 3 specific questions only answerable from your sources.",
        ],
        "reading_title": "Google's NotebookLM overview",
        "reading_link": "https://notebooklm.google/",
        "insight": "This is what enterprise RAG feels like from the user's seat — the gap between this UX and a raw vector-DB query is most of the product work.",
    },
    {
        "day": 5, "week": W1, "tool": "Claude Projects / Custom GPTs",
        "steps": [
            'Pick one recurring task (e.g. "review a PRD draft").',
            "Write reusable instructions and attach 1-2 reference docs.",
            "Save it as a Claude Project or Custom GPT and run it on a real example.",
        ],
        "reading_title": "Insight Friday: this week's edition of Lenny's Newsletter",
        "reading_link": "https://www.lennysnewsletter.com/",
        "insight": 'Packaging a prompt + context into a reusable tool is literally what "harness" means at consumer scale — you just built a tiny one.',
    },
    {
        "day": 6, "week": W2, "tool": "Claude Code / Cursor",
        "steps": [
            "Open Claude Code or Cursor.",
            'Describe a tiny script you want (e.g. "summarize a CSV of survey responses").',
            "Let it write and run the code; check the output.",
        ],
        "reading_title": "Claude Agent SDK / Claude Code overview docs",
        "reading_link": "https://code.claude.com/docs/en/agent-sdk/overview",
        "insight": "Watch where it needs your approval vs. runs autonomously — that's the exact design decision you'll make for any AI feature you ship.",
    },
    {
        "day": 7, "week": W2, "tool": "Replit Agent or v0 by Vercel",
        "steps": [
            "Describe a feature idea in one sentence.",
            "Prompt v0 or Replit Agent to generate a simple UI mock or landing page.",
            "Give it one round of feedback and regenerate.",
        ],
        "reading_title": 'Article on "vibe coding" for product managers',
        "reading_link": "https://www.builder.io/blog/best-ai-tools-for-product-managers",
        "insight": "Prototyping cost has collapsed — reconsider when you actually need an engineer versus when a prompt gets you a testable prototype.",
    },
    {
        "day": 8, "week": W2, "tool": "n8n",
        "steps": [
            "Sign up for n8n (cloud free trial or self-host).",
            "Build one workflow: a trigger (RSS/email) -> an LLM node that summarizes -> a webhook or Slack post.",
            "Run it once and confirm the output.",
        ],
        "reading_title": "n8n vs Zapier vs Make comparison (2026)",
        "reading_link": "https://www.intuz.com/blog/make-vs-n8n-vs-zapier-detailed-comparison/",
        "insight": "Self-hosted/open-source automation gives the deepest agent control (memory, tool nodes) at near-zero marginal cost — know this option before recommending a paid platform.",
    },
    {
        "day": 9, "week": W2, "tool": "Zapier Agents (or Make's Maia)",
        "steps": [
            "Rebuild yesterday's workflow idea in Zapier Agents or Make.",
            "Compare setup time to n8n.",
            "Note the pricing model differences (task-based vs operation-based).",
        ],
        "reading_title": "Zapier vs Make vs n8n: where AI agents actually fit",
        "reading_link": "https://medium.com/@automation.labs/zapier-vs-make-vs-n8n-in-2026-where-ai-agents-actually-fit-1edbbeff85f3",
        "insight": 'Task-based and operation-based billing models change the real unit economics of an "automated" feature — always model cost per run, not just build time.',
    },
    {
        "day": 10, "week": W2, "tool": "Claude Agent SDK",
        "steps": [
            "Install the Claude Agent SDK (pip install claude-agent-sdk, or the TypeScript equivalent).",
            "Write a ~30-line script giving Claude one tool (web search or file read).",
            "Run it and read the trace of what it decided to do.",
        ],
        "reading_title": "Insight Friday: this week's edition of Lenny's Newsletter",
        "reading_link": "https://www.lennysnewsletter.com/",
        "insight": "This loop — observe, decide, act, check — is the actual mechanics behind every \"agent\" product you'll evaluate or spec as a PM.",
    },
    {
        "day": 11, "week": W3, "tool": "Chroma",
        "steps": [
            "Install Chroma locally (pip install chromadb).",
            "Embed 10-20 of your own notes into a collection.",
            "Query it with 2-3 questions and check what it retrieves.",
        ],
        "reading_title": "Chroma docs / intro to RAG",
        "reading_link": "https://docs.trychroma.com/",
        "insight": 'Feel the concrete difference between "the model knows this" and "the model was handed this" — that distinction is the crux of every RAG product decision.',
    },
    {
        "day": 12, "week": W3, "tool": "Pinecone or Weaviate",
        "steps": [
            "Sign up for a free Pinecone or Weaviate account.",
            "Repeat yesterday's mini-RAG with the managed DB.",
            "Compare setup time, cost, and (for Weaviate) hybrid search quality to Chroma.",
        ],
        "reading_title": "Vector database comparison guide (2026)",
        "reading_link": "https://www.datacamp.com/blog/the-top-5-vector-databases",
        "insight": "Build-vs-buy on the retrieval layer is a real tradeoff: ops burden and control (self-hosted) vs. speed and reliability (managed) — you'll be asked to make this call.",
    },
    {
        "day": 13, "week": W3, "tool": "Promptfoo or DeepEval",
        "steps": [
            "Install Promptfoo or DeepEval.",
            "Write 5-10 test cases for one of your Day 1 prompts, including one edge case.",
            "Run the suite and read the pass/fail report.",
        ],
        "reading_title": "AI evals for product managers: a beginner's guide (Amplitude)",
        "reading_link": "https://amplitude.com/blog/ai-evals-for-product-managers",
        "insight": "Evals are the PM's actual quality bar for AI features — the skill that separates a junior AI PM from a senior one is having a suite like this before shipping, not after.",
    },
    {
        "day": 14, "week": W3, "tool": "LangSmith or Braintrust",
        "steps": [
            "Sign up for LangSmith or Braintrust free tier.",
            "Instrument Day 10's agent script to send traces there.",
            "Inspect the trace: which tool was called, with what input, and why.",
        ],
        "reading_title": "Docs on tracing and evaluation platforms",
        "reading_link": "https://www.braintrust.dev/articles/best-ai-observability-tools-2026",
        "insight": '"It works on my prompt" isn\'t shippable without a trace showing why it works — this is what you\'ll ask engineering for before every agent launch.',
    },
    {
        "day": 15, "week": W3, "tool": "Amplitude or Mixpanel (AI query)",
        "steps": [
            "Open a demo/sample project in Amplitude or Mixpanel (both offer demo data).",
            'Ask a natural-language question (e.g. "what\'s week-1 retention for new users?").',
            "Inspect the generated chart/query for accuracy.",
        ],
        "reading_title": "Insight Friday: this week's edition of Lenny's Newsletter",
        "reading_link": "https://www.lennysnewsletter.com/",
        "insight": "Natural-language analytics widens who can self-serve data — and widens where someone can misread a chart with total confidence. Plan for both.",
    },
    {
        "day": 16, "week": W4, "tool": "An image-gen tool (Midjourney or a free alternative)",
        "steps": [
            "Pick a fictional feature needing a visual.",
            "Generate 5 prompt variations in Midjourney (or a free alternative like Bing Image Creator).",
            "Refine one prompt based on what's wrong with the first batch.",
        ],
        "reading_title": "Overview of current image-gen tools for product work",
        "reading_link": "https://www.builder.io/blog/best-ai-tools-for-product-managers",
        "insight": "Evaluate speed, quality, cost, and usage-rights the same way you would any build-vs-buy call — generative visuals are a product surface now, not a novelty.",
    },
    {
        "day": 17, "week": W4, "tool": "ElevenLabs",
        "steps": [
            "Sign up for ElevenLabs free tier.",
            "Paste a short PRD summary as text-to-speech.",
            "Generate it with two different voices and compare latency/quality.",
        ],
        "reading_title": "ElevenLabs docs / voice AI product overview",
        "reading_link": "https://elevenlabs.io/",
        "insight": "Voice AI is now cheap enough to prototype onboarding or support flows in an afternoon — worth knowing before a vendor pitches it as a differentiator.",
    },
    {
        "day": 18, "week": W4, "tool": "Gamma",
        "steps": [
            "Write a rough bullet outline for a feature pitch.",
            "Generate a full deck in Gamma from the outline.",
            "Edit only the one slide you'd actually present live.",
        ],
        "reading_title": "Gamma product overview",
        "reading_link": "https://gamma.app/",
        "insight": "Notice where the AI-generated deck saves real time versus where it needs a firm editorial pass — the same split applies to most AI-drafted PM artifacts.",
    },
    {
        "day": 19, "week": W4, "tool": "An AI-moderated customer research tool",
        "steps": [
            "Sign up for a free trial of an AI-moderated research tool (or simulate one with a scripted mock interview using Claude).",
            "Run a small discovery exercise (3-5 questions) on a hypothetical user segment.",
            "Note where it's a genuine substitute for talking to users and where it isn't.",
        ],
        "reading_title": "Best AI tools for customer research (2026)",
        "reading_link": "https://getperspective.ai/blog/best-ai-tools-product-managers-2026-customer-research-stack-ranked",
        "insight": "AI-moderated research changes discovery speed and scale — decide for yourself where it's a genuine substitute for talking to users and where it isn't.",
    },
    {
        "day": 20, "week": W4, "tool": "Capstone: chain two tools",
        "steps": [
            "Pick 2 tools from the past 19 days.",
            "Chain them into one small end-to-end project (e.g. n8n + Claude Agent SDK, or Chroma + Promptfoo).",
            "Write a 3-sentence retro: what worked, what didn't, what you'd tell an engineer.",
        ],
        "reading_title": "Re-skim your own notes from days 1-19",
        "reading_link": "",
        "insight": "The real, durable skill is composing tools into a coherent product, not deep mastery of any single one. That's the AI PM job in one sentence.",
    },
]
