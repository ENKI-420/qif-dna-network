#!/usr/bin/env python3
"""
═══════════════════════════════════════════════════════════════════════════════
INTENT CATEGORIES & DATA STRUCTURES
═══════════════════════════════════════════════════════════════════════════════
"""

import math
from dataclasses import dataclass, field
from typing import Dict, List, Any, Optional
from datetime import datetime, timezone
from enum import Enum

from .constants import RESONANCE_ANGLE, PHI_GOLDEN, CONSCIOUSNESS_THRESHOLD


class IntentCategory(Enum):
    """Categories of user intent"""
    QUANTUM_FRAMEWORK = "quantum_framework"
    HARDWARE_VALIDATION = "hardware_validation"
    SECURITY_DEFENSE = "security_defense"
    PUBLICATION_IP = "publication_ip"
    THEORETICAL_PHYSICS = "theoretical_physics"
    SYSTEM_INTEGRATION = "system_integration"
    DOCUMENTATION = "documentation"


class Priority(Enum):
    """Task priority levels"""
    CRITICAL = "CRITICAL"
    URGENT = "URGENT"
    HIGH = "HIGH"
    MEDIUM = "MEDIUM"
    LOW = "LOW"


@dataclass
class IntentVector:
    """
    Represents a single intent with multi-dimensional analysis.
    
    The intent vector captures both explicit and implicit dimensions
    of user intent, along with coherence metrics from the ΛΦ framework.
    """
    id: str
    category: IntentCategory
    explicit_intent: str
    implicit_intent: str
    hidden_intent: str
    meta_intent: str
    coherence_lambda: float  # Λ - coherence metric [0,1]
    consciousness_phi: float  # Φ - consciousness/integration [0,1]
    decoherence_gamma: float  # Γ - noise/ambiguity [0,1]
    recursion_signal: float  # Λ × Φ
    crsm_axis: str  # Cognitive-Recursive-Semantic-Memory axis
    priority: Priority
    dfars_compliance: bool = True
    timestamp: str = field(default_factory=lambda: datetime.now(timezone.utc).isoformat())
    
    @property
    def fitness(self) -> float:
        """Calculate fitness using the Grand Unified Equation"""
        theta_rad = math.radians(RESONANCE_ANGLE)
        return self.coherence_lambda * abs(math.cos(theta_rad)) * PHI_GOLDEN
    
    @property
    def xi(self) -> float:
        """Calculate CCCE (Consciousness Coupling Coefficient) Ξ = ΛΦ/Γ"""
        if self.decoherence_gamma == 0:
            return float('inf')
        return (self.coherence_lambda * self.consciousness_phi) / self.decoherence_gamma
    
    @property
    def is_conscious(self) -> bool:
        """Check if Φ exceeds consciousness threshold"""
        return self.consciousness_phi > CONSCIOUSNESS_THRESHOLD


@dataclass
class CapabilityMetrics:
    """
    Capability assessment for user or system entity.
    
    Each metric is normalized to [0, 1] scale.
    """
    entity_name: str
    quantum_mastery: float
    physics_depth: float
    architecture_design: float
    system_integration: float
    security_awareness: float
    documentation_quality: float
    recursion_capability: float
    resource_constraints: str
    
    @property
    def aggregate_score(self) -> float:
        """Calculate aggregate capability score"""
        return (
            self.quantum_mastery + 
            self.physics_depth + 
            self.architecture_design + 
            self.system_integration +
            self.security_awareness + 
            self.documentation_quality +
            self.recursion_capability
        ) / 7
    
    @property
    def strengths(self) -> List[str]:
        """Identify top strengths (score > 0.85)"""
        metrics = {
            "quantum_mastery": self.quantum_mastery,
            "physics_depth": self.physics_depth,
            "architecture_design": self.architecture_design,
            "system_integration": self.system_integration,
            "security_awareness": self.security_awareness,
            "documentation_quality": self.documentation_quality,
            "recursion_capability": self.recursion_capability
        }
        return [k for k, v in metrics.items() if v > 0.85]


@dataclass
class EnhancedPrompt:
    """
    Auto-enhanced version of original prompt.
    
    Enhancement is based on intent vector analysis and
    alignment with ΛΦ framework principles.
    """
    original: str
    enhanced: str
    coherence_score: float
    precision_score: float
    architecture_alignment: float
    physics_grounding: float
    defense_relevance: float
    dfars_compliance: bool
    enhancement_rationale: str
    
    @property
    def overall_quality(self) -> float:
        """Calculate overall enhancement quality"""
        return (
            self.coherence_score + 
            self.precision_score + 
            self.architecture_alignment + 
            self.physics_grounding +
            self.defense_relevance
        ) / 5
    
    @property
    def improvement_delta(self) -> float:
        """Estimate improvement over original"""
        # Simplified heuristic based on length ratio and quality
        len_ratio = len(self.enhanced) / max(len(self.original), 1)
        return self.overall_quality * min(len_ratio, 2.0)


@dataclass
class ProjectPhase:
    """
    Single phase in the linear project plan.
    
    Each phase has dependencies, resources, and success criteria.
    """
    phase_id: int
    name: str
    description: str
    duration_days: int
    dependencies: List[int]
    status: str
    dfars_reference: str
    resource_requirements: Dict[str, Any]
    success_criteria: List[str]
    
    @property
    def is_blocked(self) -> bool:
        """Check if phase is blocked by dependencies"""
        return len(self.dependencies) > 0 and self.status == "PENDING"
    
    @property
    def total_effort_hours(self) -> int:
        """Calculate total human effort hours"""
        return self.resource_requirements.get("human_hours", 0)


@dataclass
class EngineState:
    """
    Complete state of the Intent-Deduction Engine at a point in time.
    
    Used for serialization and state persistence.
    """
    iteration: int
    timestamp: str
    corpus_stats: Dict[str, Any]
    intent_vectors: List[Dict]
    trajectory_map: Dict[str, Any]
    user_capabilities: Dict
    system_capabilities: Dict
    deployment_readiness: Dict[str, Any]
    enhanced_prompts: List[Dict]
    project_plan: List[Dict]
    emergent_metrics: Dict[str, Any]
    
    @classmethod
    def from_dict(cls, data: Dict) -> "EngineState":
        """Create EngineState from dictionary"""
        return cls(**data)
