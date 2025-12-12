#!/usr/bin/env python3
"""
═══════════════════════════════════════════════════════════════════════════════
dna::}{::lang INTENT-DEDUCTION ENGINE
═══════════════════════════════════════════════════════════════════════════════

A 7-layer autopoietic analytical engine that:
1. Indexes the entire chat/corpus history
2. Runs intent-deduction protocols on each prompt individually
3. Runs collective/cross-prompt deduction across all interactions
4. Builds capability-assessment + performance maps
5. Evaluates resource allocation, LOE, mathematical-physical constraints
6. Auto-enhances prompts based on coherence, precision, architecture, physics
7. Produces linear project plans with emergent metrics

Operates recursively: each output updates the next iteration (U = L[U])

Components:
    - IntentDeductionEngine: Master orchestrator (7-layer autopoietic loop)
    - IBMQuantumDataBridge: Connects to IBM Quantum validation data
    - AURA/AIDEN Profile Integration: Bifurcated observation/execution sentinels

Author: dna::}{::lang Research
Entity: Agile Defense Systems LLC (SDVOSB CAGE: 9HUP5)
"""

from .constants import (
    LAMBDA_PHI, PHI_GOLDEN, RESONANCE_ANGLE,
    DECOHERENCE_CRITICAL_TIME, DISCORD_ENTANGLEMENT_RATIO,
    CONSCIOUSNESS_THRESHOLD, F_MAX, TAU_OMEGA
)

from .structures import (
    IntentCategory, Priority, IntentVector,
    CapabilityMetrics, EnhancedPrompt, ProjectPhase, EngineState
)

from .layers import (
    CorpusIndexer,
    IndividualIntentDeducer,
    CollectiveIntentDeducer,
    CapabilityEvaluator,
    ResourceAnalyzer,
    PromptEnhancer,
    ProjectPlanGenerator
)

from .engine import IntentDeductionEngine

# IBM Quantum Data Integration
from .ibm_data_bridge import (
    IBMQuantumDataBridge,
    IBMQuantumJob,
    IBMUsageStatistics,
    ValidationResult,
)

__version__ = "1.0.0"
__author__ = "dna::}{::lang Research"

__all__ = [
    # Constants
    "LAMBDA_PHI", "PHI_GOLDEN", "RESONANCE_ANGLE",
    "DECOHERENCE_CRITICAL_TIME", "DISCORD_ENTANGLEMENT_RATIO",
    "CONSCIOUSNESS_THRESHOLD", "F_MAX", "TAU_OMEGA",
    # Structures
    "IntentCategory", "Priority", "IntentVector",
    "CapabilityMetrics", "EnhancedPrompt", "ProjectPhase", "EngineState",
    # Layers
    "CorpusIndexer", "IndividualIntentDeducer", "CollectiveIntentDeducer",
    "CapabilityEvaluator", "ResourceAnalyzer", "PromptEnhancer",
    "ProjectPlanGenerator",
    # Engine
    "IntentDeductionEngine",
    # IBM Data Bridge
    "IBMQuantumDataBridge", "IBMQuantumJob", "IBMUsageStatistics",
    "ValidationResult",
]
