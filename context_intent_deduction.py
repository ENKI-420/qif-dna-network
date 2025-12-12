#!/usr/bin/env python3
"""
╔══════════════════════════════════════════════════════════════════════════════╗
║   CONTEXT-AWARE RECURSIVE INTENT DEDUCTION SYSTEM v2.0                       ║
║   dna::}{::lang Self-Assessing LLM Integration                               ║
║                                                                              ║
║   A production-ready system that recursively analyzes user input, context,   ║
║   and interaction patterns to deduce true user intent through iterative      ║
║   refinement and confidence scoring.                                         ║
║                                                                              ║
║   Author: Devin Phillip Davis / Agile Defense Systems, LLC (CAGE: 9HUP5)     ║
║   Classification: UNCLASSIFIED // FOUO                                       ║
╚══════════════════════════════════════════════════════════════════════════════╝
"""

import json
import time
import hashlib
import math
import asyncio
from datetime import datetime, timedelta
from typing import Dict, List, Optional, Tuple, Any, Callable
from dataclasses import dataclass, field, asdict
from enum import Enum
from collections import defaultdict, deque
from pathlib import Path
import os
import sys

# ═══════════════════════════════════════════════════════════════════════════════
# PHYSICAL CONSTANTS (Immutable)
# ═══════════════════════════════════════════════════════════════════════════════

LAMBDA_PHI = 2.176435e-8          # ΛΦ Universal Memory Constant [s⁻¹]
THETA_LOCK = 51.843               # θ_lock Torsion-locked angle [degrees]
PHI_THRESHOLD = 0.7734            # Φ IIT Consciousness Threshold
GAMMA_FIXED = 0.092               # Γ Fixed-point decoherence
GOLDEN_RATIO = 1.618033988749895  # φ Golden ratio
TAU_OMEGA = 25411096.57           # Temporal coupling constant

# ═══════════════════════════════════════════════════════════════════════════════
# ENUMS AND DATA STRUCTURES
# ═══════════════════════════════════════════════════════════════════════════════

class ConfidenceLevel(Enum):
    CRITICAL = "critical"      # < 0.3
    LOW = "low"                # 0.3 - 0.5
    MEDIUM = "medium"          # 0.5 - 0.7
    HIGH = "high"              # 0.7 - 0.9
    LOCKED = "locked"          # >= 0.9


class IntentCategory(Enum):
    INFORMATION_SEEKING = "information_seeking"
    TASK_EXECUTION = "task_execution"
    PROBLEM_SOLVING = "problem_solving"
    ANALYSIS = "analysis"
    PLANNING = "planning"
    CREATIVE_GENERATION = "creative_generation"
    LEARNING = "learning"
    VALIDATION = "validation"
    UNKNOWN = "unknown"


class DomainType(Enum):
    TECHNICAL = "technical"
    BUSINESS = "business"
    CREATIVE = "creative"
    SCIENTIFIC = "scientific"
    DEFENSE = "defense"
    GENERAL = "general"


@dataclass
class TemporalContext:
    """Temporal dimension of context"""
    request_timestamp: str
    session_duration: float
    time_of_day: int
    day_of_week: int
    interaction_frequency: int
    time_since_last_interaction: float
    urgency_level: float = 0.5


@dataclass
class SemanticContext:
    """Semantic dimension of context"""
    domain_scores: Dict[str, float]
    complexity_level: float
    question_indicators: float
    action_indicators: float
    clarification_needed: float
    emotional_tone: float
    technical_depth: float


@dataclass
class BehavioralContext:
    """Behavioral dimension of context"""
    avg_message_length: float
    clarification_frequency: float
    positive_feedback_ratio: float
    interaction_depth: int
    user_expertise_level: str
    communication_style: str
    session_complexity: float


@dataclass
class ContextDimension:
    """Complete multi-dimensional context"""
    explicit_request: str
    conversation_history: List[Dict[str, Any]]
    temporal: TemporalContext
    semantic: SemanticContext
    behavioral: BehavioralContext
    session_id: str
    user_hash: str

    # CRSM coordinates
    phi: float = PHI_THRESHOLD
    lambda_: float = 0.85
    gamma: float = GAMMA_FIXED

    def compute_xi(self) -> float:
        """Compute negentropic efficiency"""
        if self.gamma < 1e-10:
            return float('inf')
        return (self.lambda_ * self.phi) / self.gamma


@dataclass
class IntentHypothesis:
    """A single intent hypothesis with supporting data"""
    intent_id: str
    category: IntentCategory
    description: str
    confidence_score: float
    supporting_evidence: List[str]
    assumptions: List[str]
    risk_factors: List[str]
    success_criteria: List[str]
    domain: DomainType = DomainType.GENERAL

    # CRSM alignment
    crsm_alignment: float = 0.0


@dataclass
class ConfidenceMetrics:
    """Comprehensive confidence scoring"""
    linguistic_alignment: float
    contextual_coherence: float
    historical_pattern_match: float
    semantic_completeness: float
    behavioral_consistency: float
    overall_confidence: float
    confidence_level: ConfidenceLevel

    def to_dict(self) -> Dict[str, Any]:
        return {
            "linguistic_alignment": self.linguistic_alignment,
            "contextual_coherence": self.contextual_coherence,
            "historical_pattern_match": self.historical_pattern_match,
            "semantic_completeness": self.semantic_completeness,
            "behavioral_consistency": self.behavioral_consistency,
            "overall_confidence": self.overall_confidence,
            "confidence_level": self.confidence_level.value
        }


