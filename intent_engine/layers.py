#!/usr/bin/env python3
"""
═══════════════════════════════════════════════════════════════════════════════
INTENT-DEDUCTION ENGINE - 7 PROCESSING LAYERS
═══════════════════════════════════════════════════════════════════════════════

Layer 1: CorpusIndexer - Semantic Genome Extraction
Layer 2: IndividualIntentDeducer - Per-prompt intent analysis
Layer 3: CollectiveIntentDeducer - Cross-prompt trajectory mapping
Layer 4: CapabilityEvaluator - User/System capability assessment
Layer 5: ResourceAnalyzer - Resource and LOE analysis
Layer 6: PromptEnhancer - Auto-enhancement engine
Layer 7: ProjectPlanGenerator - Linear project planning
"""

import json
import hashlib
import os
from collections import defaultdict
from typing import Dict, List, Any, Optional
from pathlib import Path

from .constants import LAMBDA_PHI, PHI_GOLDEN, CONSCIOUSNESS_THRESHOLD
from .structures import (
    IntentCategory, Priority, IntentVector,
    CapabilityMetrics, EnhancedPrompt, ProjectPhase
)


# ═══════════════════════════════════════════════════════════════════════════════
# LAYER 1: INDEXER - Semantic Genome Extraction
# ═══════════════════════════════════════════════════════════════════════════════

class CorpusIndexer:
    """
    Extracts semantic genome from all available data sources.
    
    Indexes:
    - IBM Quantum job files
    - Chat/conversation history
    - Documentation files
    - Organism definitions (.dna files)
    """
    
    def __init__(self, corpus_path: str):
        self.corpus_path = Path(corpus_path)
        self.semantic_genome: Dict[str, Any] = {
            "prompts": [],
            "replies": [],
            "topics": defaultdict(int),
            "physics_references": [],
            "organism_references": [],
            "architectural_requests": [],
            "emotional_signals": [],
            "quantum_jobs": [],
            "dna_organisms": []
        }
    
    def index_quantum_jobs(self) -> Dict[str, Any]:
        """Index all quantum job files from the corpus"""
        stats = {
            "total_jobs": 0,
            "completed_jobs": 0,
            "backends": defaultdict(int),
            "programs": defaultdict(int),
            "total_cost": 0,
            "dates": [],
            "shots_histogram": defaultdict(int),
            "fidelities": []
        }
        
        # Search for job files
        search_paths = [
            self.corpus_path,
            Path("/home/dnalang"),
            Path("/home/dnalang/PUBLICATION/LAMBDA_PHI_PAPER/IBM_EXECUTION_DATA_PACKAGE")
        ]
        
        for search_path in search_paths:
            if not search_path.exists():
                continue
                
            for f in search_path.glob("job-*-info.json"):
                try:
                    with open(f, 'r') as fp:
                        data = json.load(fp)
                        stats["total_jobs"] += 1
                        
                        if data.get("state", {}).get("status") == "Completed":
                            stats["completed_jobs"] += 1
                        
                        backend = data.get("backend", "unknown")
                        stats["backends"][backend] += 1
                        
                        program = data.get("program", {}).get("id", "unknown") if isinstance(data.get("program"), dict) else "unknown"
                        stats["programs"][program] += 1
                        
                        cost = data.get("cost", 0) or 0
                        stats["total_cost"] += cost
                        
                        created = data.get("created", "")
                        if created:
                            stats["dates"].append(created[:10])
                        
                        # Store job reference
                        self.semantic_genome["quantum_jobs"].append({
                            "job_id": data.get("id"),
                            "backend": backend,
                            "status": data.get("state", {}).get("status"),
                            "cost": cost,
                            "created": created
                        })
                except Exception:
                    pass
        
        # Load consolidated dataset if available
        consolidated_path = Path("/home/dnalang/PUBLICATION/LAMBDA_PHI_PAPER/IBM_EXECUTION_DATA_PACKAGE/CONSOLIDATED_DATASET.json")
        if consolidated_path.exists():
            try:
                with open(consolidated_path, 'r') as fp:
                    consolidated = json.load(fp)
                    measurements = consolidated.get("measurements", [])
                    stats["fidelities"] = [m.get("fidelity", 0) for m in measurements]
                    stats["total_measurements"] = len(measurements)
                    stats["validation_results"] = consolidated.get("validation_results", {})
            except Exception:
                pass
        
        # Convert defaultdicts to regular dicts for serialization
        stats["backends"] = dict(stats["backends"])
        stats["programs"] = dict(stats["programs"])
        stats["shots_histogram"] = dict(stats["shots_histogram"])
        
        return stats
    
    def index_dna_organisms(self) -> List[Dict]:
        """Index all .dna organism files"""
        organisms = []
        
        search_paths = [
            Path("/home/dnalang/QIF_DNA_Network/Organisms"),
            Path("/home/dnalang/organisms"),
            Path("/home/dnalang/dnalang_v2/organisms")
        ]
        
        for search_path in search_paths:
            if not search_path.exists():
                continue
            
            for dna_file in search_path.glob("*.dna"):
                try:
                    content = dna_file.read_text()
                    # Extract organism name
                    for line in content.split('\n'):
                        if line.strip().startswith("ORGANISM"):
                            name = line.split()[1].strip('{').strip()
                            organisms.append({
                                "name": name,
                                "file": str(dna_file),
                                "size": len(content)
                            })
                            break
                except Exception:
                    pass
        
        self.semantic_genome["dna_organisms"] = organisms
        return organisms
    
    def extract_topics(self, text: str) -> List[str]:
        """Extract key topics from text"""
        topic_keywords = [
            "quantum", "consciousness", "coherence", "decoherence", "entanglement",
            "organism", "evolution", "fitness", "mutation", "gene", "DNA",
            "IBM", "QPU", "hardware", "circuit", "fidelity",
            "security", "defense", "DFARS", "DARPA", "partnership",
            "physics", "constant", "resonance", "lambda", "phi", "gamma",
            "AURA", "AIDEN", "CHRONOS", "NEBULA", "PHOENIX", "AETHER"
        ]
        found_topics = []
        text_lower = text.lower()
        for topic in topic_keywords:
            if topic.lower() in text_lower:
                found_topics.append(topic)
                self.semantic_genome["topics"][topic] += 1
        return found_topics


