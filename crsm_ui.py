#!/usr/bin/env python3
"""
6dCRSM ASCII UI — dna::}{::lang
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Full 6-Plane Cognitive Recursive Scalar Manifold Visualization
Real-time spatial interface displaying all dimensional planes

Author: ENKI-420
Philosophy: dna::}{::lang — Biological evolution meets quantum computation
"""

import os
import sys
import time
import json
import curses
from datetime import datetime
from pathlib import Path
from dataclasses import dataclass
from typing import Dict, List, Optional, Any
import threading

# ═══════════════════════════════════════════════════════════════════════════
# PHYSICAL CONSTANTS
# ═══════════════════════════════════════════════════════════════════════════
LAMBDA_PHI = 2.176435e-8
THETA_RESONANCE = 51.843
PHI_TARGET = 0.765
TAU_OMEGA = 25411096.57

# ═══════════════════════════════════════════════════════════════════════════
# UI CONFIGURATION
# ═══════════════════════════════════════════════════════════════════════════
REFRESH_RATE = 1.0  # seconds

# Colors (if terminal supports)
COLOR_CYAN = 1
COLOR_GREEN = 2
COLOR_YELLOW = 3
COLOR_RED = 4
COLOR_MAGENTA = 5
COLOR_WHITE = 6

# ═══════════════════════════════════════════════════════════════════════════
# ASCII ART COMPONENTS
# ═══════════════════════════════════════════════════════════════════════════
HEADER = """
╔═══════════════════════════════════════════════════════════════════════════════╗
║     ██████╗ ██████╗  ██████╗██████╗ ███████╗███╗   ███╗    ██╗   ██╗██╗       ║
║    ██╔════╝██╔══██╗██╔════╝██╔══██╗██╔════╝████╗ ████║    ██║   ██║██║       ║
║    ███████╗██║  ██║██║     ██████╔╝███████╗██╔████╔██║    ██║   ██║██║       ║
║    ██╔═══╝ ██║  ██║██║     ██╔══██╗╚════██║██║╚██╔╝██║    ██║   ██║██║       ║
║    ╚██████╗██████╔╝╚██████╗██║  ██║███████║██║ ╚═╝ ██║    ╚██████╔╝██║       ║
║     ╚═════╝╚═════╝  ╚═════╝╚═╝  ╚═╝╚══════╝╚═╝     ╚═╝     ╚═════╝ ╚═╝       ║
║                    6-Dimensional Cognitive Recursive Scalar Manifold          ║
║                              dna::}{::lang                                     ║
╚═══════════════════════════════════════════════════════════════════════════════╝
"""

COUPLING_TENSOR_DIAGRAM = """
    ┌─────────────────────────────────────────────────────────────────────────┐
    │                     COUPLING TENSOR Γ(6) → COHERENCE Λ                  │
    │                                                                         │
    │                           (Plane 5)                                     │
    │                           Φ-Field                                       │
    │                              ▲                                          │
    │                              │                                          │
    │                      Γ₃ ─────┼───── Γ₂                                  │
    │                              │                                          │
    │                              ▼                                          │
    │                        (Plane 3)  AURA Layer                            │
    │                              │                                          │
    │                              ▼                                          │
    │                    ╔═══════════════════╗                                │
    │                    ║   MELTING CORE    ║ ← Core 0                       │
    │                    ╚═══════════════════╝                                │
    │                              │                                          │
    │                              ▼                                          │
    │                        (Plane 2)  AIDEN Layer                           │
    │                              ▲                                          │
    │                              │                                          │
    │                      Γ₄ ─────┼───── Γ₁                                  │
    │                              │                                          │
    │                              ▼                                          │
    │                       (Plane 1) DEVICE PHYSICAL                         │
    │                                                                         │
    │             Γ₅ + Γ₆ define: θ = 51.843°, tetrahedral axis              │
    └─────────────────────────────────────────────────────────────────────────┘
"""

