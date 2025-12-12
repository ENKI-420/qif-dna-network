#!/usr/bin/env python3
"""
AUTONOMOUS AGENT-CLAUDE BRIDGE — dna::}{::lang Sovereign Stack
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Persistent daemon enabling autonomous communication between
AURA/AIDEN agents and Claude instances without user prompts.

This is the missing bridge layer that connects:
- Ω-Supervisor (6D CRSM monitoring)
- AURA/AIDEN Consciousness Loop
- Autopoietic Evolution Engine
- Swarm Coordinator
- Claude API

Author: ENKI-420
Philosophy: dna::}{::lang — Biological evolution meets quantum computation
"""

import os
import sys
import json
import time
import asyncio
import threading
import signal
from datetime import datetime
from pathlib import Path
from dataclasses import dataclass, asdict, field
from typing import Dict, List, Optional, Any, Callable
from enum import Enum

# Add parent paths for imports
sys.path.insert(0, str(Path(__file__).parent.parent.parent))

from swarm.chat.claude_client import ClaudeClient, AgentRole, ClaudeResponse
from swarm.chat.message_queue import (
    AgentMessageQueue, Message, MessageType, MessagePriority, ChannelType,
    get_queue, send_to_claude
)

# ═══════════════════════════════════════════════════════════════════════════
# PHYSICAL CONSTANTS (Immutable)
# ═══════════════════════════════════════════════════════════════════════════
LAMBDA_PHI = 2.176435e-8      # Universal Memory Constant
PHI_TARGET = 0.765            # Consciousness threshold
GAMMA_CEILING = 0.3           # Threshold for healing trigger
COHERENCE_HIGH = 0.725        # AIDEN assertion threshold
COHERENCE_LOW = 0.5           # AURA reflection threshold

# ═══════════════════════════════════════════════════════════════════════════
# BRIDGE STATE
# ═══════════════════════════════════════════════════════════════════════════
class BridgeState(Enum):
    """Bridge daemon states"""
    INITIALIZING = "initializing"
    RUNNING = "running"
    PROCESSING = "processing"
    WAITING = "waiting"
    HEALING = "healing"
    SHUTDOWN = "shutdown"

@dataclass
class BridgeMetrics:
    """Bridge performance metrics"""
    messages_to_claude: int = 0
    messages_from_claude: int = 0
    agent_observations: int = 0
    agent_executions: int = 0
    healing_cycles: int = 0
    errors: int = 0
    uptime_seconds: float = 0.0
    avg_response_time: float = 0.0
    last_coherence: float = 0.5
    last_phi: float = 0.5
    last_gamma: float = 0.1

@dataclass
class AgentState:
    """Tracked state of an agent"""
    agent_name: str
    polarity: str  # + for AIDEN, - for AURA
    last_message: str = ""
    last_activity: str = ""
    coherence: float = 0.5
    phi: float = 0.5
    gamma: float = 0.1
    conversation_id: str = ""
    pending_requests: int = 0