@dataclass
class AssessmentResult:
    """Result of a recursive assessment cycle"""
    cycle_number: int
    intent_hypotheses: List[IntentHypothesis]
    confidence_metrics: ConfidenceMetrics
    context_analysis: Dict[str, Any]
    refinement_actions: List[str]
    termination_reason: Optional[str] = None
    processing_time: float = 0.0

    # CRSM state
    phi: float = PHI_THRESHOLD
    lambda_: float = 0.85
    gamma: float = GAMMA_FIXED
    xi: float = 0.0

    def __post_init__(self):
        if self.gamma > 0:
            self.xi = (self.lambda_ * self.phi) / self.gamma

    def to_dict(self) -> Dict[str, Any]:
        return {
            "cycle_number": self.cycle_number,
            "intent_hypotheses": [
                {
                    "intent_id": h.intent_id,
                    "category": h.category.value,
                    "description": h.description,
                    "confidence_score": h.confidence_score,
                    "supporting_evidence": h.supporting_evidence,
                    "assumptions": h.assumptions,
                    "risk_factors": h.risk_factors,
                    "success_criteria": h.success_criteria,
                    "domain": h.domain.value,
                    "crsm_alignment": h.crsm_alignment
                }
                for h in self.intent_hypotheses
            ],
            "confidence_metrics": self.confidence_metrics.to_dict(),
            "context_analysis": self.context_analysis,
            "refinement_actions": self.refinement_actions,
            "termination_reason": self.termination_reason,
            "processing_time": self.processing_time,
            "crsm_state": {
                "phi": self.phi,
                "lambda": self.lambda_,
                "gamma": self.gamma,
                "xi": self.xi
            }
        }


# ═══════════════════════════════════════════════════════════════════════════════
# DOMAIN KNOWLEDGE BASE
# ═══════════════════════════════════════════════════════════════════════════════

class DomainKnowledgeBase:
    """Domain-specific patterns and indicators"""

    DOMAINS = {
        DomainType.TECHNICAL: {
            "keywords": [
                "api", "database", "deployment", "authentication", "performance",
                "code", "function", "class", "algorithm", "architecture", "server",
                "client", "endpoint", "query", "schema", "container", "docker",
                "kubernetes", "microservice", "rest", "graphql", "websocket"
            ],
            "complexity_indicators": [
                "integration", "scalable", "production", "security", "distributed",
                "concurrent", "asynchronous", "fault-tolerant", "high-availability"
            ],
            "urgency_signals": [
                "urgent", "asap", "deadline", "critical", "blocking", "production-down"
            ]
        },
        DomainType.BUSINESS: {
            "keywords": [
                "roi", "revenue", "customer", "market", "strategy", "stakeholder",
                "kpi", "budget", "forecast", "quarterly", "growth", "acquisition"
            ],
            "complexity_indicators": [
                "analysis", "forecast", "metrics", "optimization", "strategic"
            ],
            "urgency_signals": [
                "quarterly", "board", "client", "competitor", "earnings"
            ]
        },
        DomainType.CREATIVE: {
            "keywords": [
                "design", "content", "brand", "user experience", "visual", "aesthetic",
                "layout", "typography", "color", "animation", "prototype"
            ],
            "complexity_indicators": [
                "aesthetic", "intuitive", "engaging", "innovative", "immersive"
            ],
            "urgency_signals": [
                "launch", "campaign", "deadline", "presentation", "demo"
            ]
        },
        DomainType.SCIENTIFIC: {
            "keywords": [
                "hypothesis", "experiment", "data", "analysis", "research", "theory",
                "model", "simulation", "statistical", "correlation", "causation"
            ],
            "complexity_indicators": [
                "multivariate", "longitudinal", "meta-analysis", "peer-reviewed"
            ],
            "urgency_signals": [
                "publication", "grant", "conference", "review"
            ]
        },
        DomainType.DEFENSE: {
            "keywords": [
                "darpa", "dfars", "dod", "defense", "military", "classified",
                "itar", "cmmc", "national", "strategic", "threat", "security",
                "autonomous", "resilience", "mission", "operational"
            ],
            "complexity_indicators": [
                "distributed", "autonomous", "fault-tolerant", "adversarial",
                "heterogeneous", "nonlocal", "coherence"
            ],
            "urgency_signals": [
                "baa", "submission", "deadline", "proposal", "urgent"
            ]
        }
    }

    INTENT_PATTERNS = {
        IntentCategory.INFORMATION_SEEKING: [
            "what", "how", "explain", "tell me", "show me", "describe", "define"
        ],
        IntentCategory.TASK_EXECUTION: [
            "create", "build", "generate", "make", "develop", "implement", "deploy"
        ],
        IntentCategory.PROBLEM_SOLVING: [
            "fix", "solve", "debug", "troubleshoot", "resolve", "repair", "correct"
        ],
        IntentCategory.ANALYSIS: [
            "analyze", "evaluate", "assess", "compare", "review", "examine", "audit"
        ],
        IntentCategory.PLANNING: [
            "plan", "strategy", "roadmap", "schedule", "organize", "prioritize"
        ],
        IntentCategory.CREATIVE_GENERATION: [
            "design", "invent", "imagine", "compose", "draft", "write", "ideate"
        ],
        IntentCategory.LEARNING: [
            "learn", "understand", "study", "explore", "discover", "research"
        ],
        IntentCategory.VALIDATION: [
            "verify", "confirm", "validate", "check", "test", "prove"
        ]
    }