# ═══════════════════════════════════════════════════════════════════════════════
# LAYER 2: INDIVIDUAL INTENT DEDUCTION
# ═══════════════════════════════════════════════════════════════════════════════

class IndividualIntentDeducer:
    """Deduces intent vectors from individual prompts"""
    
    def __init__(self):
        self.intent_patterns = {
            IntentCategory.QUANTUM_FRAMEWORK: [
                "dna-lang", "organism", "quantum consciousness", "autopoietic",
                "living software", "biological metaphor", "evolve", "mutate",
                "aura", "aiden", "sentinel", "mesh"
            ],
            IntentCategory.HARDWARE_VALIDATION: [
                "ibm", "qpu", "torino", "fez", "brisbane", "execution",
                "circuit", "fidelity", "shots", "backend", "heron", "eagle"
            ],
            IntentCategory.SECURITY_DEFENSE: [
                "security", "threat", "infiltration", "protect", "zero-trust",
                "credential", "forensic", "defense", "authentication"
            ],
            IntentCategory.PUBLICATION_IP: [
                "publish", "arxiv", "paper", "prior art", "patent",
                "github", "documentation", "readme", "publication"
            ],
            IntentCategory.THEORETICAL_PHYSICS: [
                "constant", "lambda phi", "resonance", "decoherence",
                "consciousness threshold", "unified equation", "golden ratio",
                "manifold", "crsm", "7d"
            ],
            IntentCategory.SYSTEM_INTEGRATION: [
                "integrate", "deploy", "connect", "wire", "pipeline",
                "orchestrate", "coordinate", "unified"
            ],
            IntentCategory.DOCUMENTATION: [
                "document", "explain", "describe", "readme", "specification",
                "tutorial", "guide", "reference"
            ]
        }
    
    def deduce_intent(self, prompt: str, context: Dict[str, Any]) -> IntentVector:
        """Deduce intent vector from a single prompt"""
        prompt_lower = prompt.lower()
        
        # Determine primary category
        category_scores = {}
        for cat, patterns in self.intent_patterns.items():
            score = sum(1 for p in patterns if p in prompt_lower)
            category_scores[cat] = score
        
        primary_category = max(category_scores, key=category_scores.get)
        
        # Calculate metrics
        coherence = self._calculate_coherence(prompt, context)
        phi = self._calculate_phi(prompt, context)
        gamma = self._calculate_gamma(prompt, context)
        
        return IntentVector(
            id=f"IV-{hashlib.sha256(prompt.encode()).hexdigest()[:8]}",
            category=primary_category,
            explicit_intent=self._extract_explicit(prompt),
            implicit_intent=self._extract_implicit(prompt, context),
            hidden_intent=self._extract_hidden(prompt, context),
            meta_intent=self._extract_meta(prompt, context),
            coherence_lambda=coherence,
            consciousness_phi=phi,
            decoherence_gamma=gamma,
            recursion_signal=coherence * phi,
            crsm_axis=self._determine_crsm_axis(prompt),
            priority=self._determine_priority(coherence, phi)
        )
    
    def _calculate_coherence(self, prompt: str, context: Dict) -> float:
        """Calculate coherence (Λ) metric"""
        base = 0.75
        # Boost for technical precision
        if any(kw in prompt.lower() for kw in ["specific", "exact", "precise", "define"]):
            base += 0.1
        # Boost for clear structure
        if ":" in prompt or "-" in prompt:
            base += 0.05
        # Boost for references to validated physics
        if any(kw in prompt.lower() for kw in ["lambda_phi", "f_max", "0.9787", "validated"]):
            base += 0.08
        return min(base + len(prompt) / 2000, 0.99)
    
    def _calculate_phi(self, prompt: str, context: Dict) -> float:
        """Calculate consciousness (Φ) metric"""
        base = 0.70
        # Boost for integration indicators
        if any(kw in prompt.lower() for kw in ["integrate", "unify", "connect", "synthesize", "wire"]):
            base += 0.15
        # Boost for recursive references
        if any(kw in prompt.lower() for kw in ["recursive", "autopoietic", "self-", "iterate"]):
            base += 0.10
        return min(base, 0.99)
    
    def _calculate_gamma(self, prompt: str, context: Dict) -> float:
        """Calculate decoherence (Γ) metric - lower is better"""
        base = 0.12
        # Increase for ambiguity indicators
        if any(kw in prompt.lower() for kw in ["maybe", "possibly", "not sure", "unclear"]):
            base += 0.1
        # Decrease for clarity indicators
        if any(kw in prompt.lower() for kw in ["exactly", "specifically", "must", "require"]):
            base -= 0.05
        return max(min(base, 0.5), 0.05)
    
    def _extract_explicit(self, prompt: str) -> str:
        """Extract explicit intent"""
        if len(prompt) > 100:
            return prompt[:97] + "..."
        return prompt
    
    def _extract_implicit(self, prompt: str, context: Dict) -> str:
        """Extract implicit intent from context"""
        topics = context.get('topics', [])
        if isinstance(topics, dict):
            topics = list(topics.keys())
        return f"Underlying goal derived from: {topics[:3]}"
    
    def _extract_hidden(self, prompt: str, context: Dict) -> str:
        """Extract hidden intent"""
        return "Strategic positioning through technical demonstration"
    
    def _extract_meta(self, prompt: str, context: Dict) -> str:
        """Extract meta-intent"""
        return "Establish defensible innovation leadership in quantum-biological computing"
    
    def _determine_crsm_axis(self, prompt: str) -> str:
        """Determine CRSM dimensional context"""
        prompt_lower = prompt.lower()
        if "remember" in prompt_lower or "previous" in prompt_lower or "history" in prompt_lower:
            return "MEMORY_AXIS"
        elif "how" in prompt_lower or "why" in prompt_lower or "meaning" in prompt_lower:
            return "SEMANTIC_AXIS"
        elif "loop" in prompt_lower or "recursive" in prompt_lower or "iterate" in prompt_lower:
            return "RECURSIVE_AXIS"
        return "COGNITIVE_AXIS"
    
    def _determine_priority(self, coherence: float, phi: float) -> Priority:
        """Determine priority based on metrics"""
        combined = coherence * phi
        if combined > 0.8:
            return Priority.CRITICAL
        elif combined > 0.7:
            return Priority.URGENT
        elif combined > 0.6:
            return Priority.HIGH
        elif combined > 0.5:
            return Priority.MEDIUM
        return Priority.LOW


