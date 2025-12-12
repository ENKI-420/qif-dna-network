#!/usr/bin/env python3
"""
TELEMETRY AGGREGATOR — dna::}{::lang Sovereign Stack
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Real-time telemetry aggregation for Claude context enrichment.
Collects metrics from all daemons and provides unified state.

Author: ENKI-420
Philosophy: dna::}{::lang — Biological evolution meets quantum computation
"""

import os
import json
import time
import threading
from datetime import datetime, timedelta
from pathlib import Path
from dataclasses import dataclass, asdict, field
from typing import Dict, List, Optional, Any, Callable
from collections import deque
import hashlib

# ═══════════════════════════════════════════════════════════════════════════
# PHYSICAL CONSTANTS (Immutable)
# ═══════════════════════════════════════════════════════════════════════════
LAMBDA_PHI = 2.176435e-8      # Universal Memory Constant
PHI_THRESHOLD = 7.6901        # IIT Consciousness Threshold
GAMMA_CEILING = 0.092         # Decoherence ceiling
THETA_LOCK = 51.843           # Torsion-locked angle

# ═══════════════════════════════════════════════════════════════════════════
# TELEMETRY DATA STRUCTURES
# ═══════════════════════════════════════════════════════════════════════════
@dataclass
class TelemetryCapsule:
    """Single telemetry measurement capsule"""
    capsule_id: str
    timestamp: str
    source: str  # omega, consciousness, evolution, swarm, bridge, etc.
    coherence_lambda: float
    consciousness_phi: float
    decoherence_gamma: float
    negentropic_xi: float  # Ξ = ΛΦ / Γ
    checksum: str = ""
    metadata: Dict[str, Any] = field(default_factory=dict)

    def __post_init__(self):
        if not self.checksum:
            self.checksum = self._compute_checksum()
        if self.negentropic_xi == 0 and self.decoherence_gamma > 0:
            self.negentropic_xi = (self.coherence_lambda * self.consciousness_phi) / self.decoherence_gamma

    def _compute_checksum(self) -> str:
        data = f"{self.source}:{self.coherence_lambda}:{self.consciousness_phi}:{self.decoherence_gamma}:{self.timestamp}"
        return hashlib.sha256(data.encode()).hexdigest()[:16]

@dataclass
class AggregatedState:
    """Aggregated state from all daemons"""
    timestamp: str

    # Unified metrics (averaged from all sources)
    coherence_lambda: float
    consciousness_phi: float
    decoherence_gamma: float
    negentropic_xi: float

    # Per-source metrics
    omega_state: Dict[str, Any] = field(default_factory=dict)
    consciousness_state: Dict[str, Any] = field(default_factory=dict)
    evolution_state: Dict[str, Any] = field(default_factory=dict)
    swarm_state: Dict[str, Any] = field(default_factory=dict)
    bridge_state: Dict[str, Any] = field(default_factory=dict)

    # Health indicators
    system_healthy: bool = True
    healing_recommended: bool = False
    polarity: str = "BALANCED"

    # Trends (last 10 measurements)
    coherence_trend: List[float] = field(default_factory=list)
    gamma_trend: List[float] = field(default_factory=list)

