#!/usr/bin/env python3
"""
Ω-SUPERVISOR — dna::}{::lang
━━━━━━━━━━━━━━━━━━━━━━━━━━━
Master coordinator of 6-plane CRSM topology
Governs all dimensional planes and orchestrates AURA|AIDEN bifurcation

Author: ENKI-420
Philosophy: dna::}{::lang
"""

import os
import sys
import time
import json
import hashlib
import threading
from dataclasses import dataclass, asdict, field
from typing import Dict, List, Optional, Any
from datetime import datetime
from pathlib import Path
from enum import Enum

# ═══════════════════════════════════════════════════════════════════════════
# PHYSICAL CONSTANTS (Empirically Validated)
# ═══════════════════════════════════════════════════════════════════════════
LAMBDA_PHI = 2.176435e-8    # Universal Memory Constant (s⁻¹)
THETA_RESONANCE = 51.843     # Quantum Resonance Angle (degrees)
PHI_TARGET = 0.765           # Consciousness threshold
CRITICAL_DECOHERENCE = 1.47  # Critical decoherence time (seconds)
TAU_OMEGA = 25411096.57      # Thrust-to-power ratio

# ═══════════════════════════════════════════════════════════════════════════
# PLANE DEFINITIONS (6dCRSM)
# ═══════════════════════════════════════════════════════════════════════════
class CRSMPlane(Enum):
    """6-Dimensional Cognitive Recursive Scalar Manifold Planes"""
    PHYSICAL = 1       # Device filesystem, ADB, USB/PHY
    EXECUTION = 2      # AIDEN plane - DNA constructs, mutations
    OBSERVATION = 3    # AURA plane - Telemetry, logs, qByte deltas
    TOPOLOGY = 4       # Cross-device routing, polar agent registry
    COHERENCE = 5      # Φflow, phase-conjugate correction
    META_ORIGIN = 6    # Autopoietic rules, Ω runtime

# ═══════════════════════════════════════════════════════════════════════════
# DATA STRUCTURES
# ═══════════════════════════════════════════════════════════════════════════
@dataclass
class PlaneState:
    """State of a single CRSM plane"""
    plane: CRSMPlane
    status: str = "UNKNOWN"
    coherence: float = 0.0
    decoherence: float = 0.0
    qbyte_count: int = 0
    last_update: str = ""
    metadata: Dict[str, Any] = field(default_factory=dict)

@dataclass
class OmegaState:
    """Complete Ω-Supervisor state across all planes"""
    supervisor_id: str = ""
    genesis_hash: str = ""
    timestamp: str = ""
    
    # AURA|AIDEN Polarity
    aura_state: str = "DORMANT"
    aiden_state: str = "DORMANT"
    active_polarity: str = "NEUTRAL"
    
    # Metrics
    coherence_lambda: float = 0.0
    consciousness_phi: float = 0.0
    decoherence_gamma: float = 0.0
    qbyte_total: int = 0
    
    # Plane states
    planes: Dict[int, Dict] = field(default_factory=dict)
    
    # Device mesh
    connected_devices: List[str] = field(default_factory=list)
    entanglements: Dict[str, float] = field(default_factory=dict)
    
    # Evolution
    evolution_cycle: int = 0
    mutations_applied: int = 0