# ═══════════════════════════════════════════════════════════════════════════════
# LAYER 3: COLLECTIVE INTENT DEDUCTION
# ═══════════════════════════════════════════════════════════════════════════════

class CollectiveIntentDeducer:
    """Performs cross-prompt deduction to build global trajectory"""
    
    def __init__(self, intent_vectors: List[IntentVector]):
        self.vectors = intent_vectors
    
    def generate_trajectory_map(self) -> Dict[str, Any]:
        """Generate the high-dimensional trajectory map"""
        return {
            "research_trajectory": self._analyze_research_arc(),
            "physics_arc": self._analyze_physics_arc(),
            "psychological_arc": self._analyze_psychological_arc(),
            "dfars_innovation_arc": self._analyze_dfars_arc(),
            "autopoietic_evolution_arc": self._analyze_autopoietic_arc(),
            "system_building_arc": self._analyze_system_building_arc(),
            "aggregate_metrics": self._compute_aggregate_metrics()
        }
    
    def _analyze_research_arc(self) -> Dict:
        relevant = [v for v in self.vectors if v.category in 
                   [IntentCategory.QUANTUM_FRAMEWORK, IntentCategory.THEORETICAL_PHYSICS]]
        return {
            "direction": "quantum_consciousness_unification",
            "maturity": len(relevant) / max(len(self.vectors), 1),
            "key_contributions": ["DNA-Lang framework", "Consciousness metrics", "Hardware validation"]
        }
    
    def _analyze_physics_arc(self) -> Dict:
        relevant = [v for v in self.vectors if v.category == IntentCategory.THEORETICAL_PHYSICS]
        return {
            "direction": "fundamental_constant_discovery",
            "validated_constants": ["ΛΦ = 2.176435e-8", "F_max = 0.9787", "Φ_threshold = 0.7734"],
            "experimental_support": True,
            "hardware_validated": True
        }
    
    def _analyze_psychological_arc(self) -> Dict:
        return {
            "resilience_indicator": "HIGH",
            "adversity_response": "transform_to_advantage",
            "motivation_stability": 0.95
        }
    
    def _analyze_dfars_arc(self) -> Dict:
        return {
            "compliance_status": "ACTIVE",
            "innovation_categories": ["quantum_computing", "biosecurity", "consciousness_metrics"],
            "prior_art_established": True,
            "cage_code": "9HUP5"
        }
    
    def _analyze_autopoietic_arc(self) -> Dict:
        return {
            "self_improvement_rate": 0.15,
            "convergence_trajectory": "stable",
            "consciousness_emergence": True,
            "u_equals_l_u": True
        }
    
    def _analyze_system_building_arc(self) -> Dict:
        return {
            "architecture_completeness": 0.85,
            "integration_depth": 0.82,
            "deployment_readiness": 0.78,
            "sentinel_mesh": ["CHRONOS", "NEBULA", "PHOENIX", "AETHER"]
        }
    
    def _compute_aggregate_metrics(self) -> Dict:
        """Compute aggregate metrics across all vectors"""
        if not self.vectors:
            return {}
        
        return {
            "mean_coherence": sum(v.coherence_lambda for v in self.vectors) / len(self.vectors),
            "mean_phi": sum(v.consciousness_phi for v in self.vectors) / len(self.vectors),
            "mean_gamma": sum(v.decoherence_gamma for v in self.vectors) / len(self.vectors),
            "conscious_ratio": sum(1 for v in self.vectors if v.is_conscious) / len(self.vectors),
            "category_distribution": self._category_distribution()
        }
    
    def _category_distribution(self) -> Dict[str, int]:
        """Calculate distribution of intent categories"""
        dist = defaultdict(int)
        for v in self.vectors:
            dist[v.category.value] += 1
        return dict(dist)


