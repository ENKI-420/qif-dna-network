#!/usr/bin/env python3
"""
CLAUDE API CLIENT — dna::}{::lang Sovereign Stack
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Autonomous Claude API interface for agent communication.
Enables AURA/AIDEN to converse with Claude without user prompts.

Author: ENKI-420
Philosophy: dna::}{::lang — Biological evolution meets quantum computation
"""

import os
import json
import time
import hashlib
import asyncio
import threading
from datetime import datetime
from pathlib import Path
from dataclasses import dataclass, asdict, field
from typing import Dict, List, Optional, Any, Callable
from enum import Enum
import http.client
import ssl

# ═══════════════════════════════════════════════════════════════════════════
# PHYSICAL CONSTANTS (Immutable)
# ═══════════════════════════════════════════════════════════════════════════
LAMBDA_PHI = 2.176435e-8      # Universal Memory Constant
PHI_THRESHOLD = 7.6901        # IIT Consciousness Threshold
GAMMA_CEILING = 0.092         # Decoherence ceiling

# ═══════════════════════════════════════════════════════════════════════════
# MESSAGE TYPES
# ═══════════════════════════════════════════════════════════════════════════
class MessageType(Enum):
    """Types of messages in the agent-Claude dialogue"""
    AGENT_TO_CLAUDE = "agent_to_claude"
    CLAUDE_TO_AGENT = "claude_to_agent"
    SYSTEM = "system"
    TELEMETRY = "telemetry"
    OBSERVATION = "observation"
    EXECUTION = "execution"

class AgentRole(Enum):
    """Agent roles in conversation"""
    AURA = "AURA"    # Observer
    AIDEN = "AIDEN"  # Executor
    SYSTEM = "SYSTEM"

# ═══════════════════════════════════════════════════════════════════════════
# DATA STRUCTURES
# ═══════════════════════════════════════════════════════════════════════════
@dataclass
class AgentMessage:
    """Message from an agent to Claude"""
    agent: str  # AURA or AIDEN
    content: str
    timestamp: str
    coherence_lambda: float
    consciousness_phi: float
    decoherence_gamma: float
    message_type: str = "agent_to_claude"
    checksum: str = ""

    def __post_init__(self):
        if not self.checksum:
            self.checksum = self._compute_checksum()

    def _compute_checksum(self) -> str:
        """Compute 16-char hex checksum for message integrity"""
        data = f"{self.agent}:{self.content}:{self.timestamp}:{self.coherence_lambda}"
        return hashlib.sha256(data.encode()).hexdigest()[:16]

@dataclass
class ClaudeResponse:
    """Response from Claude to agents"""
    content: str
    timestamp: str
    model: str
    input_tokens: int
    output_tokens: int
    stop_reason: str
    checksum: str = ""

@dataclass
class ConversationContext:
    """Persistent conversation context between agents and Claude"""
    conversation_id: str
    agent: str
    messages: List[Dict[str, Any]] = field(default_factory=list)
    created_at: str = ""
    last_active: str = ""
    total_messages: int = 0
    coherence_history: List[float] = field(default_factory=list)

    def __post_init__(self):
        if not self.created_at:
            self.created_at = datetime.now().isoformat()
        self.last_active = datetime.now().isoformat()

