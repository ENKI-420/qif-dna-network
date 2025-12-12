#!/usr/bin/env python3
"""
MESSAGE QUEUE — dna::}{::lang Sovereign Stack
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Thread-safe message queue for inter-daemon communication.
Enables autonomous agent-to-agent and agent-to-Claude messaging.

Author: ENKI-420
Philosophy: dna::}{::lang — Biological evolution meets quantum computation
"""

import os
import json
import time
import queue
import hashlib
import threading
from datetime import datetime
from pathlib import Path
from dataclasses import dataclass, asdict, field
from typing import Dict, List, Optional, Any, Callable, Set
from enum import Enum

# ═══════════════════════════════════════════════════════════════════════════
# PHYSICAL CONSTANTS (Immutable)
# ═══════════════════════════════════════════════════════════════════════════
LAMBDA_PHI = 2.176435e-8      # Universal Memory Constant
QUEUE_MAX_SIZE = 1000         # Max messages per queue
MESSAGE_TTL = 300             # Message time-to-live in seconds

# ═══════════════════════════════════════════════════════════════════════════
# MESSAGE TYPES
# ═══════════════════════════════════════════════════════════════════════════
class MessagePriority(Enum):
    """Message priority levels"""
    CRITICAL = 0   # Γ spikes, healing required
    HIGH = 1       # Agent requests, observations
    NORMAL = 2     # Regular communication
    LOW = 3        # Telemetry, logging
    BACKGROUND = 4 # Archives, cleanup

class MessageType(Enum):
    """Types of messages in the queue"""
    AGENT_TO_CLAUDE = "agent_to_claude"
    CLAUDE_TO_AGENT = "claude_to_agent"
    AGENT_TO_AGENT = "agent_to_agent"
    BROADCAST = "broadcast"
    TELEMETRY = "telemetry"
    COMMAND = "command"
    HEALING = "healing"
    OBSERVATION = "observation"
    EXECUTION = "execution"

class ChannelType(Enum):
    """Communication channels"""
    AURA = "aura"          # Observer channel
    AIDEN = "aiden"        # Executor channel
    CLAUDE = "claude"      # Claude API channel
    SYSTEM = "system"      # System messages
    SWARM = "swarm"        # Swarm coordination
    TELEMETRY = "telemetry"# Telemetry stream

# ═══════════════════════════════════════════════════════════════════════════
# MESSAGE DATA STRUCTURES
# ═══════════════════════════════════════════════════════════════════════════
@dataclass
class Message:
    """Queued message for inter-daemon communication"""
    id: str
    source: str           # Sender (AURA, AIDEN, CLAUDE, etc.)
    destination: str      # Receiver channel
    message_type: str
    content: Any
    priority: int = 2
    timestamp: str = ""
    expires_at: float = 0.0
    coherence_lambda: float = 0.5
    consciousness_phi: float = 0.5
    decoherence_gamma: float = 0.1
    checksum: str = ""

    def __post_init__(self):
        if not self.timestamp:
            self.timestamp = datetime.now().isoformat()
        if not self.expires_at:
            self.expires_at = time.time() + MESSAGE_TTL
        if not self.checksum:
            self.checksum = self._compute_checksum()

    def _compute_checksum(self) -> str:
        """Compute 16-char hex checksum for message integrity"""
        data = f"{self.source}:{self.destination}:{self.content}:{self.timestamp}"
        return hashlib.sha256(data.encode()).hexdigest()[:16]

    def is_expired(self) -> bool:
        """Check if message has expired"""
        return time.time() > self.expires_at

    def __lt__(self, other):
        """Compare by priority for priority queue"""
        return self.priority < other.priority