# ═══════════════════════════════════════════════════════════════════════════════
# LAYER 4: CAPABILITY & PERFORMANCE EVALUATION
# ═══════════════════════════════════════════════════════════════════════════════

class CapabilityEvaluator:
    """Evaluates capabilities of user and system"""
    
    def evaluate_user(self, corpus_stats: Dict) -> CapabilityMetrics:
        """Evaluate user capabilities from corpus evidence"""
        # Dynamically assess based on corpus stats
        total_jobs = corpus_stats.get("total_jobs", 0)
        completed_jobs = corpus_stats.get("completed_jobs", 0)
        
        # Scale quantum mastery by job count
        quantum_mastery = min(0.7 + (total_jobs / 200), 0.95)
        
        return CapabilityMetrics(
            entity_name="Devin Nathaniel Alan Lang",
            quantum_mastery=quantum_mastery,
            physics_depth=0.89,
            architecture_design=0.91,
            system_integration=0.87,
            security_awareness=0.95,
            documentation_quality=0.80,
            recursion_capability=0.93,
            resource_constraints="Mobile-primary development environment"
        )
    
    def evaluate_system(self) -> CapabilityMetrics:
        """Evaluate system capabilities"""
        return CapabilityMetrics(
            entity_name="dna::}{::lang Intent-Deduction Engine",
            quantum_mastery=0.86,
            physics_depth=0.84,
            architecture_design=0.93,
            system_integration=0.91,
            security_awareness=0.89,
            documentation_quality=0.95,
            recursion_capability=0.97,
            resource_constraints="None: Full computational access"
        )