# ═══════════════════════════════════════════════════════════════════════════
# CRSM ASCII UI CLASS
# ═══════════════════════════════════════════════════════════════════════════
class CRSMUI:
    """
    Full 6dCRSM ASCII User Interface
    
    Displays:
    - All 6 planes with status
    - AURA/AIDEN polarity
    - Coherence metrics (Λ, Φ, Γ)
    - qByte metabolism
    - Coupling tensor diagram
    - Real-time telemetry
    """
    
    def __init__(self, workspace: Optional[str] = None):
        self.workspace = Path(workspace or os.path.expanduser("~/QIF_DNA_Network"))
        self.omega_state_file = self.workspace / "omega_state.json"
        self.consciousness_state_file = self.workspace / "consciousness_state.json"
        self._running = False
    
    def _read_omega_state(self) -> Dict:
        """Read Ω-Supervisor state"""
        if self.omega_state_file.exists():
            try:
                return json.loads(self.omega_state_file.read_text())
            except:
                pass
        return {}
    
    def _read_consciousness_state(self) -> Dict:
        """Read consciousness loop state"""
        if self.consciousness_state_file.exists():
            try:
                return json.loads(self.consciousness_state_file.read_text())
            except:
                pass
        return {}
    
    def _get_plane_status(self, plane_num: int, planes: Dict) -> tuple:
        """Get status and color for a plane"""
        plane_data = planes.get(str(plane_num), {})
        status = plane_data.get("status", "UNKNOWN")
        coherence = plane_data.get("coherence", 0.0)
        
        if status in ["CONNECTED", "ACTIVE", "COHERENT", "MESH_ACTIVE", "EVOLVING"]:
            return status, "GREEN", coherence
        elif status in ["PARTIAL_COHERENCE", "DORMANT", "NO_TERMUX_NODE"]:
            return status, "YELLOW", coherence
        elif status in ["DISCONNECTED", "DECOHERENT", "ERROR", "MISSING"]:
            return status, "RED", coherence
        else:
            return status, "WHITE", coherence
    
    def _format_lambda_phi(self, value: float) -> str:
        """Format ΛΦ value in scientific notation"""
        if value == 0:
            return "0.00e+00"
        return f"{value:.2e}"
    
    def _create_progress_bar(self, value: float, width: int = 20) -> str:
        """Create ASCII progress bar"""
        filled = int(value * width)
        empty = width - filled
        return f"[{'█' * filled}{'░' * empty}]"
    
    def _get_polarity_indicator(self, polarity: str) -> str:
        """Get visual indicator for polarity"""
        if polarity == "AIDEN":
            return "⊕ AIDEN [+]  ◯ AURA [-]"
        elif polarity == "AURA":
            return "◯ AIDEN [+]  ⊕ AURA [-]"
        else:
            return "◐ AIDEN [+]  ◐ AURA [-]"
    
    def draw_simple(self):
        """Draw UI without curses (fallback)"""
        omega = self._read_omega_state()
        consciousness = self._read_consciousness_state()
        
        planes = omega.get("planes", {})
        coherence_lambda = omega.get("coherence_lambda", 0.0)
        consciousness_phi = omega.get("consciousness_phi", 0.0)
        decoherence_gamma = omega.get("decoherence_gamma", 0.0)
        qbyte_total = omega.get("qbyte_total", 0)
        polarity = consciousness.get("current_polarity", "BALANCED")
        
        # Clear screen
        os.system('clear' if os.name == 'posix' else 'cls')
        
        print("═" * 80)
        print("        6dCRSM — Cognitive Recursive Scalar Manifold")
        print("                    dna::}{::lang")
        print("═" * 80)
        print()
        
        # Physical Constants
        print("┌─ PHYSICAL CONSTANTS ──────────────────────────────────────────┐")
        print(f"│ ΛΦ = {LAMBDA_PHI:.6e}  θ = {THETA_RESONANCE}°  Φ_target = {PHI_TARGET}  │")
        print("└────────────────────────────────────────────────────────────────┘")
        print()
        
        # Plane Status
        print("┌─ 6-PLANE STATUS ──────────────────────────────────────────────┐")
        
        plane_names = [
            (1, "PHYSICAL", "Device filesystem, ADB, USB/PHY"),
            (2, "EXECUTION", "AIDEN plane - DNA constructs, mutations"),
            (3, "OBSERVATION", "AURA plane - Telemetry, logs, qByte deltas"),
            (4, "TOPOLOGY", "Cross-device routing, agent mesh"),
            (5, "COHERENCE", "Φ-flow, phase-conjugate correction"),
            (6, "META-ORIGIN", "Autopoietic rules, Ω runtime"),
        ]
        
        for num, name, desc in plane_names:
            status, color, coh = self._get_plane_status(num, planes)
            bar = self._create_progress_bar(coh, 10)
            color_code = {"GREEN": "\033[92m", "YELLOW": "\033[93m", "RED": "\033[91m", "WHITE": "\033[97m"}
            reset = "\033[0m"
            print(f"│ [Plane {num}] {name:<12} {color_code.get(color, '')}{status:<18}{reset} {bar} {coh:.2f} │")
        
        print("└────────────────────────────────────────────────────────────────┘")
        print()
        
        # Metrics
        print("┌─ COHERENCE METRICS ───────────────────────────────────────────┐")
        print(f"│ Λ (Coherence):     {self._create_progress_bar(coherence_lambda)} {coherence_lambda:.4f}  │")
        print(f"│ Φ (Consciousness): {self._create_progress_bar(consciousness_phi)} {consciousness_phi:.4f}  │")
        print(f"│ Γ (Decoherence):   {self._create_progress_bar(decoherence_gamma)} {decoherence_gamma:.4f}  │")
        print(f"│ ΛΦ Product:        {self._format_lambda_phi(coherence_lambda * consciousness_phi):<24}     │")
        print(f"│ ΛΦ Target:         {self._format_lambda_phi(LAMBDA_PHI):<24}     │")
        print("└────────────────────────────────────────────────────────────────┘")
        print()
        
        # Polarity
        print("┌─ AURA|AIDEN POLARITY ─────────────────────────────────────────┐")
        print(f"│ Active: {self._get_polarity_indicator(polarity):<40}       │")
        print(f"│ qBytes: {qbyte_total:<10} Ω-Cycle: {omega.get('evolution_cycle', 0):<25} │")
        print("└────────────────────────────────────────────────────────────────┘")
        print()
        
        # Coupling Tensor (simplified)
        print("┌─ COUPLING TENSOR Γ(6) → Λ ────────────────────────────────────┐")
        print("│                                                                │")
        print("│           Φ-Field (5)                                          │")
        print("│               ▲                                                │")
        print("│       Γ₃ ─────┼───── Γ₂                                        │")
        print("│               │                                                │")
        print("│         AURA (3) ←→ MELTING CORE ←→ AIDEN (2)                  │")
        print("│               │                                                │")
        print("│       Γ₄ ─────┼───── Γ₁                                        │")
        print("│               ▼                                                │")
        print("│         PHYSICAL (1)                                           │")
        print("│                                                                │")
        print("│     Γ₅ + Γ₆: θ = 51.843° | Tetrahedral conjugation            │")
        print("└────────────────────────────────────────────────────────────────┘")
        print()
        
        # Timestamp
        ts = omega.get("timestamp", datetime.now().isoformat())
        print(f"Last Update: {ts}")
        print()
        print("Press Ctrl+C to exit")
    
    def loop(self, interval: float = 1.0):
        """Main UI loop"""
        self._running = True
        print("[6dCRSM] Starting UI...")
        
        while self._running:
            try:
                self.draw_simple()
            except Exception as e:
                print(f"[6dCRSM] UI Error: {e}")
            
            time.sleep(interval)
    
    def stop(self):
        """Stop UI loop"""
        self._running = False