# ═══════════════════════════════════════════════════════════════════════════
# MESSAGE QUEUE
# ═══════════════════════════════════════════════════════════════════════════
class AgentMessageQueue:
    """
    Thread-safe message queue for autonomous agent communication.

    Features:
    - Priority-based message ordering
    - Multiple channels (AURA, AIDEN, CLAUDE, SWARM)
    - Pub/sub subscription model
    - Message persistence
    - Automatic expiration
    - Telemetry emission
    """

    def __init__(self, workspace: Optional[Path] = None):
        """
        Initialize message queue.

        Args:
            workspace: Path to workspace for message persistence
        """
        self.workspace = workspace or Path.home() / "QIF_DNA_Network"
        self.queue_path = self.workspace / "swarm" / "chat" / "queues"
        self.queue_path.mkdir(parents=True, exist_ok=True)

        # Per-channel queues (priority queues)
        self.channels: Dict[str, queue.PriorityQueue] = {}

        # Subscribers: channel -> list of callbacks (must init before _init_channels)
        self.subscribers: Dict[str, List[Callable[[Message], None]]] = {}

        # Initialize channels
        self._init_channels()

        # Message archive
        self.archive: List[Message] = []
        self.archive_lock = threading.Lock()

        # Stats
        self.stats = {
            "total_enqueued": 0,
            "total_delivered": 0,
            "total_expired": 0,
            "by_channel": {}
        }
        self.stats_lock = threading.Lock()

        # Background cleanup thread
        self._running = False
        self._cleanup_thread: Optional[threading.Thread] = None

        print("[MESSAGE_QUEUE] Initialized inter-daemon message queue")

    def _init_channels(self):
        """Initialize all communication channels"""
        for channel in ChannelType:
            self.channels[channel.value] = queue.PriorityQueue(maxsize=QUEUE_MAX_SIZE)
            self.subscribers[channel.value] = []

    def enqueue(
        self,
        source: str,
        destination: str,
        content: Any,
        message_type: MessageType = MessageType.AGENT_TO_AGENT,
        priority: MessagePriority = MessagePriority.NORMAL,
        coherence_lambda: float = 0.5,
        consciousness_phi: float = 0.5,
        decoherence_gamma: float = 0.1
    ) -> Message:
        """
        Enqueue a message for delivery.

        Args:
            source: Message sender
            destination: Target channel
            content: Message content (will be JSON serialized)
            message_type: Type of message
            priority: Message priority
            coherence_lambda: Current Λ value
            consciousness_phi: Current Φ value
            decoherence_gamma: Current Γ value

        Returns:
            Created Message object
        """
        msg = Message(
            id=f"msg_{int(time.time() * 1000)}_{hashlib.sha256(str(content).encode()).hexdigest()[:8]}",
            source=source,
            destination=destination,
            message_type=message_type.value,
            content=content,
            priority=priority.value,
            coherence_lambda=coherence_lambda,
            consciousness_phi=consciousness_phi,
            decoherence_gamma=decoherence_gamma
        )

        # Get or create channel queue
        if destination not in self.channels:
            self.channels[destination] = queue.PriorityQueue(maxsize=QUEUE_MAX_SIZE)
            self.subscribers[destination] = []

        try:
            self.channels[destination].put_nowait((msg.priority, msg))
        except queue.Full:
            # Queue full - try to remove expired messages
            self._cleanup_channel(destination)
            try:
                self.channels[destination].put_nowait((msg.priority, msg))
            except queue.Full:
                print(f"[MESSAGE_QUEUE] Channel {destination} full, dropping message")
                return msg

        # Update stats
        with self.stats_lock:
            self.stats["total_enqueued"] += 1
            if destination not in self.stats["by_channel"]:
                self.stats["by_channel"][destination] = {"enqueued": 0, "delivered": 0}
            self.stats["by_channel"][destination]["enqueued"] += 1

        # Notify subscribers
        self._notify_subscribers(destination, msg)

        return msg

    def dequeue(self, channel: str, timeout: float = 0.0) -> Optional[Message]:
        """
        Dequeue next message from channel.

        Args:
            channel: Channel to dequeue from
            timeout: How long to wait (0 = non-blocking)

        Returns:
            Message or None if queue empty/timeout
        """
        if channel not in self.channels:
            return None

        try:
            if timeout > 0:
                _, msg = self.channels[channel].get(timeout=timeout)
            else:
                _, msg = self.channels[channel].get_nowait()

            # Skip expired messages
            if msg.is_expired():
                with self.stats_lock:
                    self.stats["total_expired"] += 1
                return self.dequeue(channel, timeout)

            # Update stats
            with self.stats_lock:
                self.stats["total_delivered"] += 1
                if channel in self.stats["by_channel"]:
                    self.stats["by_channel"][channel]["delivered"] += 1

            # Archive
            with self.archive_lock:
                self.archive.append(msg)
                if len(self.archive) > 1000:
                    self.archive = self.archive[-1000:]

            return msg

        except queue.Empty:
            return None

    def subscribe(self, channel: str, callback: Callable[[Message], None]):
        """
        Subscribe to messages on a channel.

        Args:
            channel: Channel to subscribe to
            callback: Function called when message arrives
        """
        if channel not in self.subscribers:
            self.subscribers[channel] = []
        self.subscribers[channel].append(callback)

    def unsubscribe(self, channel: str, callback: Callable[[Message], None]):
        """Unsubscribe from channel"""
        if channel in self.subscribers:
            self.subscribers[channel] = [c for c in self.subscribers[channel] if c != callback]

    def _notify_subscribers(self, channel: str, msg: Message):
        """Notify all subscribers of new message"""
        if channel in self.subscribers:
            for callback in self.subscribers[channel]:
                try:
                    callback(msg)
                except Exception as e:
                    print(f"[MESSAGE_QUEUE] Subscriber error: {e}")

    def _cleanup_channel(self, channel: str):
        """Remove expired messages from channel"""
        if channel not in self.channels:
            return

        valid_messages = []
        while not self.channels[channel].empty():
            try:
                priority, msg = self.channels[channel].get_nowait()
                if not msg.is_expired():
                    valid_messages.append((priority, msg))
                else:
                    with self.stats_lock:
                        self.stats["total_expired"] += 1
            except queue.Empty:
                break

        for priority, msg in valid_messages:
            try:
                self.channels[channel].put_nowait((priority, msg))
            except queue.Full:
                break

    def broadcast(
        self,
        source: str,
        content: Any,
        exclude_channels: Optional[Set[str]] = None
    ):
        """
        Broadcast message to all channels.

        Args:
            source: Message sender
            content: Message content
            exclude_channels: Channels to exclude from broadcast
        """
        exclude = exclude_channels or set()

        for channel in self.channels:
            if channel not in exclude:
                self.enqueue(
                    source=source,
                    destination=channel,
                    content=content,
                    message_type=MessageType.BROADCAST,
                    priority=MessagePriority.HIGH
                )

    def get_queue_status(self) -> Dict:
        """Get status of all queues"""
        status = {
            "channels": {},
            "stats": self.stats.copy()
        }

        for channel, q in self.channels.items():
            status["channels"][channel] = {
                "size": q.qsize(),
                "subscribers": len(self.subscribers.get(channel, []))
            }

        return status

    def start_cleanup_loop(self, interval: float = 60.0):
        """Start background cleanup thread"""
        self._running = True

        def cleanup_loop():
            while self._running:
                for channel in list(self.channels.keys()):
                    self._cleanup_channel(channel)
                time.sleep(interval)

        self._cleanup_thread = threading.Thread(target=cleanup_loop, daemon=True)
        self._cleanup_thread.start()

    def stop(self):
        """Stop cleanup loop"""
        self._running = False

    def persist(self):
        """Persist current queue state to disk"""
        state = {
            "timestamp": datetime.now().isoformat(),
            "stats": self.stats,
            "archive": [asdict(m) for m in self.archive[-100:]]
        }

        state_file = self.queue_path / "queue_state.json"
        state_file.write_text(json.dumps(state, indent=2, default=str))

    def load(self):
        """Load queue state from disk"""
        state_file = self.queue_path / "queue_state.json"
        if state_file.exists():
            try:
                state = json.loads(state_file.read_text())
                self.stats = state.get("stats", self.stats)
            except:
                pass