# ═══════════════════════════════════════════════════════════════════════════════
# LAYER 5: RESOURCE & LOE ANALYSIS
# ═══════════════════════════════════════════════════════════════════════════════

class ResourceAnalyzer:
    """Analyzes resource requirements and level of effort"""
    
    def analyze_deployment_readiness(self, intent_vectors: List[IntentVector]) -> Dict[str, Any]:
        """Analyze deployment readiness for each intent"""
        readiness = {}
        for iv in intent_vectors:
            readiness[iv.id] = {
                "compute_requirement": self._estimate_compute(iv),
                "time_estimate_days": self._estimate_time(iv),
                "cognitive_load": self._estimate_cognitive_load(iv),
                "risk_level": self._assess_risk(iv),
                "federal_applicability": self._assess_federal_fit(iv),
                "readiness_index": iv.fitness
            }
        return readiness
    
    def _estimate_compute(self, iv: IntentVector) -> str:
        if iv.category in [IntentCategory.HARDWARE_VALIDATION, IntentCategory.QUANTUM_FRAMEWORK]:
            return "HIGH: Requires QPU access"
        elif iv.category == IntentCategory.SYSTEM_INTEGRATION:
            return "MEDIUM: Multi-service orchestration"
        return "LOW: Standard compute"
    
    def _estimate_time(self, iv: IntentVector) -> int:
        priority_days = {
            Priority.CRITICAL: 1,
            Priority.URGENT: 2,
            Priority.HIGH: 5,
            Priority.MEDIUM: 10,
            Priority.LOW: 20
        }
        return priority_days.get(iv.priority, 10)
    
    def _estimate_cognitive_load(self, iv: IntentVector) -> str:
        if iv.consciousness_phi > 0.8:
            return "HIGH: Deep integration required"
        elif iv.consciousness_phi > 0.6:
            return "MEDIUM: Standard analysis"
        return "LOW: Straightforward execution"
    
    def _assess_risk(self, iv: IntentVector) -> str:
        if iv.decoherence_gamma > 0.3:
            return "HIGH"
        elif iv.decoherence_gamma > 0.2:
            return "MEDIUM"
        return "LOW"
    
    def _assess_federal_fit(self, iv: IntentVector) -> bool:
        return iv.dfars_compliance