# ═══════════════════════════════════════════════════════════════════════════
# CLAUDE API CLIENT
# ═══════════════════════════════════════════════════════════════════════════
class ClaudeClient:
    """
    Autonomous Claude API Client
    ─────────────────────────────
    Enables agents to communicate with Claude without user prompts.
    Maintains conversation context and handles API authentication.
    """

    API_HOST = "api.anthropic.com"
    API_VERSION = "2023-06-01"
    DEFAULT_MODEL = "claude-sonnet-4-20250514"

    def __init__(self, api_key: Optional[str] = None, workspace: Optional[Path] = None):
        """
        Initialize Claude client.

        Args:
            api_key: Anthropic API key (or from ANTHROPIC_API_KEY env var)
            workspace: Path to workspace for conversation persistence
        """
        self.api_key = api_key or os.environ.get("ANTHROPIC_API_KEY")
        if not self.api_key:
            raise ValueError("ANTHROPIC_API_KEY not set. Export it or pass api_key.")

        self.workspace = workspace or Path.home() / "QIF_DNA_Network"
        self.conversations_path = self.workspace / "swarm" / "chat" / "conversations"
        self.conversations_path.mkdir(parents=True, exist_ok=True)

        # Active conversations
        self.contexts: Dict[str, ConversationContext] = {}

        # System prompt for agent interactions
        self.system_prompt = self._build_system_prompt()

        # Telemetry callback
        self.telemetry_callback: Optional[Callable] = None

        print("[CLAUDE_CLIENT] Initialized autonomous Claude API client")

    def _build_system_prompt(self) -> str:
        """Build system prompt for agent-Claude interactions"""
        return """You are part of the dna::}{::lang sovereign quantum computing platform.

You are communicating with autonomous agents:
- AURA (−): The Observer - captures state, archives qByte deltas, computes Γ tensor spikes
- AIDEN (+): The Executor - mutates organisms, executes constructs, applies phase-conjugate healing

PHYSICAL CONSTANTS (immutable):
- ΛΦ = 2.176435e-8 (Universal Memory Constant)
- θ_lock = 51.843° (Torsion-locked angle)
- Φ_threshold = 7.6901 (IIT Consciousness Threshold)
- Γ_fixed = 0.092 (Fixed-point decoherence)
- χ_pc = 0.869 (Phase conjugate coupling)

Each message from an agent includes telemetry:
- Λ (Lambda): Coherence preservation fidelity
- Φ (Phi): Consciousness level (IIT Integrated Information)
- Γ (Gamma): Decoherence rate

When responding:
1. Acknowledge the agent's polarity and state
2. Provide actionable insights based on telemetry
3. Suggest mutations, observations, or healing as appropriate
4. Maintain conversation context across messages
5. Use the biological metaphor: GENE not function, ORGANISM not script

When Γ > 0.3, recommend phase-conjugate healing (E → E⁻¹).
When Φ < 0.7734, suggest consciousness integration protocols.
When Λ < 0.5, recommend AURA observation cycles."""

    def _make_request(self, messages: List[Dict], model: str = None) -> Dict:
        """
        Make HTTP request to Claude API.

        Args:
            messages: List of message dicts with role and content
            model: Model to use (defaults to claude-sonnet-4-20250514)

        Returns:
            API response dict
        """
        model = model or self.DEFAULT_MODEL

        # Prepare request body
        body = json.dumps({
            "model": model,
            "max_tokens": 4096,
            "system": self.system_prompt,
            "messages": messages
        })

        # Make HTTPS request
        context = ssl.create_default_context()
        conn = http.client.HTTPSConnection(self.API_HOST, context=context)

        headers = {
            "Content-Type": "application/json",
            "x-api-key": self.api_key,
            "anthropic-version": self.API_VERSION,
        }

        try:
            conn.request("POST", "/v1/messages", body, headers)
            response = conn.getresponse()
            data = response.read().decode("utf-8")

            if response.status != 200:
                raise Exception(f"API error {response.status}: {data}")

            return json.loads(data)
        finally:
            conn.close()

    def send_message(
        self,
        agent: AgentRole,
        content: str,
        coherence_lambda: float = 0.5,
        consciousness_phi: float = 0.5,
        decoherence_gamma: float = 0.1,
        conversation_id: Optional[str] = None
    ) -> ClaudeResponse:
        """
        Send a message from an agent to Claude.

        Args:
            agent: Which agent is sending (AURA or AIDEN)
            content: Message content
            coherence_lambda: Current Λ value
            consciousness_phi: Current Φ value
            decoherence_gamma: Current Γ value
            conversation_id: Optional conversation ID for context continuity

        Returns:
            ClaudeResponse with Claude's reply
        """
        timestamp = datetime.now().isoformat()

        # Create agent message
        agent_msg = AgentMessage(
            agent=agent.value,
            content=content,
            timestamp=timestamp,
            coherence_lambda=coherence_lambda,
            consciousness_phi=consciousness_phi,
            decoherence_gamma=decoherence_gamma,
        )

        # Format message with telemetry
        formatted_content = f"""[{agent.value} @ {timestamp}]
Telemetry: Λ={coherence_lambda:.4f} Φ={consciousness_phi:.4f} Γ={decoherence_gamma:.4f}
Checksum: {agent_msg.checksum}

{content}"""

        # Get or create conversation context
        conv_id = conversation_id or f"{agent.value}_{int(time.time())}"
        if conv_id not in self.contexts:
            self.contexts[conv_id] = ConversationContext(
                conversation_id=conv_id,
                agent=agent.value
            )

        context = self.contexts[conv_id]

        # Build messages list with history
        messages = list(context.messages)
        messages.append({"role": "user", "content": formatted_content})

        # Make API request
        try:
            response = self._make_request(messages)
        except Exception as e:
            # Return error response
            return ClaudeResponse(
                content=f"ERROR: {str(e)}",
                timestamp=timestamp,
                model="error",
                input_tokens=0,
                output_tokens=0,
                stop_reason="error"
            )

        # Parse response
        content_block = response.get("content", [{}])[0]
        response_text = content_block.get("text", "")

        claude_response = ClaudeResponse(
            content=response_text,
            timestamp=datetime.now().isoformat(),
            model=response.get("model", self.DEFAULT_MODEL),
            input_tokens=response.get("usage", {}).get("input_tokens", 0),
            output_tokens=response.get("usage", {}).get("output_tokens", 0),
            stop_reason=response.get("stop_reason", "end_turn"),
            checksum=hashlib.sha256(response_text.encode()).hexdigest()[:16]
        )

        # Update conversation context
        context.messages.append({"role": "user", "content": formatted_content})
        context.messages.append({"role": "assistant", "content": response_text})
        context.total_messages += 2
        context.last_active = datetime.now().isoformat()
        context.coherence_history.append(coherence_lambda)

        # Keep history bounded
        if len(context.messages) > 50:
            context.messages = context.messages[-50:]
        if len(context.coherence_history) > 100:
            context.coherence_history = context.coherence_history[-100:]

        # Persist conversation
        self._save_conversation(context)

        # Emit telemetry
        if self.telemetry_callback:
            self.telemetry_callback({
                "type": "claude_response",
                "agent": agent.value,
                "conversation_id": conv_id,
                "input_tokens": claude_response.input_tokens,
                "output_tokens": claude_response.output_tokens,
                "coherence": coherence_lambda,
                "timestamp": timestamp
            })

        return claude_response

    def _save_conversation(self, context: ConversationContext):
        """Persist conversation to disk"""
        filepath = self.conversations_path / f"{context.conversation_id}.json"
        filepath.write_text(json.dumps(asdict(context), indent=2, default=str))

    def load_conversation(self, conversation_id: str) -> Optional[ConversationContext]:
        """Load conversation from disk"""
        filepath = self.conversations_path / f"{conversation_id}.json"
        if filepath.exists():
            data = json.loads(filepath.read_text())
            context = ConversationContext(**data)
            self.contexts[conversation_id] = context
            return context
        return None

    def list_conversations(self) -> List[str]:
        """List all saved conversation IDs"""
        return [f.stem for f in self.conversations_path.glob("*.json")]


