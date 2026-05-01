QUESTIONS = [
    {
        "id": "q1",
        "topic": "Docker",
        "question": "What is the main advantage of multi-stage Docker builds?",
        "options": [
            "They allow containers to run multiple processes simultaneously.",
            "They produce smaller final images by copying only required artifacts from build stages.",
            "They automatically push images to Docker Hub on each build.",
            "They eliminate the need for a Dockerfile entirely.",
        ],
        "correct_index": 1,
        "feedback": (
            "Multi-stage builds let you use a heavy builder image (with compilers, etc.) "
            "and then copy only the compiled output into a minimal runtime image — "
            "dramatically reducing the final image size and attack surface."
        ),
    },
    {
        "id": "q2",
        "topic": "AI Agents",
        "question": 'In the ReAct pattern, what does "Act" refer to?',
        "options": [
            "Generating a final response to the user.",
            "Activating a new LLM model for the next step.",
            "Calling an external tool or taking an action in the environment.",
            "Summarizing previous conversation turns.",
        ],
        "correct_index": 2,
        "feedback": (
            "ReAct alternates between Reasoning (chain-of-thought) and Acting (calling tools "
            "like web search, code execution, or APIs). The observation from the action feeds "
            "back into the next reasoning step."
        ),
    },
    {
        "id": "q3",
        "topic": "MLOps",
        "question": "What problem does a Feature Store solve?",
        "options": [
            "Automatically selecting the best ML algorithm for a dataset.",
            "Storing trained model weights in a versioned registry.",
            "Eliminating training-serving skew by sharing feature definitions between offline training and online inference.",
            "Containerizing ML models for deployment.",
        ],
        "correct_index": 2,
        "feedback": (
            "Training-serving skew happens when features are computed differently during training vs. serving. "
            "A Feature Store centralizes feature logic so both pipelines use identical definitions — "
            "preventing silent accuracy degradation in production."
        ),
    },
    {
        "id": "q4",
        "topic": "Integration",
        "question": "Which combination best describes a production AI agent deployment?",
        "options": [
            "Docker container + orchestrated agent loop + MLOps monitoring for output quality.",
            "A single LLM API call wrapped in a try/except block.",
            "A Jupyter notebook scheduled with cron.",
            "A virtual machine running one model indefinitely without monitoring.",
        ],
        "correct_index": 0,
        "feedback": (
            "Production agents need: containerization (Docker) for reproducibility and scaling, "
            "an agentic loop with guardrails, and MLOps-style monitoring to detect output quality "
            "degradation over time."
        ),
    },
]

QUESTIONS_BY_ID = {q["id"]: q for q in QUESTIONS}