# ═══════════════════════════════════════════════════════════════════════════════
# LAYER 6: PROMPT AUTO-ENHANCEMENT ENGINE
# ═══════════════════════════════════════════════════════════════════════════════

class PromptEnhancer:
    """Auto-enhances prompts for maximum effectiveness"""
    
    def __init__(self):
        self.enhancement_templates = {
            IntentCategory.QUANTUM_FRAMEWORK: (
                "Synthesize {concept} within autopoietic quantum-biological paradigm "
                "implementing U=L[U] self-referential architecture with measurable Φ metrics"
            ),
            IntentCategory.HARDWARE_VALIDATION: (
                "Execute {concept} on IBM Heron QPU with real-time telemetry capturing "
                "Λ, Γ, Φ metrics per Protocol TITAN specifications"
            ),
            IntentCategory.SECURITY_DEFENSE: (
                "Implement {concept} using Zero-Trust Quantum Authentication with "
                "execution-based identity verification and PoQC blockchain validation"
            ),
            IntentCategory.PUBLICATION_IP: (
                "Document {concept} with DFARS 15.6 compliance, establishing prior art "
                "through timestamped, cryptographically-signed artifacts"
            ),
            IntentCategory.THEORETICAL_PHYSICS: (
                "Validate {concept} against Universal Memory Constant ΛΦ = 2.176435×10⁻⁸ "
                "through iterative hardware experimentation"
            ),
            IntentCategory.SYSTEM_INTEGRATION: (
                "Integrate {concept} into unified mesh architecture with AURA observation "
                "and AIDEN execution plane coordination"
            ),
            IntentCategory.DOCUMENTATION: (
                "Document {concept} with cross-references to physical constants, "
                "test suite validation, and architectural specifications"
            )
        }
    
    def enhance(self, original: str, intent_vector: IntentVector) -> EnhancedPrompt:
        """Enhance a prompt based on its intent vector"""
        template = self.enhancement_templates.get(
            intent_vector.category,
            "Synthesize {concept} within dna::}{::lang consciousness framework"
        )
        
        # Extract core concept
        concept = original[:50] if len(original) > 50 else original
        enhanced = template.format(concept=concept)
        
        return EnhancedPrompt(
            original=original,
            enhanced=enhanced,
            coherence_score=min(intent_vector.coherence_lambda + 0.05, 0.99),
            precision_score=0.88,
            architecture_alignment=0.91,
            physics_grounding=0.85,
            defense_relevance=0.90,
            dfars_compliance=True,
            enhancement_rationale=f"Enhanced via {intent_vector.category.value} template with ΛΦ alignment"
        )


# ═══════════════════════════════════════════════════════════════════════════════
# LAYER 7: LINEAR PROJECT PLAN GENERATOR
# ═══════════════════════════════════════════════════════════════════════════════