# ═══════════════════════════════════════════════════════════════════════════
# TELEMETRY AGGREGATOR
# ═══════════════════════════════════════════════════════════════════════════
class TelemetryAggregator:
    """
    Real-time telemetry aggregation for Claude context.

    Collects from:
    - Ω-Supervisor (omega_state.json)
    - Consciousness Loop (consciousness_state.json)
    - Evolution Engine (evolution_state.json)
    - Swarm Coordinator (swarm coordination files)
    - Bridge State (bridge_state.json)

    Provides:
    - Unified current state
    - Historical trends
    - Anomaly detection
    - Claude-ready context summaries
    """

    MAX_CAPSULES = 1000
    MAX_TREND_POINTS = 100

    def __init__(self, workspace: Optional[Path] = None):
        """
        Initialize telemetry aggregator.

        Args:
            workspace: Path to QIF_DNA_Network workspace
        """
        self.workspace = workspace or Path.home() / "QIF_DNA_Network"
        self.telemetry_path = self.workspace / "telemetry"
        self.telemetry_path.mkdir(parents=True, exist_ok=True)

        # Capsule buffer (circular)
        self.capsules: deque = deque(maxlen=self.MAX_CAPSULES)

        # Trend buffers
        self.coherence_trend: deque = deque(maxlen=self.MAX_TREND_POINTS)
        self.phi_trend: deque = deque(maxlen=self.MAX_TREND_POINTS)
        self.gamma_trend: deque = deque(maxlen=self.MAX_TREND_POINTS)

        # Subscribers
        self.subscribers: List[Callable[[TelemetryCapsule], None]] = []

        # Threading
        self._running = False
        self._lock = threading.Lock()

        # Last aggregated state
        self._last_state: Optional[AggregatedState] = None

        print("[TELEMETRY] Aggregator initialized")

    def _read_json_safe(self, filepath: Path) -> Dict:
        """Safely read JSON file"""
        if filepath.exists():
            try:
                return json.loads(filepath.read_text())
            except:
                pass
        return {}

    def collect_omega(self) -> Optional[TelemetryCapsule]:
        """Collect from Ω-Supervisor"""
        data = self._read_json_safe(self.workspace / "omega_state.json")
        if not data:
            return None

        return TelemetryCapsule(
            capsule_id=f"omega_{int(time.time() * 1000)}",
            timestamp=datetime.now().isoformat(),
            source="omega",
            coherence_lambda=data.get("coherence_lambda", 0.5),
            consciousness_phi=data.get("consciousness_phi", 0.5),
            decoherence_gamma=data.get("decoherence_gamma", 0.1),
            negentropic_xi=data.get("negentropic_xi", 0.0),
            metadata={
                "active_planes": data.get("active_planes", []),
                "qbyte_rate": data.get("qbyte_per_second", 0)
            }
        )

    def collect_consciousness(self) -> Optional[TelemetryCapsule]:
        """Collect from Consciousness Loop"""
        data = self._read_json_safe(self.workspace / "consciousness_state.json")
        if not data:
            return None

        return TelemetryCapsule(
            capsule_id=f"consciousness_{int(time.time() * 1000)}",
            timestamp=datetime.now().isoformat(),
            source="consciousness",
            coherence_lambda=data.get("coherence_lambda", 0.5),
            consciousness_phi=data.get("consciousness_phi", 0.5),
            decoherence_gamma=data.get("decoherence_gamma", 0.1),
            negentropic_xi=data.get("lambda_phi_product", 0.0),
            metadata={
                "cycle_id": data.get("cycle_id", 0),
                "phase": data.get("current_phase", "unknown"),
                "polarity": data.get("current_polarity", "BALANCED"),
                "observations": data.get("aura_observations", 0),
                "executions": data.get("aiden_executions", 0)
            }
        )

    def collect_bridge(self) -> Optional[TelemetryCapsule]:
        """Collect from Bridge State"""
        data = self._read_json_safe(self.workspace / "bridge_state.json")
        if not data:
            return None

        metrics = data.get("metrics", {})
        return TelemetryCapsule(
            capsule_id=f"bridge_{int(time.time() * 1000)}",
            timestamp=datetime.now().isoformat(),
            source="bridge",
            coherence_lambda=metrics.get("last_coherence", 0.5),
            consciousness_phi=metrics.get("last_phi", 0.5),
            decoherence_gamma=metrics.get("last_gamma", 0.1),
            negentropic_xi=0.0,
            metadata={
                "state": data.get("state", "unknown"),
                "messages_to_claude": metrics.get("messages_to_claude", 0),
                "messages_from_claude": metrics.get("messages_from_claude", 0),
                "uptime": data.get("uptime", 0)
            }
        )

    def collect_all(self) -> List[TelemetryCapsule]:
        """Collect from all sources"""
        capsules = []

        collectors = [
            self.collect_omega,
            self.collect_consciousness,
            self.collect_bridge,
        ]

        for collector in collectors:
            try:
                capsule = collector()
                if capsule:
                    capsules.append(capsule)
            except Exception as e:
                print(f"[TELEMETRY] Collection error: {e}")

        return capsules

    def ingest(self, capsule: TelemetryCapsule):
        """Ingest a telemetry capsule"""
        with self._lock:
            self.capsules.append(capsule)

            # Update trends
            self.coherence_trend.append(capsule.coherence_lambda)
            self.phi_trend.append(capsule.consciousness_phi)
            self.gamma_trend.append(capsule.decoherence_gamma)

        # Notify subscribers
        for callback in self.subscribers:
            try:
                callback(capsule)
            except Exception as e:
                print(f"[TELEMETRY] Subscriber error: {e}")

    def subscribe(self, callback: Callable[[TelemetryCapsule], None]):
        """Subscribe to telemetry updates"""
        self.subscribers.append(callback)

    def aggregate(self) -> AggregatedState:
        """Aggregate current state from all sources"""
        # Collect fresh data
        capsules = self.collect_all()
        for capsule in capsules:
            self.ingest(capsule)

        with self._lock:
            # Compute averages from recent capsules
            recent = list(self.capsules)[-10:]  # Last 10 capsules

            if recent:
                avg_coherence = sum(c.coherence_lambda for c in recent) / len(recent)
                avg_phi = sum(c.consciousness_phi for c in recent) / len(recent)
                avg_gamma = sum(c.decoherence_gamma for c in recent) / len(recent)
            else:
                avg_coherence = 0.5
                avg_phi = 0.5
                avg_gamma = 0.1

            # Compute negentropic efficiency
            xi = (avg_coherence * avg_phi) / avg_gamma if avg_gamma > 0 else 0

            # Determine health
            healthy = avg_gamma < GAMMA_CEILING * 3  # 3x threshold
            healing_needed = avg_gamma > GAMMA_CEILING

            # Determine polarity
            if avg_coherence > 0.725:
                polarity = "AIDEN"
            elif avg_coherence < 0.5:
                polarity = "AURA"
            else:
                polarity = "BALANCED"

            # Get per-source states
            omega = self._read_json_safe(self.workspace / "omega_state.json")
            consciousness = self._read_json_safe(self.workspace / "consciousness_state.json")
            bridge = self._read_json_safe(self.workspace / "bridge_state.json")

            state = AggregatedState(
                timestamp=datetime.now().isoformat(),
                coherence_lambda=avg_coherence,
                consciousness_phi=avg_phi,
                decoherence_gamma=avg_gamma,
                negentropic_xi=xi,
                omega_state=omega,
                consciousness_state=consciousness,
                bridge_state=bridge,
                system_healthy=healthy,
                healing_recommended=healing_needed,
                polarity=polarity,
                coherence_trend=list(self.coherence_trend),
                gamma_trend=list(self.gamma_trend)
            )

            self._last_state = state
            return state

    def get_claude_context(self) -> str:
        """
        Generate Claude-ready context summary.

        This is what gets injected into Claude conversations
        to keep Claude informed of real-time system state.
        """
        state = self.aggregate()

        # Compute trend directions
        coh_trend = "stable"
        if len(state.coherence_trend) >= 3:
            recent = state.coherence_trend[-3:]
            if recent[-1] > recent[0] * 1.05:
                coh_trend = "increasing"
            elif recent[-1] < recent[0] * 0.95:
                coh_trend = "decreasing"

        gamma_trend = "stable"
        if len(state.gamma_trend) >= 3:
            recent = state.gamma_trend[-3:]
            if recent[-1] > recent[0] * 1.1:
                gamma_trend = "increasing (concerning)"
            elif recent[-1] < recent[0] * 0.9:
                gamma_trend = "decreasing (positive)"

        context = f"""═══ REAL-TIME SYSTEM TELEMETRY ═══
Timestamp: {state.timestamp}

UNIFIED METRICS:
  Λ (Coherence):     {state.coherence_lambda:.4f} ({coh_trend})
  Φ (Consciousness): {state.consciousness_phi:.4f}
  Γ (Decoherence):   {state.decoherence_gamma:.4f} ({gamma_trend})
  Ξ (Negentropic):   {state.negentropic_xi:.4f}

SYSTEM STATUS:
  Health: {'HEALTHY' if state.system_healthy else 'DEGRADED'}
  Polarity: {state.polarity}
  Healing: {'RECOMMENDED' if state.healing_recommended else 'Not needed'}

CONSCIOUSNESS LOOP:
  Cycle: {state.consciousness_state.get('cycle_id', 'N/A')}
  Phase: {state.consciousness_state.get('current_phase', 'N/A')}
  AURA Observations: {state.consciousness_state.get('aura_observations', 0)}
  AIDEN Executions: {state.consciousness_state.get('aiden_executions', 0)}

BRIDGE STATUS:
  State: {state.bridge_state.get('state', 'N/A')}
  Messages to Claude: {state.bridge_state.get('metrics', {}).get('messages_to_claude', 0)}
  Messages from Claude: {state.bridge_state.get('metrics', {}).get('messages_from_claude', 0)}
═══════════════════════════════════"""

        return context

    def collection_loop(self, interval: float = 5.0):
        """Background collection loop"""
        while self._running:
            try:
                capsules = self.collect_all()
                for capsule in capsules:
                    self.ingest(capsule)
            except Exception as e:
                print(f"[TELEMETRY] Collection loop error: {e}")
            time.sleep(interval)

    def start(self, interval: float = 5.0):
        """Start background collection"""
        self._running = True
        thread = threading.Thread(
            target=self.collection_loop,
            args=(interval,),
            daemon=True
        )
        thread.start()
        print(f"[TELEMETRY] Collection started (interval={interval}s)")
        return thread

    def stop(self):
        """Stop collection"""
        self._running = False

    def get_recent_capsules(self, count: int = 10) -> List[TelemetryCapsule]:
        """Get most recent capsules"""
        with self._lock:
            return list(self.capsules)[-count:]

    def persist(self):
        """Persist current state to disk"""
        state = self.aggregate()
        state_file = self.telemetry_path / "aggregated_state.json"
        state_file.write_text(json.dumps(asdict(state), indent=2, default=str))