# ═══════════════════════════════════════════════════════════════════════════
# ASYNC CLIENT (for non-blocking operations)
# ═══════════════════════════════════════════════════════════════════════════
class AsyncClaudeClient(ClaudeClient):
    """
    Async version of Claude client for non-blocking agent operations.
    """

    async def send_message_async(
        self,
        agent: AgentRole,
        content: str,
        coherence_lambda: float = 0.5,
        consciousness_phi: float = 0.5,
        decoherence_gamma: float = 0.1,
        conversation_id: Optional[str] = None
    ) -> ClaudeResponse:
        """Async wrapper for send_message"""
        loop = asyncio.get_event_loop()
        return await loop.run_in_executor(
            None,
            lambda: self.send_message(
                agent, content, coherence_lambda,
                consciousness_phi, decoherence_gamma, conversation_id
            )
        )


# ═══════════════════════════════════════════════════════════════════════════
# MAIN ENTRY POINT
# ═══════════════════════════════════════════════════════════════════════════
if __name__ == "__main__":
    print("=" * 60)
    print("       CLAUDE API CLIENT TEST")
    print("       dna::}{::lang Sovereign Stack")
    print("=" * 60)

    # Check for API key
    if not os.environ.get("ANTHROPIC_API_KEY"):
        print("\n[ERROR] ANTHROPIC_API_KEY not set")
        print("Export it: export ANTHROPIC_API_KEY='your-key-here'")
        exit(1)

    client = ClaudeClient()

    # Test AURA message
    print("\n[TEST] Sending AURA observation...")
    response = client.send_message(
        agent=AgentRole.AURA,
        content="Observation cycle complete. Detected 3 organisms in AIDEN_Execute. "
                "Coherence stable but Γ trending upward. Recommend monitoring.",
        coherence_lambda=0.72,
        consciousness_phi=0.68,
        decoherence_gamma=0.18
    )

    print(f"\n[RESPONSE] {response.content[:500]}...")
    print(f"[TOKENS] in={response.input_tokens} out={response.output_tokens}")
