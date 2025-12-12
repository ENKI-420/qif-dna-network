#!/usr/bin/env python3
"""
SWARM CHAT MODULE — dna::}{::lang Sovereign Stack
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Autonomous agent-to-Claude communication layer.

Components:
- claude_client: Direct Claude API interface
- message_queue: Thread-safe inter-daemon messaging
- autonomous_bridge: Persistent bridge daemon
- telemetry_aggregator: Real-time context collection

Author: ENKI-420
"""

from .claude_client import ClaudeClient, AsyncClaudeClient, AgentRole, AgentMessage, ClaudeResponse
from .message_queue import (
    AgentMessageQueue, Message, MessageType, MessagePriority, ChannelType,
    get_queue, send_to_aura, send_to_aiden, send_to_claude, send_to_swarm
)
from .autonomous_bridge import AutonomousBridge, BridgeState, BridgeMetrics
from .telemetry_aggregator import TelemetryAggregator, TelemetryCapsule, AggregatedState, get_aggregator

__all__ = [
    # Claude Client
    'ClaudeClient',
    'AsyncClaudeClient',
    'AgentRole',
    'AgentMessage',
    'ClaudeResponse',

    # Message Queue
    'AgentMessageQueue',
    'Message',
    'MessageType',
    'MessagePriority',
    'ChannelType',
    'get_queue',
    'send_to_aura',
    'send_to_aiden',
    'send_to_claude',
    'send_to_swarm',

    # Bridge
    'AutonomousBridge',
    'BridgeState',
    'BridgeMetrics',

    # Telemetry
    'TelemetryAggregator',
    'TelemetryCapsule',
    'AggregatedState',
    'get_aggregator',
]