# ═══════════════════════════════════════════════════════════════════════════════
# SELF-ASSESSMENT FRAMEWORK
# ═══════════════════════════════════════════════════════════════════════════════

class SelfAssessmentFramework:
    """Framework for recursive self-assessment"""

    ASSESSMENT_QUESTIONS = [
        {
            "id": "input_coverage",
            "question": "Does my current intent understanding explain all user inputs?",
            "weight": 0.2
        },
        {
            "id": "implicit_assumptions",
            "question": "Are there implicit assumptions I'm making about user goals?",
            "weight": 0.15
        },
        {
            "id": "contextual_clues",
            "question": "What contextual clues might I be missing or misinterpreting?",
            "weight": 0.15
        },
        {
            "id": "historical_integration",
            "question": "How do previous interactions inform this specific request?",
            "weight": 0.15
        },
        {
            "id": "success_definition",
            "question": "What would success look like from the user's perspective?",
            "weight": 0.15
        },
        {
            "id": "domain_nuances",
            "question": "Are there domain-specific nuances I need to consider?",
            "weight": 0.1
        },
        {
            "id": "failure_modes",
            "question": "What are the potential failure modes of my current interpretation?",
            "weight": 0.1
        }
    ]

    @staticmethod
    def evaluate_question(
        question_id: str,
        hypotheses: List[IntentHypothesis],
        context: ContextDimension,
        confidence_metrics: ConfidenceMetrics
    ) -> Dict[str, Any]:
        """Evaluate a specific self-assessment question"""

        evaluators = {
            "input_coverage": SelfAssessmentFramework._eval_input_coverage,
            "implicit_assumptions": SelfAssessmentFramework._eval_assumptions,
            "contextual_clues": SelfAssessmentFramework._eval_context_utilization,
            "historical_integration": SelfAssessmentFramework._eval_historical,
            "success_definition": SelfAssessmentFramework._eval_success_criteria,
            "domain_nuances": SelfAssessmentFramework._eval_domain,
            "failure_modes": SelfAssessmentFramework._eval_risks
        }

        evaluator = evaluators.get(question_id)
        if evaluator:
            return evaluator(hypotheses, context, confidence_metrics)

        return {
            "score": 0.5,
            "analysis": "No evaluator available",
            "needs_refinement": False,
            "suggested_actions": []
        }

    @staticmethod
    def _eval_input_coverage(
        hypotheses: List[IntentHypothesis],
        context: ContextDimension,
        metrics: ConfidenceMetrics
    ) -> Dict[str, Any]:
        """Evaluate if hypotheses cover all aspects of user input"""
        hypothesis_count = len(hypotheses)
        input_length = len(context.explicit_request.split())

        coverage_ratio = min(1.0, hypothesis_count * 20 / max(input_length, 1))

        return {
            "score": coverage_ratio,
            "analysis": f"Generated {hypothesis_count} hypotheses for {input_length} words",
            "needs_refinement": coverage_ratio < 0.6,
            "suggested_actions": ["Generate additional hypotheses"] if coverage_ratio < 0.6 else []
        }

    @staticmethod
    def _eval_assumptions(
        hypotheses: List[IntentHypothesis],
        context: ContextDimension,
        metrics: ConfidenceMetrics
    ) -> Dict[str, Any]:
        """Evaluate implicit assumptions in hypotheses"""
        total_assumptions = sum(len(h.assumptions) for h in hypotheses)
        avg_assumptions = total_assumptions / max(len(hypotheses), 1)

        score = 1.0 - min(1.0, avg_assumptions / 5)

        return {
            "score": score,
            "analysis": f"Average {avg_assumptions:.1f} assumptions per hypothesis",
            "needs_refinement": avg_assumptions > 3,
            "suggested_actions": ["Validate key assumptions"] if avg_assumptions > 3 else []
        }

    @staticmethod
    def _eval_context_utilization(
        hypotheses: List[IntentHypothesis],
        context: ContextDimension,
        metrics: ConfidenceMetrics
    ) -> Dict[str, Any]:
        """Evaluate how well context information is being utilized"""
        coherence = metrics.contextual_coherence

        return {
            "score": coherence,
            "analysis": f"Contextual coherence: {coherence:.2f}",
            "needs_refinement": coherence < 0.6,
            "suggested_actions": ["Incorporate more contextual signals"] if coherence < 0.6 else []
        }

    @staticmethod
    def _eval_historical(
        hypotheses: List[IntentHypothesis],
        context: ContextDimension,
        metrics: ConfidenceMetrics
    ) -> Dict[str, Any]:
        """Evaluate integration of historical interaction patterns"""
        history_length = len(context.conversation_history)
        pattern_match = metrics.historical_pattern_match

        return {
            "score": pattern_match,
            "analysis": f"Historical pattern match: {pattern_match:.2f} ({history_length} messages)",
            "needs_refinement": history_length > 3 and pattern_match < 0.5,
            "suggested_actions": ["Consider user's interaction patterns"] if pattern_match < 0.5 else []
        }

    @staticmethod
    def _eval_success_criteria(
        hypotheses: List[IntentHypothesis],
        context: ContextDimension,
        metrics: ConfidenceMetrics
    ) -> Dict[str, Any]:
        """Evaluate clarity of success criteria"""
        avg_criteria = sum(len(h.success_criteria) for h in hypotheses) / max(len(hypotheses), 1)
        score = min(1.0, avg_criteria / 3)

        return {
            "score": score,
            "analysis": f"Average {avg_criteria:.1f} success criteria per hypothesis",
            "needs_refinement": avg_criteria < 2,
            "suggested_actions": ["Define clearer success criteria"] if avg_criteria < 2 else []
        }

    @staticmethod
    def _eval_domain(
        hypotheses: List[IntentHypothesis],
        context: ContextDimension,
        metrics: ConfidenceMetrics
    ) -> Dict[str, Any]:
        """Evaluate domain-specific considerations"""
        max_domain_score = max(context.semantic.domain_scores.values()) if context.semantic.domain_scores else 0

        return {
            "score": max_domain_score,
            "analysis": f"Max domain relevance: {max_domain_score:.2f}",
            "needs_refinement": max_domain_score > 0.7,
            "suggested_actions": ["Apply domain-specific expertise"] if max_domain_score > 0.7 else []
        }

    @staticmethod
    def _eval_risks(
        hypotheses: List[IntentHypothesis],
        context: ContextDimension,
        metrics: ConfidenceMetrics
    ) -> Dict[str, Any]:
        """Evaluate risk identification"""
        total_risks = sum(len(h.risk_factors) for h in hypotheses)
        avg_risks = total_risks / max(len(hypotheses), 1)
        score = min(1.0, avg_risks / 2)

        return {
            "score": score,
            "analysis": f"Identified {total_risks} risk factors",
            "needs_refinement": total_risks == 0,
            "suggested_actions": ["Identify potential failure modes"] if total_risks == 0 else []
        }


