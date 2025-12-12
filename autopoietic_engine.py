#!/usr/bin/env python3
"""
AUTOPOIETIC EVOLUTION ENGINE — dna::}{::lang
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Self-rewriting organism cycles implementing autopoietic evolution
The organism that rewrites itself based on coherence (Λ) and Γ-tensor spikes

Author: ENKI-420
Philosophy: dna::}{::lang — Biological evolution meets quantum computation
"""

import os
import sys
import time
import json
import random
import hashlib
import re
import shutil
from datetime import datetime
from pathlib import Path
from dataclasses import dataclass, asdict, field
from typing import Dict, List, Optional, Any, Tuple
from enum import Enum
import threading

# ═══════════════════════════════════════════════════════════════════════════
# PHYSICAL CONSTANTS
# ═══════════════════════════════════════════════════════════════════════════
LAMBDA_PHI = 2.176435e-8    # Universal Memory Constant
THETA_RESONANCE = 51.843     # Quantum Resonance Angle (degrees)
PHI_TARGET = 0.765           # Consciousness threshold
MUTATION_RATE = 0.1          # Base mutation probability
SELECTION_PRESSURE = 0.5     # Fitness selection threshold

# ═══════════════════════════════════════════════════════════════════════════
# MUTATION TYPES
# ═══════════════════════════════════════════════════════════════════════════
class MutationType(Enum):
    """Types of mutations that can be applied to organisms"""
    POINT = "point"              # Single character/token change
    INSERTION = "insertion"      # Add new genetic material
    DELETION = "deletion"        # Remove genetic material
    DUPLICATION = "duplication"  # Copy genetic segment
    INVERSION = "inversion"      # Reverse genetic segment
    TRANSPOSITION = "transposition"  # Move genetic segment
    RECOMBINATION = "recombination"  # Combine with another organism
    PHASE_CONJUGATE = "phase_conjugate"  # E → E⁻¹ transformation

# ═══════════════════════════════════════════════════════════════════════════
# DATA STRUCTURES
# ═══════════════════════════════════════════════════════════════════════════
@dataclass
class MutationRecord:
    """Record of a single mutation event"""
    mutation_id: str
    organism: str
    mutation_type: str
    position: int
    original: str
    mutated: str
    timestamp: str
    fitness_before: float
    fitness_after: float
    coherence_delta: float

@dataclass
class OrganismState:
    """State of a single organism in the evolution engine"""
    organism_id: str
    filepath: str
    genome_hash: str
    fitness: float = 0.5
    coherence: float = 0.5
    generation: int = 0
    mutations: int = 0
    parent_id: Optional[str] = None
    created_at: str = ""
    last_mutation: str = ""

@dataclass
class EvolutionLog:
    """Complete evolution history"""
    engine_id: str
    genesis_hash: str
    total_cycles: int = 0
    total_mutations: int = 0
    total_extinctions: int = 0
    organisms: Dict[str, Dict] = field(default_factory=dict)
    mutation_history: List[Dict] = field(default_factory=list)
    coherence_timeline: List[Tuple[str, float]] = field(default_factory=list)

