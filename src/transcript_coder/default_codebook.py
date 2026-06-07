from __future__ import annotations

from transcript_coder.models import CodeDefinition


DEFAULT_CODEBOOK: tuple[CodeDefinition, ...] = (
    CodeDefinition(
        code="pain_point",
        description="A barrier, frustration, failure, blocker, or source of effort in the participant experience.",
        include_keywords=("hard", "difficult", "frustrating", "annoying", "confusing", "problem", "issue", "block", "stuck", "slow", "hate", "can't", "cannot", "struggle", "pain", "error", "bug"),
        theme="Pain points and barriers",
        code_type="descriptive",
    ),
    CodeDefinition(
        code="need_or_goal",
        description="A stated objective, desired outcome, job-to-be-done, or unmet need.",
        include_keywords=("need", "want", "goal", "trying to", "i wish", "would like", "looking for", "so that", "in order to", "important", "priority"),
        theme="Needs and goals",
        code_type="descriptive",
    ),
    CodeDefinition(
        code="workflow_or_behavior",
        description="A description of current process, sequence, habit, workaround, or observed behavior.",
        include_keywords=("usually", "first", "then", "after", "before", "every time", "workflow", "process", "step", "routine", "workaround", "copy", "paste", "switch"),
        theme="Current workflows and behaviors",
        code_type="descriptive",
    ),
    CodeDefinition(
        code="positive_signal",
        description="A positive reaction, value signal, delight moment, or evidence that something works well.",
        include_keywords=("easy", "helpful", "useful", "love", "like", "great", "good", "works", "clear", "fast", "simple", "valuable", "nice"),
        theme="Positive value signals",
        code_type="descriptive",
    ),
    CodeDefinition(
        code="trust_or_confidence",
        description="Comments about confidence, accuracy, reliability, credibility, privacy, risk, or trust.",
        include_keywords=("trust", "confidence", "accurate", "reliable", "privacy", "secure", "risk", "worried", "concern", "safe", "wrong", "verify", "proof"),
        theme="Trust, risk, and confidence",
        code_type="interpretive",
    ),
    CodeDefinition(
        code="collaboration_or_handoff",
        description="Mentions of collaboration, sharing, review, stakeholder alignment, or handoff needs.",
        include_keywords=("team", "share", "stakeholder", "collaborate", "handoff", "review", "approval", "manager", "designer", "engineer", "client", "together"),
        theme="Collaboration and handoff",
        code_type="descriptive",
    ),
    CodeDefinition(
        code="decision_criteria",
        description="Factors that shape choices, tradeoffs, priorities, evaluation, or purchase/use decisions.",
        include_keywords=("decide", "choice", "choose", "because", "depends", "tradeoff", "compare", "criteria", "prefer", "reason", "cost", "time"),
        theme="Decision criteria and tradeoffs",
        code_type="interpretive",
    ),
    CodeDefinition(
        code="opportunity",
        description="A product, service, or research opportunity implied by the participant data.",
        include_keywords=("could", "should", "opportunity", "improve", "better", "automate", "integrate", "remind", "recommend", "suggest", "template"),
        theme="Opportunities and recommendations",
        code_type="interpretive",
    ),
    CodeDefinition(
        code="emotion",
        description="A direct or implied emotional state, including anxiety, relief, excitement, overwhelm, or frustration.",
        include_keywords=("feel", "felt", "afraid", "petrified", "overwhelmed", "excited", "relieved", "nervous", "happy", "sad", "angry", "stress", "anxious"),
        theme="Emotional experience",
        code_type="interpretive",
    ),
    CodeDefinition(
        code="quote_worthy",
        description="A vivid, specific, or concise quote that may be useful in a research readout.",
        include_keywords=("i ", "my ", "we ", "our "),
        theme="Evidence and quotes",
        code_type="descriptive",
    ),
)