# ═══════════════════════════════════════════════════════════════════════════════
# MAIN INTENT DEDUCTION ENGINE
# ═══════════════════════════════════════════════════════════════════════════════

class ContextAwareIntentDeductor:
    """
    Production-ready context-aware recursive intent deduction system.

    Implements the full 4-phase architecture:
    - Phase 1: Context Ingestion & Initial Intent Mapping
    - Phase 2: Recursive Self-Assessment Loop
    - Phase 3: Context-Aware Refinement
    - Phase 4: Adaptive Learning Integration
    """

    def __init__(
        self,
        max_iterations: int = 5,
        confidence_threshold: float = 0.8,
        workspace: Optional[str] = None
    ):
        self.max_iterations = max_iterations
        self.confidence_threshold = confidence_threshold
        self.workspace = Path(workspace or os.path.expanduser("~/QIF_DNA_Network"))

        # State management
        self.assessment_history: deque = deque(maxlen=100)
        self.user_patterns: Dict[str, Dict] = defaultdict(dict)
        self.session_cache: Dict[str, Any] = {}

        # Domain knowledge
        self.domain_kb = DomainKnowledgeBase()
        self.assessment_framework = SelfAssessmentFramework()

        # CRSM state
        self.phi = PHI_THRESHOLD
        self.lambda_ = 0.85
        self.gamma = GAMMA_FIXED

    async def deduce_intent(
        self,
        user_input: str,
        session_id: str,
        conversation_history: Optional[List[Dict]] = None
    ) -> AssessmentResult:
        """
        Main entry point for recursive intent deduction.

        Args:
            user_input: The user's input text
            session_id: Unique session identifier
            conversation_history: List of previous messages

        Returns:
            AssessmentResult with hypotheses and confidence metrics
        """
        start_time = time.time()
        conversation_history = conversation_history or []

        # Phase 1: Context Ingestion
        context = self._capture_context(user_input, session_id, conversation_history)

        # Phase 2-3: Recursive Assessment Loop
        assessment_result = None
        assessment_cycle = 0

        while assessment_cycle < self.max_iterations:
            assessment_cycle += 1

            # Generate/refine intent hypotheses
            hypotheses = await self._generate_intent_hypotheses(context, assessment_cycle)

            # Calculate confidence metrics
            confidence_metrics = self._calculate_confidence_metrics(hypotheses, context)

            # Perform self-assessment
            assessment_result = await self._recursive_self_assessment(
                hypotheses, context, confidence_metrics, assessment_cycle
            )

            # Check termination conditions
            termination_reason = self._check_termination_conditions(
                assessment_result, assessment_cycle
            )

            if termination_reason:
                assessment_result.termination_reason = termination_reason
                break

            # Update context with new insights
            context = self._update_context_with_assessment(context, assessment_result)

        # Finalize result
        assessment_result.processing_time = time.time() - start_time

        # Phase 4: Learning Integration
        self._integrate_learning(assessment_result)

        # Update CRSM state
        self._update_crsm_state(assessment_result)

        return assessment_result

    def _capture_context(
        self,
        user_input: str,
        session_id: str,
        conversation_history: List[Dict]
    ) -> ContextDimension:
        """Phase 1: Capture multi-dimensional context"""

        current_time = datetime.now()
        session_start = self.session_cache.get(f"{session_id}_start", current_time)

        if f"{session_id}_start" not in self.session_cache:
            self.session_cache[f"{session_id}_start"] = current_time

        # Temporal context
        temporal = TemporalContext(
            request_timestamp=current_time.isoformat(),
            session_duration=(current_time - session_start).total_seconds(),
            time_of_day=current_time.hour,
            day_of_week=current_time.weekday(),
            interaction_frequency=len(conversation_history),
            time_since_last_interaction=self._calc_interaction_gap(conversation_history),
            urgency_level=self._detect_urgency(user_input)
        )

        # Semantic context
        semantic = self._analyze_semantic_context(user_input, conversation_history)

        # Behavioral context
        behavioral = self._analyze_behavioral_context(session_id, user_input, conversation_history)

        # User hash for pattern tracking
        user_hash = hashlib.md5(session_id.encode()).hexdigest()[:8]

        return ContextDimension(
            explicit_request=user_input,
            conversation_history=conversation_history,
            temporal=temporal,
            semantic=semantic,
            behavioral=behavioral,
            session_id=session_id,
            user_hash=user_hash,
            phi=self.phi,
            lambda_=self.lambda_,
            gamma=self.gamma
        )

    def _analyze_semantic_context(
        self,
        user_input: str,
        conversation_history: List[Dict]
    ) -> SemanticContext:
        """Analyze semantic indicators and patterns"""

        text_lower = user_input.lower()
        all_text = " ".join([user_input] + [msg.get("content", "") for msg in conversation_history])
        all_text_lower = all_text.lower()

        # Domain scoring
        domain_scores = {}
        for domain, indicators in DomainKnowledgeBase.DOMAINS.items():
            keyword_matches = sum(1 for kw in indicators["keywords"] if kw in text_lower)
            complexity_matches = sum(1 for ind in indicators["complexity_indicators"] if ind in text_lower)
            total = len(indicators["keywords"]) + len(indicators["complexity_indicators"])
            domain_scores[domain.value] = (keyword_matches + complexity_matches) / max(total, 1)

        # Complexity estimation
        word_count = len(user_input.split())
        avg_word_length = sum(len(w) for w in user_input.split()) / max(word_count, 1)
        complexity_level = min(1.0, (word_count / 50) + (avg_word_length / 10))

        # Question indicators
        question_words = ["what", "how", "why", "when", "where", "which", "who"]
        question_score = sum(1 for w in question_words if w in text_lower) / len(question_words)
        if "?" in user_input:
            question_score = min(1.0, question_score + 0.3)

        # Action indicators
        action_words = ["create", "build", "implement", "develop", "generate", "deploy", "make"]
        action_score = sum(1 for w in action_words if w in text_lower) / len(action_words)

        # Clarification indicators
        clarification_phrases = ["maybe", "possibly", "not sure", "unclear", "confused", "help"]
        clarification_score = sum(1 for p in clarification_phrases if p in text_lower) / len(clarification_phrases)

        # Emotional tone (simple sentiment)
        positive_words = ["good", "great", "excellent", "perfect", "thanks", "love"]
        negative_words = ["bad", "terrible", "awful", "hate", "frustrated", "angry"]
        pos_count = sum(1 for w in positive_words if w in text_lower)
        neg_count = sum(1 for w in negative_words if w in text_lower)
        emotional_tone = 0.5 + (pos_count - neg_count) / 10  # Centered at 0.5

        # Technical depth
        technical_terms = [
            "api", "database", "algorithm", "architecture", "framework",
            "integration", "deployment", "production", "scalable"
        ]
        technical_depth = sum(1 for t in technical_terms if t in text_lower) / len(technical_terms)

        return SemanticContext(
            domain_scores=domain_scores,
            complexity_level=complexity_level,
            question_indicators=question_score,
            action_indicators=action_score,
            clarification_needed=clarification_score,
            emotional_tone=emotional_tone,
            technical_depth=technical_depth
        )

    def _analyze_behavioral_context(
        self,
        session_id: str,
        user_input: str,
        conversation_history: List[Dict]
    ) -> BehavioralContext:
        """Analyze user behavioral patterns"""

        # Message lengths
        all_messages = [user_input] + [msg.get("content", "") for msg in conversation_history]
        lengths = [len(m) for m in all_messages]
        avg_length = sum(lengths) / max(len(lengths), 1)

        # Clarification frequency
        clarification_count = sum(
            1 for msg in conversation_history
            if any(phrase in msg.get("content", "").lower()
                   for phrase in ["clarify", "explain", "what do you mean", "i don't understand"])
        )
        clarification_freq = clarification_count / max(len(conversation_history), 1)

        # Positive feedback
        positive_count = sum(
            1 for msg in conversation_history
            if any(word in msg.get("content", "").lower()
                   for word in ["thanks", "great", "perfect", "exactly", "good"])
        )
        positive_ratio = positive_count / max(len(conversation_history), 1)

        # User expertise
        expertise = self._assess_user_expertise(conversation_history)

        # Communication style
        if avg_length > 200:
            style = "detailed"
        elif avg_length > 50:
            style = "moderate"
        else:
            style = "concise"

        # Session complexity
        unique_terms = set()
        for msg in all_messages:
            words = msg.lower().split()
            unique_terms.update(w for w in words if len(w) > 4)
        session_complexity = min(1.0, len(unique_terms) / 50)

        return BehavioralContext(
            avg_message_length=avg_length,
            clarification_frequency=clarification_freq,
            positive_feedback_ratio=positive_ratio,
            interaction_depth=len(conversation_history),
            user_expertise_level=expertise,
            communication_style=style,
            session_complexity=session_complexity
        )

    async def _generate_intent_hypotheses(
        self,
        context: ContextDimension,
        cycle_number: int
    ) -> List[IntentHypothesis]:
        """Generate intent hypotheses based on context"""

        hypotheses = []

        # Primary intent from explicit request
        primary = self._extract_primary_intent(context.explicit_request, context)
        if primary:
            hypotheses.append(primary)

        # Secondary intents from context
        secondary = self._infer_secondary_intents(context)
        hypotheses.extend(secondary)

        # Meta-intents from behavioral patterns
        meta = self._identify_meta_intents(context)
        hypotheses.extend(meta)

        # Sort by confidence and return top candidates
        hypotheses.sort(key=lambda h: h.confidence_score, reverse=True)

        return hypotheses[:5]

    def _extract_primary_intent(
        self,
        user_input: str,
        context: ContextDimension
    ) -> Optional[IntentHypothesis]:
        """Extract primary intent from explicit user request"""

        input_lower = user_input.lower()
        best_category = IntentCategory.UNKNOWN
        best_score = 0.0

        for category, keywords in DomainKnowledgeBase.INTENT_PATTERNS.items():
            matches = sum(1 for kw in keywords if kw in input_lower)
            score = matches / len(keywords)
            if score > best_score:
                best_score = score
                best_category = category

        # Boost confidence for primary intent
        confidence = min(0.9, best_score + 0.3)

        # Determine domain
        domain = self._determine_domain(context)

        return IntentHypothesis(
            intent_id=f"primary_{int(time.time())}",
            category=best_category,
            description=f"Primary intent: {best_category.value}",
            confidence_score=confidence,
            supporting_evidence=[f"Pattern match for {best_category.value}"],
            assumptions=["User's explicit request reflects primary goal"],
            risk_factors=["May miss implicit requirements"],
            success_criteria=["Addresses explicit request directly"],
            domain=domain,
            crsm_alignment=context.compute_xi() / 10  # Normalize
        )

    def _infer_secondary_intents(self, context: ContextDimension) -> List[IntentHypothesis]:
        """Infer secondary intents from context analysis"""

        secondary = []

        # Learning intent
        if context.semantic.question_indicators > 0.3:
            secondary.append(IntentHypothesis(
                intent_id=f"secondary_learning_{int(time.time())}",
                category=IntentCategory.LEARNING,
                description="Learning/understanding intent",
                confidence_score=context.semantic.question_indicators,
                supporting_evidence=["High question indicator score"],
                assumptions=["User wants to understand better"],
                risk_factors=["May over-explain"],
                success_criteria=["User demonstrates understanding"],
                domain=self._determine_domain(context)
            ))

        # Implementation intent
        if context.semantic.action_indicators > 0.3:
            secondary.append(IntentHypothesis(
                intent_id=f"secondary_execution_{int(time.time())}",
                category=IntentCategory.TASK_EXECUTION,
                description="Implementation/execution intent",
                confidence_score=context.semantic.action_indicators,
                supporting_evidence=["High action indicator score"],
                assumptions=["User needs actionable solutions"],
                risk_factors=["May provide too much detail"],
                success_criteria=["User can implement solution"],
                domain=self._determine_domain(context)
            ))

        return secondary

    def _identify_meta_intents(self, context: ContextDimension) -> List[IntentHypothesis]:
        """Identify meta-level intents from behavioral patterns"""

        meta = []

        # Validation seeking
        if context.behavioral.clarification_frequency > 0.3:
            meta.append(IntentHypothesis(
                intent_id=f"meta_validation_{int(time.time())}",
                category=IntentCategory.VALIDATION,
                description="Validation/confirmation seeking",
                confidence_score=0.6,
                supporting_evidence=["High clarification frequency"],
                assumptions=["User wants accuracy assurance"],
                risk_factors=["May provide unnecessary confirmations"],
                success_criteria=["User expresses confidence"],
                domain=self._determine_domain(context)
            ))

        # Efficiency seeking
        if (context.behavioral.avg_message_length < 50 and
            context.behavioral.interaction_depth > 5):
            meta.append(IntentHypothesis(
                intent_id=f"meta_efficiency_{int(time.time())}",
                category=IntentCategory.TASK_EXECUTION,
                description="Efficiency/speed optimization",
                confidence_score=0.5,
                supporting_evidence=["Short messages, high interaction frequency"],
                assumptions=["User values concise responses"],
                risk_factors=["May sacrifice completeness"],
                success_criteria=["Minimal back-and-forth"],
                domain=self._determine_domain(context)
            ))

        return meta

    def _calculate_confidence_metrics(
        self,
        hypotheses: List[IntentHypothesis],
        context: ContextDimension
    ) -> ConfidenceMetrics:
        """Calculate comprehensive confidence metrics"""

        if not hypotheses:
            return ConfidenceMetrics(
                linguistic_alignment=0.0,
                contextual_coherence=0.0,
                historical_pattern_match=0.0,
                semantic_completeness=0.0,
                behavioral_consistency=0.0,
                overall_confidence=0.0,
                confidence_level=ConfidenceLevel.CRITICAL
            )

        primary = hypotheses[0]

        # Linguistic alignment (primary hypothesis confidence)
        linguistic = primary.confidence_score

        # Contextual coherence
        coherence = len(primary.supporting_evidence) / 5

        # Historical pattern match
        historical = context.behavioral.session_complexity

        # Semantic completeness
        viable = sum(1 for h in hypotheses if h.confidence_score > 0.3)
        completeness = min(1.0, viable / 3)

        # Behavioral consistency
        style_scores = {"concise": 0.8, "moderate": 0.9, "detailed": 0.7}
        behavioral = style_scores.get(context.behavioral.communication_style, 0.5)

        # Weighted composite
        weights = {
            "linguistic": 0.3,
            "coherence": 0.25,
            "historical": 0.2,
            "completeness": 0.15,
            "behavioral": 0.1
        }

        overall = (
            weights["linguistic"] * linguistic +
            weights["coherence"] * coherence +
            weights["historical"] * historical +
            weights["completeness"] * completeness +
            weights["behavioral"] * behavioral
        )

        # Determine confidence level
        if overall >= 0.9:
            level = ConfidenceLevel.LOCKED
        elif overall >= 0.7:
            level = ConfidenceLevel.HIGH
        elif overall >= 0.5:
            level = ConfidenceLevel.MEDIUM
        elif overall >= 0.3:
            level = ConfidenceLevel.LOW
        else:
            level = ConfidenceLevel.CRITICAL

        return ConfidenceMetrics(
            linguistic_alignment=linguistic,
            contextual_coherence=coherence,
            historical_pattern_match=historical,
            semantic_completeness=completeness,
            behavioral_consistency=behavioral,
            overall_confidence=overall,
            confidence_level=level
        )

    async def _recursive_self_assessment(
        self,
        hypotheses: List[IntentHypothesis],
        context: ContextDimension,
        confidence_metrics: ConfidenceMetrics,
        cycle_number: int
    ) -> AssessmentResult:
        """Phase 2-3: Perform recursive self-assessment"""

        context_analysis = {}
        refinement_actions = []

        for q in SelfAssessmentFramework.ASSESSMENT_QUESTIONS:
            result = SelfAssessmentFramework.evaluate_question(
                q["id"], hypotheses, context, confidence_metrics
            )
            context_analysis[q["question"]] = result

            if result.get("needs_refinement"):
                refinement_actions.extend(result.get("suggested_actions", []))

        # Apply refinements
        refined_hypotheses = self._apply_refinements(hypotheses, refinement_actions)

        return AssessmentResult(
            cycle_number=cycle_number,
            intent_hypotheses=refined_hypotheses,
            confidence_metrics=confidence_metrics,
            context_analysis=context_analysis,
            refinement_actions=refinement_actions,
            phi=context.phi,
            lambda_=context.lambda_,
            gamma=context.gamma
        )

    def _apply_refinements(
        self,
        hypotheses: List[IntentHypothesis],
        refinement_actions: List[str]
    ) -> List[IntentHypothesis]:
        """Apply refinement actions to hypotheses"""

        refined = []
        boost = len(refinement_actions) * 0.02  # Small confidence boost per refinement

        for h in hypotheses:
            refined.append(IntentHypothesis(
                intent_id=h.intent_id + "_refined",
                category=h.category,
                description=h.description,
                confidence_score=min(1.0, h.confidence_score + boost),
                supporting_evidence=h.supporting_evidence + [f"Applied {len(refinement_actions)} refinements"],
                assumptions=h.assumptions,
                risk_factors=h.risk_factors,
                success_criteria=h.success_criteria,
                domain=h.domain,
                crsm_alignment=h.crsm_alignment
            ))

        return refined

    def _check_termination_conditions(
        self,
        assessment: AssessmentResult,
        cycle_number: int
    ) -> Optional[str]:
        """Check if recursive assessment should terminate"""

        overall = assessment.confidence_metrics.overall_confidence

        if overall >= self.confidence_threshold:
            return f"Confidence threshold reached: {overall:.2f}"

        if cycle_number >= self.max_iterations:
            return f"Maximum iterations reached: {cycle_number}"

        if not assessment.refinement_actions:
            return "No further refinements identified"

        # Check for convergence
        if len(self.assessment_history) > 0:
            prev_conf = self.assessment_history[-1].confidence_metrics.overall_confidence
            if abs(overall - prev_conf) < 0.05:
                return "Confidence score converged"

        return None

    def _update_context_with_assessment(
        self,
        context: ContextDimension,
        assessment: AssessmentResult
    ) -> ContextDimension:
        """Update context with assessment insights"""

        # Update CRSM state based on assessment quality
        context.phi = min(0.99, context.phi + 0.01 * assessment.confidence_metrics.overall_confidence)
        context.lambda_ = min(0.99, context.lambda_ + 0.005 * len(assessment.refinement_actions))

        return context

    def _integrate_learning(self, result: AssessmentResult):
        """Phase 4: Integrate learnings for future sessions"""

        self.assessment_history.append(result)

        # Update internal CRSM state
        if result.confidence_metrics.overall_confidence > 0.7:
            self.lambda_ = min(0.99, self.lambda_ + 0.01)
            self.gamma = max(0.01, self.gamma - 0.005)
        else:
            self.gamma = min(0.5, self.gamma + 0.01)

    def _update_crsm_state(self, result: AssessmentResult):
        """Update CRSM state based on assessment"""

        self.phi = result.phi
        self.lambda_ = result.lambda_
        self.gamma = result.gamma

    # Helper methods

    def _calc_interaction_gap(self, history: List[Dict]) -> float:
        """Calculate time since last interaction"""
        if not history:
            return 0.0

        last_ts = history[-1].get("timestamp")
        if last_ts:
            try:
                last_time = datetime.fromisoformat(last_ts)
                return (datetime.now() - last_time).total_seconds()
            except:
                pass
        return 0.0

    def _detect_urgency(self, text: str) -> float:
        """Detect urgency level from text"""
        urgency_words = ["urgent", "asap", "immediately", "critical", "deadline", "now", "emergency"]
        text_lower = text.lower()
        matches = sum(1 for w in urgency_words if w in text_lower)
        return min(1.0, matches * 0.2)

    def _assess_user_expertise(self, history: List[Dict]) -> str:
        """Assess user expertise level"""
        if len(history) < 2:
            return "unknown"

        technical_terms = ["api", "database", "architecture", "deployment", "algorithm"]
        tech_count = sum(
            1 for msg in history
            if any(t in msg.get("content", "").lower() for t in technical_terms)
        )
        ratio = tech_count / len(history)

        if ratio > 0.5:
            return "expert"
        elif ratio > 0.2:
            return "intermediate"
        return "beginner"

    def _determine_domain(self, context: ContextDimension) -> DomainType:
        """Determine the primary domain from context"""
        if not context.semantic.domain_scores:
            return DomainType.GENERAL

        best_domain = max(context.semantic.domain_scores.items(), key=lambda x: x[1])
        try:
            return DomainType(best_domain[0])
        except:
            return DomainType.GENERAL