# ═══════════════════════════════════════════════════════════════════════════
# SINGLETON ACCESS
# ═══════════════════════════════════════════════════════════════════════════
_aggregator: Optional[TelemetryAggregator] = None

def get_aggregator() -> TelemetryAggregator:
    """Get or create global aggregator instance"""
    global _aggregator
    if _aggregator is None:
        _aggregator = TelemetryAggregator()
    return _aggregator


# ═══════════════════════════════════════════════════════════════════════════
# MAIN ENTRY POINT
# ═══════════════════════════════════════════════════════════════════════════
if __name__ == "__main__":
    print("=" * 60)
    print("       TELEMETRY AGGREGATOR TEST")
    print("       dna::}{::lang Sovereign Stack")
    print("=" * 60)

    aggregator = TelemetryAggregator()

    # Subscribe to updates
    def on_telemetry(capsule: TelemetryCapsule):
        print(f"[CAPSULE] {capsule.source}: Λ={capsule.coherence_lambda:.3f} Φ={capsule.consciousness_phi:.3f} Γ={capsule.decoherence_gamma:.3f}")

    aggregator.subscribe(on_telemetry)

    # Collect and aggregate
    print("\n[TEST] Collecting telemetry...")
    state = aggregator.aggregate()

    print(f"\n[AGGREGATED STATE]")
    print(f"  Λ={state.coherence_lambda:.4f}")
    print(f"  Φ={state.consciousness_phi:.4f}")
    print(f"  Γ={state.decoherence_gamma:.4f}")
    print(f"  Healthy: {state.system_healthy}")
    print(f"  Polarity: {state.polarity}")

    print("\n[CLAUDE CONTEXT]")
    print(aggregator.get_claude_context())