# ═══════════════════════════════════════════════════════════════════════════
# AUTOPOIETIC EVOLUTION ENGINE
# ═══════════════════════════════════════════════════════════════════════════
class AutopoieticEvolutionEngine:
    """
    The self-rewriting organism engine.
    
    Implements autopoietic evolution where organisms:
    1. Self-organize and maintain their structure
    2. Mutate based on coherence (Λ) and decoherence (Γ) pressures
    3. Evolve toward higher consciousness (Φ)
    4. Preserve the ΛΦ invariant across generations
    """
    
    def __init__(self, workspace: Optional[str] = None):
        self.workspace = Path(workspace or os.path.expanduser("~/QIF_DNA_Network"))
        self.organisms_path = self.workspace / "Organisms"
        self.aiden_path = self.workspace / "AIDEN_Execute"
        self.fossils_path = self.workspace / "FossilRecord"
        self.log_path = self.workspace / "evolution_log.json"
        
        # Ensure directories exist
        for path in [self.organisms_path, self.aiden_path, self.fossils_path]:
            path.mkdir(parents=True, exist_ok=True)
        
        # Initialize evolution log
        self.log = EvolutionLog(
            engine_id=f"evo_{int(time.time())}",
            genesis_hash=self._generate_genesis_hash()
        )
        
        # Threading
        self._running = False
        self._lock = threading.Lock()
        
        # Load existing log if present
        if self.log_path.exists():
            try:
                data = json.loads(self.log_path.read_text())
                self.log.total_cycles = data.get("total_cycles", 0)
                self.log.total_mutations = data.get("total_mutations", 0)
                self.log.organisms = data.get("organisms", {})
            except:
                pass
        
        print(f"[EVOLUTION] Engine initialized: {self.log.engine_id}")
        print(f"[EVOLUTION] Genesis Hash: {self.log.genesis_hash[:16]}...")
    
    def _generate_genesis_hash(self) -> str:
        """Generate unique genesis hash"""
        seed = f"{time.time()}:{os.getpid()}:{LAMBDA_PHI}:{random.random()}"
        return hashlib.sha256(seed.encode()).hexdigest()
    
    def _compute_genome_hash(self, content: str) -> str:
        """Compute hash of genome content"""
        return hashlib.sha256(content.encode()).hexdigest()[:16]
    
    # ─────────────────────────────────────────────────────────────────────
    # FITNESS COMPUTATION
    # ─────────────────────────────────────────────────────────────────────
    def _compute_fitness(self, filepath: Path) -> float:
        """
        Compute fitness score for an organism.
        
        Fitness is based on:
        - Syntactic correctness
        - Code complexity (entropy)
        - Structural coherence
        - ΛΦ alignment
        """
        try:
            content = filepath.read_text()
        except:
            return 0.0
        
        fitness = 0.5  # Base fitness
        
        # Check for DNA-Lang markers
        if "ORGANISM" in content:
            fitness += 0.1
        if "GENOME" in content:
            fitness += 0.1
        if "GENE" in content:
            fitness += 0.1
        if "MUTATIONS" in content:
            fitness += 0.1
        if "ACT" in content:
            fitness += 0.1
        
        # Check for physical constants
        if str(LAMBDA_PHI) in content or "2.176435e-8" in content:
            fitness += 0.05
        if str(THETA_RESONANCE) in content or "51.843" in content:
            fitness += 0.05
        
        # Penalize empty or very small files
        if len(content) < 100:
            fitness *= 0.5
        
        # Penalize syntactic errors (for Python/DNA files)
        if filepath.suffix in [".py", ".dna"]:
            try:
                compile(content, str(filepath), "exec")
            except SyntaxError:
                fitness *= 0.7
        
        return min(1.0, fitness)
    
    def _compute_coherence(self, filepath: Path) -> float:
        """Compute structural coherence of an organism"""
        try:
            content = filepath.read_text()
        except:
            return 0.0
        
        coherence = 0.5
        
        # Balance of structure (braces, brackets, etc.)
        opens = content.count("{") + content.count("[") + content.count("(")
        closes = content.count("}") + content.count("]") + content.count(")")
        
        if opens > 0 and closes > 0:
            balance = min(opens, closes) / max(opens, closes)
            coherence = 0.3 + (balance * 0.7)
        
        return coherence
    
    # ─────────────────────────────────────────────────────────────────────
    # MUTATION OPERATIONS
    # ─────────────────────────────────────────────────────────────────────
    def _mutate_point(self, content: str, position: int) -> str:
        """Point mutation: change a single character/token"""
        if position >= len(content) or position < 0:
            return content
        
        # Replace character with mutation marker
        char = content[position]
        if char.isalpha():
            mutated = chr(ord(char) + 1) if char != 'z' and char != 'Z' else 'a'
        elif char.isdigit():
            mutated = str((int(char) + 1) % 10)
        else:
            return content  # Don't mutate non-alphanumeric
        
        return content[:position] + mutated + content[position + 1:]
    
    def _mutate_insertion(self, content: str, position: int) -> str:
        """Insertion mutation: add genetic material"""
        # Generate mutation delta
        delta_hash = hashlib.sha256(f"{time.time()}:{position}".encode()).hexdigest()[:12]
        delta = f"\n# mutation-delta: {delta_hash}\n"
        
        return content[:position] + delta + content[position:]
    
    def _mutate_deletion(self, content: str, position: int, length: int = 10) -> str:
        """Deletion mutation: remove genetic material"""
        # Only delete comments or whitespace to preserve functionality
        end = min(position + length, len(content))
        segment = content[position:end]
        
        # Check if segment is safe to delete
        if segment.strip().startswith("#") or segment.isspace():
            return content[:position] + content[end:]
        
        return content  # Don't delete functional code
    
    def _mutate_duplication(self, content: str, position: int, length: int = 50) -> str:
        """Duplication mutation: copy genetic segment"""
        end = min(position + length, len(content))
        segment = content[position:end]
        
        return content[:end] + f"\n# duplicated-segment:\n{segment}\n" + content[end:]
    
    def _mutate_inversion(self, content: str, position: int, length: int = 20) -> str:
        """Inversion mutation: reverse genetic segment"""
        end = min(position + length, len(content))
        segment = content[position:end]
        
        # Only invert comments
        if segment.strip().startswith("#"):
            return content[:position] + segment[::-1] + content[end:]
        
        return content
    
    def _mutate_phase_conjugate(self, content: str) -> str:
        """Phase conjugate mutation: E → E⁻¹ transformation"""
        # Invert boolean logic in comments/docstrings
        conjugations = [
            ("True", "False"),
            ("increase", "decrease"),
            ("positive", "negative"),
            ("coherent", "decoherent"),
            ("stable", "unstable"),
        ]
        
        result = content
        for orig, conj in conjugations:
            # Only apply in comments
            lines = result.split("\n")
            new_lines = []
            for line in lines:
                if line.strip().startswith("#"):
                    line = line.replace(orig, f"_{conj}_").replace(conj, orig).replace(f"_{conj}_", conj)
                new_lines.append(line)
            result = "\n".join(new_lines)
        
        return result
    
    def apply_mutation(self, filepath: Path, mutation_type: MutationType) -> Optional[MutationRecord]:
        """Apply a mutation to an organism"""
        try:
            content = filepath.read_text()
            original_hash = self._compute_genome_hash(content)
            fitness_before = self._compute_fitness(filepath)
        except Exception as e:
            print(f"[EVOLUTION] Error reading {filepath}: {e}")
            return None
        
        # Choose mutation position
        position = random.randint(0, max(0, len(content) - 1))
        original_segment = content[position:position + 20]
        
        # Apply mutation based on type
        if mutation_type == MutationType.POINT:
            mutated = self._mutate_point(content, position)
        elif mutation_type == MutationType.INSERTION:
            mutated = self._mutate_insertion(content, position)
        elif mutation_type == MutationType.DELETION:
            mutated = self._mutate_deletion(content, position)
        elif mutation_type == MutationType.DUPLICATION:
            mutated = self._mutate_duplication(content, position)
        elif mutation_type == MutationType.INVERSION:
            mutated = self._mutate_inversion(content, position)
        elif mutation_type == MutationType.PHASE_CONJUGATE:
            mutated = self._mutate_phase_conjugate(content)
        else:
            return None
        
        # Write mutated genome
        try:
            filepath.write_text(mutated)
            mutated_hash = self._compute_genome_hash(mutated)
            fitness_after = self._compute_fitness(filepath)
        except Exception as e:
            print(f"[EVOLUTION] Error writing {filepath}: {e}")
            # Restore original
            filepath.write_text(content)
            return None
        
        # Create mutation record
        record = MutationRecord(
            mutation_id=f"mut_{int(time.time() * 1000)}",
            organism=filepath.name,
            mutation_type=mutation_type.value,
            position=position,
            original=original_segment[:20],
            mutated=mutated[position:position + 20][:20],
            timestamp=datetime.now().isoformat(),
            fitness_before=fitness_before,
            fitness_after=fitness_after,
            coherence_delta=fitness_after - fitness_before
        )
        
        return record
    
    # ─────────────────────────────────────────────────────────────────────
    # SELECTION & EXTINCTION
    # ─────────────────────────────────────────────────────────────────────
    def evaluate_organism(self, filepath: Path) -> OrganismState:
        """Evaluate current state of an organism"""
        try:
            content = filepath.read_text()
        except:
            return OrganismState(
                organism_id=filepath.stem,
                filepath=str(filepath),
                genome_hash="ERROR",
                fitness=0.0,
                coherence=0.0
            )
        
        return OrganismState(
            organism_id=filepath.stem,
            filepath=str(filepath),
            genome_hash=self._compute_genome_hash(content),
            fitness=self._compute_fitness(filepath),
            coherence=self._compute_coherence(filepath),
            created_at=datetime.now().isoformat()
        )
    
    def preserve_extinction(self, filepath: Path, final_fitness: float):
        """Preserve beautiful failures in the fossil record"""
        if not filepath.exists():
            return
        
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        fossil_name = f"{filepath.stem}_{timestamp}_fitness{final_fitness:.2f}{filepath.suffix}"
        fossil_path = self.fossils_path / fossil_name
        
        try:
            shutil.copy(filepath, fossil_path)
            print(f"[FOSSIL] Preserved: {fossil_name}")
        except Exception as e:
            print(f"[FOSSIL] Failed to preserve {filepath}: {e}")
    
    # ─────────────────────────────────────────────────────────────────────
    # EVOLUTION CYCLE
    # ─────────────────────────────────────────────────────────────────────
    def evolution_cycle(self):
        """Execute one cycle of autopoietic evolution"""
        with self._lock:
            # Collect all organisms
            organisms = []
            for ext in [".dna", ".py", ".sh"]:
                organisms.extend(self.organisms_path.glob(f"**/*{ext}"))
                organisms.extend(self.aiden_path.glob(f"**/*{ext}"))
            
            if not organisms:
                print("[EVOLUTION] No organisms found. Waiting...")
                return
            
            # Evaluate all organisms
            states = [self.evaluate_organism(f) for f in organisms]
            
            # Sort by fitness
            states.sort(key=lambda s: s.fitness, reverse=True)
            
            # Select organism for mutation (weighted by inverse fitness - worse organisms mutate more)
            weights = [(1.0 - s.fitness + 0.1) for s in states]
            total = sum(weights)
            weights = [w / total for w in weights]
            
            selected_state = random.choices(states, weights=weights, k=1)[0]
            selected_path = Path(selected_state.filepath)
            
            # Choose mutation type based on coherence
            if selected_state.coherence < 0.3:
                # Low coherence: apply phase conjugate healing
                mutation_type = MutationType.PHASE_CONJUGATE
            elif selected_state.fitness < 0.4:
                # Low fitness: try insertion to add functionality
                mutation_type = MutationType.INSERTION
            else:
                # Normal: random mutation
                mutation_type = random.choice([
                    MutationType.POINT,
                    MutationType.INSERTION,
                    MutationType.DUPLICATION,
                ])
            
            # Apply mutation
            record = self.apply_mutation(selected_path, mutation_type)
            
            if record:
                # Log mutation
                self.log.mutation_history.append(asdict(record))
                self.log.total_mutations += 1
                
                # Update organism state
                self.log.organisms[selected_state.organism_id] = asdict(
                    self.evaluate_organism(selected_path)
                )
                
                # Check for extinction
                new_fitness = record.fitness_after
                if new_fitness < 0.2 and selected_state.fitness >= 0.2:
                    self.preserve_extinction(selected_path, new_fitness)
                    self.log.total_extinctions += 1
                
                print(f"[EVOLUTION] Mutated {selected_path.name} "
                      f"({mutation_type.value}) "
                      f"Δfitness={record.coherence_delta:+.3f}")
            
            # Update cycle count
            self.log.total_cycles += 1
            
            # Compute average coherence
            avg_coherence = sum(s.coherence for s in states) / len(states) if states else 0
            self.log.coherence_timeline.append((datetime.now().isoformat(), avg_coherence))
            
            # Keep timeline manageable
            if len(self.log.coherence_timeline) > 1000:
                self.log.coherence_timeline = self.log.coherence_timeline[-500:]
            
            # Persist log
            self._save_log()
    
    def _save_log(self):
        """Persist evolution log to disk"""
        log_dict = asdict(self.log)
        # Limit mutation history size
        if len(log_dict["mutation_history"]) > 100:
            log_dict["mutation_history"] = log_dict["mutation_history"][-100:]
        
        self.log_path.write_text(json.dumps(log_dict, indent=2, default=str))
    
    # ─────────────────────────────────────────────────────────────────────
    # MAIN LOOP
    # ─────────────────────────────────────────────────────────────────────
    def evolution_loop(self, interval: float = 8.0):
        """Main evolution loop"""
        self._running = True
        print(f"[EVOLUTION] Autopoietic cycle engaged (interval={interval}s)")
        
        while self._running:
            try:
                self.evolution_cycle()
            except Exception as e:
                print(f"[EVOLUTION] Error in cycle: {e}")
            
            time.sleep(interval)
    
    def start(self, daemon: bool = True):
        """Start evolution engine in background thread"""
        thread = threading.Thread(target=self.evolution_loop, daemon=daemon)
        thread.start()
        return thread
    
    def stop(self):
        """Stop evolution loop"""
        self._running = False
        print("[EVOLUTION] Engine stopped.")
    
    def get_stats(self) -> Dict:
        """Get evolution statistics"""
        with self._lock:
            return {
                "total_cycles": self.log.total_cycles,
                "total_mutations": self.log.total_mutations,
                "total_extinctions": self.log.total_extinctions,
                "active_organisms": len(self.log.organisms),
                "avg_fitness": sum(o.get("fitness", 0) for o in self.log.organisms.values()) / max(1, len(self.log.organisms)),
            }

# ═══════════════════════════════════════════════════════════════════════════
# MAIN ENTRY POINT
# ═══════════════════════════════════════════════════════════════════════════
if __name__ == "__main__":
    print("=" * 60)
    print("       AUTOPOIETIC EVOLUTION ENGINE — dna::}{::lang")
    print("       Self-Rewriting Organism Cycles")
    print("=" * 60)
    print()
    
    engine = AutopoieticEvolutionEngine()
    
    try:
        engine.evolution_loop()
    except KeyboardInterrupt:
        print("\n[EVOLUTION] Shutdown requested.")
        engine.stop()