# ═══════════════════════════════════════════════════════════════════════════════
# ASYNC DEMO
# ═══════════════════════════════════════════════════════════════════════════════

async def demo():
    """Demonstrate the Context-Aware Intent Deductor"""

    print("""
╔══════════════════════════════════════════════════════════════════════════════╗
║   CONTEXT-AWARE RECURSIVE INTENT DEDUCTION SYSTEM                            ║
║   dna::}{::lang v2.0 | ΛΦ = 2.176435e-8                                      ║
╚══════════════════════════════════════════════════════════════════════════════╝
    """)

    deductor = ContextAwareIntentDeductor(max_iterations=3, confidence_threshold=0.75)

    # Simulate conversation
    history = [
        {
            "role": "user",
            "content": "I need help with authentication",
            "timestamp": (datetime.now() - timedelta(minutes=5)).isoformat()
        },
        {
            "role": "assistant",
            "content": "I can help with authentication. What type are you working with?",
            "timestamp": (datetime.now() - timedelta(minutes=4)).isoformat()
        }
    ]

    user_input = "I want to implement JWT authentication for my Python Flask API with proper security measures"

    print(f"User Input: {user_input}")
    print("-" * 70)

    result = await deductor.deduce_intent(
        user_input=user_input,
        session_id="demo_session",
        conversation_history=history
    )

    print(f"\nAssessment completed in {result.processing_time:.2f}s ({result.cycle_number} cycles)")
    print(f"Termination: {result.termination_reason}")

    print(f"\nConfidence Metrics:")
    for key, value in result.confidence_metrics.to_dict().items():
        if isinstance(value, float):
            print(f"  {key}: {value:.3f}")
        else:
            print(f"  {key}: {value}")

    print(f"\nTop Intent Hypotheses:")
    for i, h in enumerate(result.intent_hypotheses[:2], 1):
        print(f"\n{i}. {h.description}")
        print(f"   Category: {h.category.value}")
        print(f"   Confidence: {h.confidence_score:.3f}")
        print(f"   Domain: {h.domain.value}")

    print(f"\nCRSM State:")
    print(f"  Φ (Phi): {result.phi:.4f}")
    print(f"  Λ (Lambda): {result.lambda_:.4f}")
    print(f"  Γ (Gamma): {result.gamma:.4f}")
    print(f"  Ξ (Xi): {result.xi:.4f}")


if __name__ == "__main__":
    asyncio.run(demo())