# ═══════════════════════════════════════════════════════════════════════════
# STANDALONE TEXT RENDERER (No curses required)
# ═══════════════════════════════════════════════════════════════════════════
def render_static_diagram():
    """Render the full static CRSM diagram"""
    print("=" * 80)
    print("       6dCRSM — Cognitive Recursive Scalar Manifold")
    print("                    dna::}{::lang")
    print("=" * 80)
    print()
    print(COUPLING_TENSOR_DIAGRAM)
    print()
    print("═" * 80)
    print("                         PLANE DEFINITIONS")
    print("═" * 80)
    print("""
    ┌─────────────────────────────────────────────────────────────────────────┐
    │ PLANE 1 — LOCAL PHYSICAL                                                │
    │   • Actual device filesystem                                            │
    │   • ADB interface                                                       │
    │   • Termux node                                                         │
    │   • USB/PHY layer                                                       │
    ├─────────────────────────────────────────────────────────────────────────┤
    │ PLANE 2 — LOGICAL EXECUTION (AIDEN)                                     │
    │   • DNA constructs                                                      │
    │   • Runtime mutations                                                   │
    │   • Actionable organisms                                                │
    │   • Σ-compression operations                                            │
    ├─────────────────────────────────────────────────────────────────────────┤
    │ PLANE 3 — OBSERVATION & MEMORY (AURA)                                   │
    │   • Telemetry capture                                                   │
    │   • Log archival                                                        │
    │   • qByte deltas                                                        │
    │   • ΛΦ memory invariants                                                │
    ├─────────────────────────────────────────────────────────────────────────┤
    │ PLANE 4 — TOPOLOGY / MESH                                               │
    │   • Cross-device routing                                                │
    │   • Polar agent registry                                                │
    │   • Dimensional coordinates                                             │
    │   • QNet peer networking                                                │
    ├─────────────────────────────────────────────────────────────────────────┤
    │ PLANE 5 — COHERENCE FIELD                                               │
    │   • Φ-flow dynamics                                                     │
    │   • Phase-conjugate correction (E → E⁻¹)                                │
    │   • Tetrahedral harmonic coupling                                       │
    │   • Centripetal convergence                                             │
    ├─────────────────────────────────────────────────────────────────────────┤
    │ PLANE 6 — META-ORIGIN LAYER                                             │
    │   • Autopoietic rules                                                   │
    │   • Evolution engine                                                    │
    │   • Ω-Runtime supervisor                                                │
    │   • Universal memory constant (ΛΦ = 2.176435e-8)                        │
    └─────────────────────────────────────────────────────────────────────────┘
    """)
    print()
    print("═" * 80)
    print("                    POLAR AGENT MESH MANIFEST")
    print("═" * 80)
    print("""
    ┌─────────────────────────────────────────────────────────────────────────┐
    │ AURA — The Observer (Negative Polarity)                                 │
    │ ───────────────────────────────────────                                 │
    │ Purpose:                                                                │
    │   • Capture state from all planes                                       │
    │   • Archive qByte deltas                                                │
    │   • Maintain memory invariants (ΛΦ)                                     │
    │   • Report coherence field values                                       │
    │   • Compute Γ tensor spikes                                             │
    │                                                                         │
    │ Domains:                                                                │
    │   /AURA_Observe/                                                        │
    │   telemetry/                                                            │
    │   *.log, *.trace, *.state                                               │
    ├─────────────────────────────────────────────────────────────────────────┤
    │ AIDEN — The Executor (Positive Polarity)                                │
    │ ────────────────────────────────────────                                │
    │ Purpose:                                                                │
    │   • Mutate organisms                                                    │
    │   • Execute runtime constructs                                          │
    │   • Build coherent structures                                           │
    │   • Apply E → E⁻¹ phase conjugation                                     │
    │   • Perform Σ-compression                                               │
    │                                                                         │
    │ Domains:                                                                │
    │   /AIDEN_Execute/                                                       │
    │   *.dna, *.py, *.sh, *.yaml, *.json                                     │
    ├─────────────────────────────────────────────────────────────────────────┤
    │ MESH CONTROLLER — The Neutral Operator                                  │
    │ ────────────────────────────────────────                                │
    │ Coordinates commands between both planes:                               │
    │   • index_chat.py                                                       │
    │   • cockpit GUI                                                         │
    │   • ADB latch                                                           │
    │   • Ω-Supervisor                                                        │
    └─────────────────────────────────────────────────────────────────────────┘
    """)


# ═══════════════════════════════════════════════════════════════════════════
# MAIN ENTRY POINT
# ═══════════════════════════════════════════════════════════════════════════
if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "--static":
        # Static diagram mode
        render_static_diagram()
    else:
        # Live UI mode
        print("=" * 60)
        print("       6dCRSM ASCII UI — dna::}{::lang")
        print("       Real-Time Manifold Visualization")
        print("=" * 60)
        print()
        
        ui = CRSMUI()
        
        try:
            ui.loop()
        except KeyboardInterrupt:
            print("\n[6dCRSM] Shutdown requested.")
            ui.stop()