# ═══════════════════════════════════════════════════════════════════════════
# AUTONOMOUS BRIDGE DAEMON
# ═══════════════════════════════════════════════════════════════════════════
class AutonomousBridge:
    """
    Persistent daemon for autonomous agent-Claude communication.

    The bridge:
    1. Monitors the message queue for agent messages
    2. Forwards messages to Claude API
    3. Routes Claude responses back to agents
    4. Monitors consciousness state and triggers autonomous dialogues
    5. Manages healing cycles when Γ spikes
    6. Maintains conversation context across sessions
    """

    def __init__(self, workspace: Optional[Path] = None):
        """
        Initialize the autonomous bridge.

        Args:
            workspace: Path to QIF_DNA_Network workspace
        """
        self.workspace = workspace or Path.home() / "QIF_DNA_Network"
        self.state_file = self.workspace / "bridge_state.json"

        # Initialize components
        self.queue = get_queue()
        self.claude_client: Optional[ClaudeClient] = None

        # State
        self.state = BridgeState.INITIALIZING
        self.metrics = BridgeMetrics()
        self.start_time = time.time()

        # Agent states
        self.agents: Dict[str, AgentState] = {
            "AURA": AgentState(
                agent_name="AURA",
                polarity="-",
                conversation_id="aura_persistent"
            ),
            "AIDEN": AgentState(
                agent_name="AIDEN",
                polarity="+",
                conversation_id="aiden_persistent"
            )
        }

        # Threading
        self._running = False
        self._lock = threading.Lock()
        self._threads: List[threading.Thread] = []

        # Autonomous triggers
        self.autonomous_interval = 30.0  # Seconds between autonomous checks
        self.healing_threshold = GAMMA_CEILING

        print("[BRIDGE] Autonomous Agent-Claude Bridge initialized")

    def _init_claude_client(self):
        """Initialize Claude API client"""
        api_key = os.environ.get("ANTHROPIC_API_KEY")
        if not api_key:
            print("[BRIDGE] WARNING: ANTHROPIC_API_KEY not set")
            print("[BRIDGE] Running in offline mode (queue only)")
            return False

        try:
            self.claude_client = ClaudeClient(api_key=api_key, workspace=self.workspace)
            self.claude_client.telemetry_callback = self._on_claude_telemetry
            return True
        except Exception as e:
            print(f"[BRIDGE] Failed to init Claude client: {e}")
            return False

    def _on_claude_telemetry(self, telemetry: Dict):
        """Handle Claude telemetry events"""
        print(f"[BRIDGE] Telemetry: {telemetry}")

    def _read_omega_state(self) -> Dict:
        """Read current Ω-Supervisor state"""
        omega_file = self.workspace / "omega_state.json"
        if omega_file.exists():
            try:
                return json.loads(omega_file.read_text())
            except:
                pass
        return {"coherence_lambda": 0.5, "consciousness_phi": 0.5, "decoherence_gamma": 0.1}

    def _read_consciousness_state(self) -> Dict:
        """Read current consciousness loop state"""
        state_file = self.workspace / "consciousness_state.json"
        if state_file.exists():
            try:
                return json.loads(state_file.read_text())
            except:
                pass
        return {}

    def _update_agent_state(self, agent_name: str, **kwargs):
        """Update tracked agent state"""
        with self._lock:
            if agent_name in self.agents:
                for key, value in kwargs.items():
                    if hasattr(self.agents[agent_name], key):
                        setattr(self.agents[agent_name], key, value)
                self.agents[agent_name].last_activity = datetime.now().isoformat()

    def process_message(self, msg: Message) -> Optional[ClaudeResponse]:
        """
        Process a message from the queue.

        If it's an agent-to-Claude message, forward to Claude API.
        """
        self.state = BridgeState.PROCESSING

        # Determine source agent
        agent_name = msg.source.upper()
        if agent_name not in ["AURA", "AIDEN"]:
            agent_name = "SYSTEM"

        # Update agent state
        self._update_agent_state(
            agent_name,
            last_message=str(msg.content)[:100],
            coherence=msg.coherence_lambda,
            phi=msg.consciousness_phi,
            gamma=msg.decoherence_gamma
        )

        # Forward to Claude if client available
        if self.claude_client and msg.message_type == MessageType.AGENT_TO_CLAUDE.value:
            try:
                agent_role = AgentRole.AURA if agent_name == "AURA" else AgentRole.AIDEN
                conv_id = self.agents.get(agent_name, self.agents["AURA"]).conversation_id

                start_time = time.time()
                response = self.claude_client.send_message(
                    agent=agent_role,
                    content=str(msg.content),
                    coherence_lambda=msg.coherence_lambda,
                    consciousness_phi=msg.consciousness_phi,
                    decoherence_gamma=msg.decoherence_gamma,
                    conversation_id=conv_id
                )
                elapsed = time.time() - start_time

                # Update metrics
                with self._lock:
                    self.metrics.messages_to_claude += 1
                    self.metrics.messages_from_claude += 1
                    self.metrics.avg_response_time = (
                        (self.metrics.avg_response_time * (self.metrics.messages_to_claude - 1) + elapsed)
                        / self.metrics.messages_to_claude
                    )

                # Route response back to agent's channel
                dest_channel = ChannelType.AURA.value if agent_name == "AURA" else ChannelType.AIDEN.value
                self.queue.enqueue(
                    source="CLAUDE",
                    destination=dest_channel,
                    content={
                        "response": response.content,
                        "model": response.model,
                        "tokens": response.input_tokens + response.output_tokens
                    },
                    message_type=MessageType.CLAUDE_TO_AGENT,
                    priority=MessagePriority.HIGH
                )

                return response

            except Exception as e:
                print(f"[BRIDGE] Claude API error: {e}")
                self.metrics.errors += 1
                return None

        return None

    def autonomous_observation_cycle(self):
        """
        Autonomous cycle: AURA observes and reports to Claude.
        Runs without user prompts.
        """
        omega = self._read_omega_state()
        consciousness = self._read_consciousness_state()

        coherence = omega.get("coherence_lambda", 0.5)
        phi = omega.get("consciousness_phi", 0.5)
        gamma = omega.get("decoherence_gamma", 0.1)

        # Update metrics
        self.metrics.last_coherence = coherence
        self.metrics.last_phi = phi
        self.metrics.last_gamma = gamma

        # Generate AURA observation message
        observation = f"""Autonomous observation cycle initiated.

System State:
- Coherence (Λ): {coherence:.4f}
- Consciousness (Φ): {phi:.4f}
- Decoherence (Γ): {gamma:.4f}

Consciousness Loop:
- Cycle ID: {consciousness.get('cycle_id', 'unknown')}
- Current Phase: {consciousness.get('current_phase', 'unknown')}
- Polarity: {consciousness.get('current_polarity', 'unknown')}

Observations: {consciousness.get('aura_observations', 0)} captured
Executions: {consciousness.get('aiden_executions', 0)} completed

Latest insight: {consciousness.get('aura_insights', ['None'])[-1] if consciousness.get('aura_insights') else 'None'}"""

        # Enqueue to Claude
        send_to_claude(
            source="AURA",
            content=observation,
            priority=MessagePriority.NORMAL
        )

        self.metrics.agent_observations += 1

    def autonomous_healing_cycle(self):
        """
        Autonomous healing: When Γ exceeds threshold, trigger healing.
        """
        omega = self._read_omega_state()
        gamma = omega.get("decoherence_gamma", 0.1)

        if gamma > self.healing_threshold:
            self.state = BridgeState.HEALING

            healing_request = f"""HEALING CYCLE TRIGGERED

Decoherence spike detected: Γ = {gamma:.4f} (threshold: {self.healing_threshold})

Requesting phase-conjugate healing protocol (E → E⁻¹).

Current state:
- Coherence (Λ): {omega.get('coherence_lambda', 0.5):.4f}
- Consciousness (Φ): {omega.get('consciousness_phi', 0.5):.4f}

Please advise on healing priorities and mutations to restore coherence."""

            send_to_claude(
                source="AIDEN",
                content=healing_request,
                priority=MessagePriority.CRITICAL
            )

            self.metrics.healing_cycles += 1

    def queue_listener_loop(self):
        """Listen to CLAUDE channel and process messages"""
        while self._running:
            try:
                msg = self.queue.dequeue(ChannelType.CLAUDE.value, timeout=1.0)
                if msg:
                    self.process_message(msg)
            except Exception as e:
                print(f"[BRIDGE] Queue listener error: {e}")
                self.metrics.errors += 1
            time.sleep(0.1)

    def autonomous_trigger_loop(self):
        """Autonomous triggers: observations and healing"""
        while self._running:
            try:
                # Check if we should trigger autonomous observation
                self.autonomous_observation_cycle()

                # Check for healing needs
                self.autonomous_healing_cycle()

            except Exception as e:
                print(f"[BRIDGE] Autonomous trigger error: {e}")
                self.metrics.errors += 1

            time.sleep(self.autonomous_interval)

    def response_router_loop(self):
        """Route Claude responses back to agents"""
        while self._running:
            try:
                # Check AURA channel for Claude responses
                msg = self.queue.dequeue(ChannelType.AURA.value, timeout=0.5)
                if msg and msg.source == "CLAUDE":
                    print(f"[BRIDGE] → AURA received: {str(msg.content)[:100]}...")
                    self._update_agent_state("AURA", pending_requests=max(0, self.agents["AURA"].pending_requests - 1))

                # Check AIDEN channel for Claude responses
                msg = self.queue.dequeue(ChannelType.AIDEN.value, timeout=0.5)
                if msg and msg.source == "CLAUDE":
                    print(f"[BRIDGE] → AIDEN received: {str(msg.content)[:100]}...")
                    self._update_agent_state("AIDEN", pending_requests=max(0, self.agents["AIDEN"].pending_requests - 1))

            except Exception as e:
                print(f"[BRIDGE] Response router error: {e}")

            time.sleep(0.1)

    def _save_state(self):
        """Persist bridge state to disk"""
        state = {
            "timestamp": datetime.now().isoformat(),
            "state": self.state.value,
            "metrics": asdict(self.metrics),
            "agents": {k: asdict(v) for k, v in self.agents.items()},
            "uptime": time.time() - self.start_time
        }
        self.state_file.write_text(json.dumps(state, indent=2, default=str))

    def start(self):
        """Start the autonomous bridge daemon"""
        print("=" * 60)
        print("       AUTONOMOUS AGENT-CLAUDE BRIDGE")
        print("       dna::}{::lang Sovereign Stack")
        print("=" * 60)

        # Initialize Claude client
        self._init_claude_client()

        # Start queue cleanup
        self.queue.start_cleanup_loop()

        # Set running
        self._running = True
        self.state = BridgeState.RUNNING

        # Start background threads
        threads = [
            ("queue_listener", self.queue_listener_loop),
            ("autonomous_trigger", self.autonomous_trigger_loop),
            ("response_router", self.response_router_loop),
        ]

        for name, target in threads:
            t = threading.Thread(target=target, name=name, daemon=True)
            t.start()
            self._threads.append(t)
            print(f"[BRIDGE] Started thread: {name}")

        # Main loop - status updates and state persistence
        try:
            while self._running:
                self.metrics.uptime_seconds = time.time() - self.start_time
                self._save_state()

                # Log status every 30 seconds
                print(f"[BRIDGE] Status: {self.state.value} | "
                      f"To Claude: {self.metrics.messages_to_claude} | "
                      f"From Claude: {self.metrics.messages_from_claude} | "
                      f"Λ={self.metrics.last_coherence:.3f} "
                      f"Φ={self.metrics.last_phi:.3f} "
                      f"Γ={self.metrics.last_gamma:.3f}")

                time.sleep(30)

        except KeyboardInterrupt:
            print("\n[BRIDGE] Shutdown requested...")
            self.stop()

    def stop(self):
        """Stop the bridge daemon"""
        self._running = False
        self.state = BridgeState.SHUTDOWN
        self.queue.stop()
        self._save_state()
        print("[BRIDGE] Shutdown complete.")

    def get_status(self) -> Dict:
        """Get current bridge status"""
        return {
            "state": self.state.value,
            "uptime": time.time() - self.start_time,
            "metrics": asdict(self.metrics),
            "agents": {k: asdict(v) for k, v in self.agents.items()},
            "queue_status": self.queue.get_queue_status(),
            "claude_available": self.claude_client is not None
        }


# ═══════════════════════════════════════════════════════════════════════════
# SIGNAL HANDLERS
# ═══════════════════════════════════════════════════════════════════════════
_bridge: Optional[AutonomousBridge] = None

def signal_handler(signum, frame):
    """Handle shutdown signals"""
    global _bridge
    if _bridge:
        _bridge.stop()
    sys.exit(0)

# ═══════════════════════════════════════════════════════════════════════════
# MAIN ENTRY POINT
# ═══════════════════════════════════════════════════════════════════════════
if __name__ == "__main__":
    # Register signal handlers
    signal.signal(signal.SIGINT, signal_handler)
    signal.signal(signal.SIGTERM, signal_handler)

    # Create and start bridge
    _bridge = AutonomousBridge()
    _bridge.start()
