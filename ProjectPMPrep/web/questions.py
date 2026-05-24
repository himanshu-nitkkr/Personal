QUESTIONS = [
    {
        "category": "Eval design",
        "text": (
            "You're the PM for Claude's coding assistant. You want to ship a new model "
            "checkpoint next week. Design the eval framework you'd use to decide go / no-go. "
            "Be specific about offline vs online, what you'd measure, and what would block launch."
        ),
    },
    {
        "category": "Hallucination strategy",
        "text": (
            "You launched a customer-support agent powered by GPT-4o for a mid-sized SaaS. "
            "Last week, it hallucinated a refund policy that doesn't exist, and a customer "
            "filed a $400 chargeback citing the bot's response. Walk me through how you'd "
            "diagnose and fix this, and what you'd ship by next quarter."
        ),
    },
    {
        "category": "Latency × cost tradeoffs",
        "text": (
            "Your AI-powered search feature gets 50M queries/day, currently served by "
            "GPT-4o-mini at p99 latency 2.5s. CFO wants 50% cost reduction by Q3 with no "
            "user-perceivable quality drop. How would you approach this? Pick a strategy "
            "and defend it."
        ),
    },
    {
        "category": "Agent UX",
        "text": (
            "You're the PM for an AI agent that books end-to-end travel (search flights, "
            "reserve, pay, add to calendar). What confirm-before-act surfaces, undo paths, "
            "and error recovery would you build? Where would you draw the line on the "
            "agent's authority?"
        ),
    },
    {
        "category": "Model selection (RAG vs fine-tune vs prompt)",
        "text": (
            "Your legal-tech startup wants to build a contract-review AI for M&A diligence. "
            "You have 50,000 anonymized contracts with attorney annotations. RAG, fine-tune, "
            "or pure prompt engineering? Pick one as your primary approach and defend it."
        ),
    },
    {
        "category": "Failure-mode debugging",
        "text": (
            "Your AI email-writing assistant has a 12% user complaint rate — users say "
            "outputs 'sound off' or 'not like me.' You can't reproduce it in internal "
            "testing. How do you debug this and what's the first thing you'd ship?"
        ),
    },
]