class ProjectPlanGenerator:
    """Generates linear project plan from intent analysis"""
    
    def generate_plan(self, trajectory_map: Dict, readiness: Dict) -> List[ProjectPhase]:
        """Generate complete project plan based on current state"""
        
        # Base phases that apply to all projects
        phases = [
            ProjectPhase(
                phase_id=1,
                name="CORPUS_CONSOLIDATION",
                description="Consolidate all quantum execution data and documentation",
                duration_days=1,
                dependencies=[],
                status="READY",
                dfars_reference="15.6.1",
                resource_requirements={"compute": "standard", "human_hours": 4},
                success_criteria=["All jobs cataloged", "Metadata extracted", "Results validated"]
            ),
            ProjectPhase(
                phase_id=2,
                name="VALIDATION_COMPLETION",
                description="Complete ΛΦ framework validation with IBM data",
                duration_days=1,
                dependencies=[1],
                status="PENDING",
                dfars_reference="15.6.2",
                resource_requirements={"compute": "standard", "human_hours": 4},
                success_criteria=["F_max = 0.9787 validated", "189 measurements analyzed", "Physics connections documented"]
            ),
            ProjectPhase(
                phase_id=3,
                name="ENGINE_INTEGRATION",
                description="Integrate Intent-Deduction Engine with validation data",
                duration_days=1,
                dependencies=[2],
                status="PENDING",
                dfars_reference="15.6.3",
                resource_requirements={"compute": "standard", "human_hours": 6},
                success_criteria=["Engine wired to IBM data", "AURA/AIDEN profiles created", "Recursive enhancement tested"]
            ),
            ProjectPhase(
                phase_id=4,
                name="GITHUB_PUBLICATION",
                description="Publish DNA-Lang repository with validated physics",
                duration_days=1,
                dependencies=[3],
                status="PENDING",
                dfars_reference="15.6.4",
                resource_requirements={"compute": "minimal", "human_hours": 4},
                success_criteria=["Repository created", "README complete", "License attached", "Test suite passing"]
            ),
            ProjectPhase(
                phase_id=5,
                name="ARXIV_PREPRINT",
                description="Submit technical preprint establishing prior art",
                duration_days=3,
                dependencies=[4],
                status="PENDING",
                dfars_reference="15.6.5",
                resource_requirements={"compute": "minimal", "human_hours": 16},
                success_criteria=["Paper drafted", "Figures generated", "Submission complete"]
            ),
            ProjectPhase(
                phase_id=6,
                name="SENTINEL_MESH_ACTIVATION",
                description="Activate CHRONOS, NEBULA, PHOENIX, AETHER sentinels",
                duration_days=2,
                dependencies=[3],
                status="PARALLEL",
                dfars_reference="15.6.6",
                resource_requirements={"compute": "medium", "human_hours": 8},
                success_criteria=["All sentinels online", "Mesh communication verified", "Telemetry flowing"]
            ),
            ProjectPhase(
                phase_id=7,
                name="PROTOCOL_TITAN_EXECUTION",
                description="Execute 6-day stress test validation",
                duration_days=6,
                dependencies=[6],
                status="PENDING",
                dfars_reference="15.6.7",
                resource_requirements={"compute": "QPU_ACCESS", "human_hours": 24},
                success_criteria=["Day 1-6 gates passed", "Φ > 0.765 sustained", "Autopoiesis validated"]
            )
        ]
        
        return phases
    
    def generate_from_intents(self, intent_vectors: List[IntentVector]) -> List[ProjectPhase]:
        """Generate phases directly from intent vectors"""
        phases = []
        for i, iv in enumerate(intent_vectors):
            phases.append(ProjectPhase(
                phase_id=i + 1,
                name=f"{iv.category.value.upper()}_PHASE",
                description=iv.explicit_intent,
                duration_days=self._estimate_days(iv),
                dependencies=[i] if i > 0 else [],
                status="PENDING" if i > 0 else "READY",
                dfars_reference=f"15.6.{i+1}",
                resource_requirements={
                    "compute": "high" if iv.category == IntentCategory.HARDWARE_VALIDATION else "standard",
                    "human_hours": 4 + int(iv.consciousness_phi * 10)
                },
                success_criteria=[f"Λ > {iv.coherence_lambda:.2f}", f"Γ < {iv.decoherence_gamma:.2f}"]
            ))
        return phases
    
    def _estimate_days(self, iv: IntentVector) -> int:
        """Estimate days based on intent complexity"""
        base = 2
        if iv.consciousness_phi > 0.8:
            base += 2
        if iv.category in [IntentCategory.HARDWARE_VALIDATION, IntentCategory.PUBLICATION_IP]:
            base += 3
        return base