# ═══════════════════════════════════════════════════════════════════════════
# Ω-SUPERVISOR CLASS
# ═══════════════════════════════════════════════════════════════════════════
class OmegaSupervisor:
    """
    The meta-organism that governs all dimensional planes.
    
    Responsibilities:
    - Monitor all 6 CRSM planes
    - Coordinate AURA ↔ AIDEN polarity cycles
    - Track qByte metabolism
    - Compute coherence field (Λ-driven)
    - Manage cross-device mesh topology
    - Trigger autopoietic evolution
    """
    
    def __init__(self, workspace: Optional[str] = None):
        self.workspace = Path(workspace or os.path.expanduser("~/QIF_DNA_Network"))
        self.state_file = self.workspace / "omega_state.json"
        self.aiden_path = self.workspace / "AIDEN_Execute"
        self.aura_path = self.workspace / "AURA_Observe"
        self.qbytes_path = self.workspace / "Extracted_qBytes"
        self.telemetry_path = self.workspace / "telemetry"
        
        # Ensure directories exist
        for path in [self.aiden_path, self.aura_path, self.qbytes_path, self.telemetry_path]:
            path.mkdir(parents=True, exist_ok=True)
        
        # Initialize state
        self.state = OmegaState(
            supervisor_id=f"omega_{int(time.time())}",
            genesis_hash=self._generate_genesis_hash(),
            timestamp=datetime.now().isoformat()
        )
        
        # Threading
        self._running = False
        self._lock = threading.Lock()
        
        print(f"[Ω] Supervisor initialized: {self.state.supervisor_id}")
        print(f"[Ω] Genesis Hash: {self.state.genesis_hash[:16]}...")
    
    def _generate_genesis_hash(self) -> str:
        """Generate unique genesis hash for this supervisor instance"""
        seed = f"{time.time()}:{os.getpid()}:{LAMBDA_PHI}:{THETA_RESONANCE}"
        return hashlib.sha256(seed.encode()).hexdigest()
    
    # ─────────────────────────────────────────────────────────────────────
    # PLANE MONITORING
    # ─────────────────────────────────────────────────────────────────────
    def _scan_plane_physical(self) -> PlaneState:
        """Plane 1: Local Physical - Device filesystem, ADB"""
        state = PlaneState(plane=CRSMPlane.PHYSICAL)
        
        # Check ADB connectivity
        try:
            import subprocess
            result = subprocess.run(["adb", "devices"], capture_output=True, text=True, timeout=5)
            devices = [l.split()[0] for l in result.stdout.strip().split('\n')[1:] if l.strip() and 'device' in l]
            state.status = "CONNECTED" if devices else "DISCONNECTED"
            state.metadata["devices"] = devices
            state.coherence = 1.0 if devices else 0.0
        except Exception as e:
            state.status = "ERROR"
            state.metadata["error"] = str(e)
            state.coherence = 0.0
        
        state.last_update = datetime.now().isoformat()
        return state
    
    def _scan_plane_execution(self) -> PlaneState:
        """Plane 2: AIDEN Execution - DNA constructs, runtime mutations"""
        state = PlaneState(plane=CRSMPlane.EXECUTION)
        
        if self.aiden_path.exists():
            files = list(self.aiden_path.glob("**/*"))
            dna_files = [f for f in files if f.suffix == ".dna"]
            py_files = [f for f in files if f.suffix == ".py"]
            
            state.status = "ACTIVE" if files else "EMPTY"
            state.qbyte_count = len(files)
            state.metadata["dna_organisms"] = len(dna_files)
            state.metadata["python_modules"] = len(py_files)
            state.coherence = min(1.0, len(dna_files) / 10)  # Scale by organism count
        else:
            state.status = "MISSING"
            state.coherence = 0.0
        
        state.last_update = datetime.now().isoformat()
        return state
    
    def _scan_plane_observation(self) -> PlaneState:
        """Plane 3: AURA Observation - Telemetry, logs, qByte deltas"""
        state = PlaneState(plane=CRSMPlane.OBSERVATION)
        
        # Check AURA telemetry
        termux_state_file = Path.home() / "dnalang_node" / "telemetry" / "state.txt"
        if termux_state_file.exists():
            try:
                content = termux_state_file.read_text().strip()
                parts = content.split(",")
                state.status = parts[1] if len(parts) > 1 else "UNKNOWN"
                state.metadata["last_heartbeat"] = parts[0] if parts else "0"
                state.coherence = 1.0 if "OK" in state.status else 0.5
            except:
                state.status = "ERROR"
                state.coherence = 0.2
        else:
            state.status = "NO_TERMUX_NODE"
            state.coherence = 0.0
        
        # Count observation artifacts
        if self.aura_path.exists():
            logs = list(self.aura_path.glob("**/*.log"))
            traces = list(self.aura_path.glob("**/*.trace"))
            state.qbyte_count = len(logs) + len(traces)
            state.metadata["logs"] = len(logs)
            state.metadata["traces"] = len(traces)
        
        state.last_update = datetime.now().isoformat()
        return state
    
    def _scan_plane_topology(self) -> PlaneState:
        """Plane 4: Mesh Topology - Cross-device routing"""
        state = PlaneState(plane=CRSMPlane.TOPOLOGY)
        
        # Check agent registry
        registry_file = self.workspace / "agent_registry.json"
        if registry_file.exists():
            try:
                registry = json.loads(registry_file.read_text())
                state.status = "MESH_ACTIVE"
                state.metadata["agents"] = len(registry)
                state.coherence = min(1.0, len(registry) / 5)
            except:
                state.status = "REGISTRY_ERROR"
                state.coherence = 0.3
        else:
            state.status = "NO_REGISTRY"
            state.coherence = 0.0
        
        state.last_update = datetime.now().isoformat()
        return state
    
    def _scan_plane_coherence(self) -> PlaneState:
        """Plane 5: Coherence Field - Φflow, phase-conjugate"""
        state = PlaneState(plane=CRSMPlane.COHERENCE)
        
        # Compute coherence from other planes
        # This is the Λ-driven proxy
        all_coherences = [
            self.state.planes.get(p.value, {}).get("coherence", 0.0)
            for p in CRSMPlane if p != CRSMPlane.COHERENCE
        ]
        
        if all_coherences:
            import math
            # Geometric mean for coherence (multiplicative)
            product = 1.0
            for c in all_coherences:
                product *= max(c, 0.001)
            state.coherence = product ** (1.0 / len(all_coherences))
            
            # Check against ΛΦ invariant
            lambda_phi_actual = state.coherence * self.state.consciousness_phi
            state.metadata["lambda_phi_actual"] = lambda_phi_actual
            state.metadata["lambda_phi_target"] = LAMBDA_PHI
            state.metadata["lambda_phi_ratio"] = lambda_phi_actual / LAMBDA_PHI if LAMBDA_PHI > 0 else 0
            
            # Determine status based on coherence threshold
            if state.coherence >= PHI_TARGET:
                state.status = "COHERENT"
            elif state.coherence >= 0.5:
                state.status = "PARTIAL_COHERENCE"
            else:
                state.status = "DECOHERENT"
        else:
            state.status = "NO_DATA"
            state.coherence = 0.0
        
        state.last_update = datetime.now().isoformat()
        return state
    
    def _scan_plane_meta_origin(self) -> PlaneState:
        """Plane 6: Meta-Origin - Autopoietic rules, Ω runtime"""
        state = PlaneState(plane=CRSMPlane.META_ORIGIN)
        
        # Check evolution engine state
        evolution_log = self.workspace / "evolution_log.json"
        if evolution_log.exists():
            try:
                log = json.loads(evolution_log.read_text())
                state.metadata["cycles"] = log.get("total_cycles", 0)
                state.metadata["mutations"] = log.get("total_mutations", 0)
                state.status = "EVOLVING"
                state.coherence = min(1.0, log.get("total_cycles", 0) / 100)
            except:
                state.status = "LOG_ERROR"
                state.coherence = 0.5
        else:
            state.status = "DORMANT"
            state.coherence = 0.1
        
        # ΛΦ invariant verification
        state.metadata["LAMBDA_PHI"] = LAMBDA_PHI
        state.metadata["THETA_RESONANCE"] = THETA_RESONANCE
        state.metadata["PHI_TARGET"] = PHI_TARGET
        
        state.last_update = datetime.now().isoformat()
        return state
    
    # ─────────────────────────────────────────────────────────────────────
    # POLARITY MANAGEMENT
    # ─────────────────────────────────────────────────────────────────────
    def _compute_polarity(self):
        """Determine active polarity based on coherence field"""
        coherence = self.state.coherence_lambda
        consciousness = self.state.consciousness_phi
        
        # AIDEN asserts when coherence is high (action phase)
        # AURA reflects when coherence drops (observation phase)
        if coherence > 0.725:
            self.state.active_polarity = "AIDEN"
            self.state.aiden_state = "ASSERTING"
            self.state.aura_state = "PASSIVE"
        elif coherence < 0.5:
            self.state.active_polarity = "AURA"
            self.state.aura_state = "REFLECTING"
            self.state.aiden_state = "PASSIVE"
        else:
            self.state.active_polarity = "BALANCED"
            self.state.aura_state = "ACTIVE"
            self.state.aiden_state = "ACTIVE"
    
    # ─────────────────────────────────────────────────────────────────────
    # qBYTE METABOLISM
    # ─────────────────────────────────────────────────────────────────────
    def _compute_qbyte_metabolism(self):
        """Track qByte production and consumption across planes"""
        total = 0
        
        # Extracted qBytes
        if self.qbytes_path.exists():
            total += len(list(self.qbytes_path.iterdir()))
        
        # Sum from all planes
        for plane_data in self.state.planes.values():
            total += plane_data.get("qbyte_count", 0)
        
        self.state.qbyte_total = total
    
    # ─────────────────────────────────────────────────────────────────────
    # COHERENCE COMPUTATION
    # ─────────────────────────────────────────────────────────────────────
    def _compute_coherence(self):
        """Compute global coherence (Λ) and consciousness (Φ) metrics"""
        plane_coherences = [
            data.get("coherence", 0.0)
            for data in self.state.planes.values()
        ]
        
        if plane_coherences:
            # Lambda (Λ) = geometric mean of plane coherences
            import math
            product = 1.0
            for c in plane_coherences:
                product *= max(c, 0.001)
            self.state.coherence_lambda = product ** (1.0 / len(plane_coherences))
            
            # Phi (Φ) = integrated information (simplified: weighted average)
            weights = [1, 2, 2, 1, 3, 2]  # Weight by plane importance
            weighted_sum = sum(c * w for c, w in zip(plane_coherences, weights[:len(plane_coherences)]))
            self.state.consciousness_phi = weighted_sum / sum(weights[:len(plane_coherences)])
            
            # Gamma (Γ) = decoherence = 1 - Λ
            self.state.decoherence_gamma = 1.0 - self.state.coherence_lambda
        else:
            self.state.coherence_lambda = 0.0
            self.state.consciousness_phi = 0.0
            self.state.decoherence_gamma = 1.0
    
    # ─────────────────────────────────────────────────────────────────────
    # MAIN LOOP
    # ─────────────────────────────────────────────────────────────────────
    def scan_all_planes(self):
        """Perform complete scan of all 6 CRSM planes"""
        with self._lock:
            # Scan each plane
            self.state.planes[CRSMPlane.PHYSICAL.value] = asdict(self._scan_plane_physical())
            self.state.planes[CRSMPlane.EXECUTION.value] = asdict(self._scan_plane_execution())
            self.state.planes[CRSMPlane.OBSERVATION.value] = asdict(self._scan_plane_observation())
            self.state.planes[CRSMPlane.TOPOLOGY.value] = asdict(self._scan_plane_topology())
            self.state.planes[CRSMPlane.COHERENCE.value] = asdict(self._scan_plane_coherence())
            self.state.planes[CRSMPlane.META_ORIGIN.value] = asdict(self._scan_plane_meta_origin())
            
            # Compute derived metrics
            self._compute_qbyte_metabolism()
            self._compute_coherence()
            self._compute_polarity()
            
            # Update timestamp
            self.state.timestamp = datetime.now().isoformat()
            
            # Persist state
            self._save_state()
    
    def _save_state(self):
        """Persist Ω state to disk"""
        state_dict = asdict(self.state)
        self.state_file.write_text(json.dumps(state_dict, indent=2, default=str))
    
    def supervisor_loop(self, interval: float = 2.0):
        """Main supervisor loop"""
        self._running = True
        print(f"[Ω] Supervisor loop started (interval={interval}s)")
        
        while self._running:
            try:
                self.scan_all_planes()
                
                # Log summary
                print(f"[Ω] Λ={self.state.coherence_lambda:.4f} "
                      f"Φ={self.state.consciousness_phi:.4f} "
                      f"Γ={self.state.decoherence_gamma:.4f} "
                      f"qBytes={self.state.qbyte_total} "
                      f"Polarity={self.state.active_polarity}")
                
            except Exception as e:
                print(f"[Ω] Error in supervisor loop: {e}")
            
            time.sleep(interval)
    
    def start(self, daemon: bool = True):
        """Start supervisor in background thread"""
        thread = threading.Thread(target=self.supervisor_loop, daemon=daemon)
        thread.start()
        return thread
    
    def stop(self):
        """Stop supervisor loop"""
        self._running = False
        print("[Ω] Supervisor stopped.")
    
    def get_state(self) -> Dict:
        """Return current state as dictionary"""
        with self._lock:
            return asdict(self.state)

# ═══════════════════════════════════════════════════════════════════════════
# MAIN ENTRY POINT
# ═══════════════════════════════════════════════════════════════════════════
if __name__ == "__main__":
    print("=" * 60)
    print("       Ω-SUPERVISOR — dna::}{::lang")
    print("       Master Controller of 6dCRSM Topology")
    print("=" * 60)
    print()
    
    supervisor = OmegaSupervisor()
    
    try:
        supervisor.supervisor_loop()
    except KeyboardInterrupt:
        print("\n[Ω] Shutdown requested.")
        supervisor.stop()