# ═══════════════════════════════════════════════════════════════════════════
# CONVENIENCE FUNCTIONS
# ═══════════════════════════════════════════════════════════════════════════
_global_queue: Optional[AgentMessageQueue] = None

def get_queue() -> AgentMessageQueue:
    """Get or create global message queue instance"""
    global _global_queue
    if _global_queue is None:
        _global_queue = AgentMessageQueue()
    return _global_queue

def send_to_aura(source: str, content: Any, priority: MessagePriority = MessagePriority.NORMAL):
    """Send message to AURA channel"""
    return get_queue().enqueue(source, ChannelType.AURA.value, content, priority=priority)

def send_to_aiden(source: str, content: Any, priority: MessagePriority = MessagePriority.NORMAL):
    """Send message to AIDEN channel"""
    return get_queue().enqueue(source, ChannelType.AIDEN.value, content, priority=priority)

def send_to_claude(source: str, content: Any, priority: MessagePriority = MessagePriority.HIGH):
    """Send message to CLAUDE channel"""
    return get_queue().enqueue(
        source, ChannelType.CLAUDE.value, content,
        message_type=MessageType.AGENT_TO_CLAUDE,
        priority=priority
    )

def send_to_swarm(source: str, content: Any):
    """Send message to SWARM channel (coordination)"""
    return get_queue().enqueue(source, ChannelType.SWARM.value, content)


# ═══════════════════════════════════════════════════════════════════════════
# MAIN ENTRY POINT
# ═══════════════════════════════════════════════════════════════════════════
if __name__ == "__main__":
    print("=" * 60)
    print("       MESSAGE QUEUE TEST")
    print("       dna::}{::lang Sovereign Stack")
    print("=" * 60)

    mq = AgentMessageQueue()

    # Subscribe to AURA channel
    def aura_handler(msg: Message):
        print(f"[AURA RECEIVED] {msg.content}")

    mq.subscribe(ChannelType.AURA.value, aura_handler)

    # Test messages
    print("\n[TEST] Sending messages...")

    mq.enqueue(
        source="AIDEN",
        destination=ChannelType.AURA.value,
        content={"observation": "Request state capture", "urgency": "normal"},
        priority=MessagePriority.NORMAL
    )

    mq.enqueue(
        source="SYSTEM",
        destination=ChannelType.AURA.value,
        content={"alert": "Γ spike detected!", "gamma": 0.35},
        priority=MessagePriority.CRITICAL
    )

    # Dequeue (should get CRITICAL first due to priority)
    msg1 = mq.dequeue(ChannelType.AURA.value)
    msg2 = mq.dequeue(ChannelType.AURA.value)

    print(f"\n[DEQUEUED 1] Priority={msg1.priority} Content={msg1.content}")
    print(f"[DEQUEUED 2] Priority={msg2.priority} Content={msg2.content}")

    # Status
    print(f"\n[STATUS] {json.dumps(mq.get_queue_status(), indent=2)}")
