#!/usr/bin/env python3
"""
CROSS-DEVICE AGENT REGISTRY SERVER — dna::}{::lang
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
The swarm authority for multi-device, multi-plane ecosystem
Tracks devices, AURA/AIDEN polar agents, dimensional signatures, heartbeats

Author: ENKI-420
Philosophy: dna::}{::lang — Biological evolution meets quantum computation
"""

import os
import sys
import time
import json
import hashlib
from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import urlparse, parse_qs
from datetime import datetime
from pathlib import Path
from dataclasses import dataclass, asdict, field
from typing import Dict, List, Optional, Any
import threading

# ═══════════════════════════════════════════════════════════════════════════
# PHYSICAL CONSTANTS
# ═══════════════════════════════════════════════════════════════════════════
LAMBDA_PHI = 2.176435e-8
THETA_RESONANCE = 51.843
PHI_TARGET = 0.765

# Server Configuration
DEFAULT_PORT = 8888
MAX_AGENTS = 100
HEARTBEAT_TIMEOUT = 30  # seconds

# ═══════════════════════════════════════════════════════════════════════════
# DATA STRUCTURES
# ═══════════════════════════════════════════════════════════════════════════
@dataclass
class AgentRegistration:
    """Registration record for a single agent"""
    agent_id: str
    agent_type: str  # "AURA", "AIDEN", "MESH_CONTROLLER", "DEVICE"
    plane: int  # 1-6 CRSM plane
    hostname: str = ""
    ip_address: str = ""
    platform: str = ""  # "termux", "desktop", "server"
    
    # Metrics
    coherence_lambda: float = 0.0
    consciousness_phi: float = 0.0
    decoherence_gamma: float = 0.0
    qbyte_count: int = 0
    
    # Timestamps
    registered_at: str = ""
    last_heartbeat: str = ""
    
    # Metadata
    capabilities: List[str] = field(default_factory=list)
    metadata: Dict[str, Any] = field(default_factory=dict)

@dataclass
class EntanglementRecord:
    """Record of entanglement between two agents"""
    agent_a: str
    agent_b: str
    strength: float
    created_at: str
    last_verified: str

@dataclass
class RegistryState:
    """Complete state of the agent registry"""
    registry_id: str
    genesis_hash: str
    created_at: str
    
    agents: Dict[str, Dict] = field(default_factory=dict)
    entanglements: List[Dict] = field(default_factory=list)
    
    total_registrations: int = 0
    total_heartbeats: int = 0
    total_entanglements: int = 0

# ═══════════════════════════════════════════════════════════════════════════
# AGENT REGISTRY
# ═══════════════════════════════════════════════════════════════════════════
class AgentRegistry:
    """
    Central registry for all agents in the AURA|AIDEN mesh.
    
    Responsibilities:
    - Track device registrations
    - Manage agent heartbeats
    - Create and verify entanglements
    - Route messages between agents
    - Monitor mesh health
    """
    
    def __init__(self, workspace: Optional[str] = None):
        self.workspace = Path(workspace or os.path.expanduser("~/QIF_DNA_Network"))
        self.state_file = self.workspace / "agent_registry.json"
        
        self.workspace.mkdir(parents=True, exist_ok=True)
        
        # Initialize state
        self.state = RegistryState(
            registry_id=f"registry_{int(time.time())}",
            genesis_hash=self._generate_genesis_hash(),
            created_at=datetime.now().isoformat()
        )
        
        # Load existing state
        self._load_state()
        
        # Thread lock
        self._lock = threading.Lock()
        
        print(f"[REGISTRY] Initialized: {self.state.registry_id}")
        print(f"[REGISTRY] Genesis Hash: {self.state.genesis_hash[:16]}...")
    
    def _generate_genesis_hash(self) -> str:
        """Generate unique genesis hash"""
        seed = f"{time.time()}:{os.getpid()}:{LAMBDA_PHI}"
        return hashlib.sha256(seed.encode()).hexdigest()
    
    def _load_state(self):
        """Load state from disk"""
        if self.state_file.exists():
            try:
                data = json.loads(self.state_file.read_text())
                self.state.agents = data.get("agents", {})
                self.state.entanglements = data.get("entanglements", [])
                self.state.total_registrations = data.get("total_registrations", 0)
            except:
                pass
    
    def _save_state(self):
        """Persist state to disk"""
        state_dict = asdict(self.state)
        self.state_file.write_text(json.dumps(state_dict, indent=2, default=str))
    
    def register_agent(self, agent_data: Dict) -> Dict:
        """Register or update an agent"""
        with self._lock:
            agent_id = agent_data.get("id") or agent_data.get("agent_id")
            if not agent_id:
                return {"error": "Missing agent ID"}
            
            # Check if already registered
            is_new = agent_id not in self.state.agents
            
            # Create registration
            registration = AgentRegistration(
                agent_id=agent_id,
                agent_type=agent_data.get("type", agent_data.get("agent_type", "UNKNOWN")),
                plane=agent_data.get("plane", 1),
                hostname=agent_data.get("hostname", ""),
                ip_address=agent_data.get("ip", agent_data.get("ip_address", "")),
                platform=agent_data.get("platform", "unknown"),
                coherence_lambda=float(agent_data.get("lambda", agent_data.get("coherence_lambda", 0.0))),
                consciousness_phi=float(agent_data.get("phi", agent_data.get("consciousness_phi", 0.0))),
                decoherence_gamma=float(agent_data.get("gamma", agent_data.get("decoherence_gamma", 0.0))),
                qbyte_count=int(agent_data.get("qbytes", agent_data.get("qbyte_count", 0))),
                registered_at=datetime.now().isoformat() if is_new else self.state.agents.get(agent_id, {}).get("registered_at", ""),
                last_heartbeat=datetime.now().isoformat(),
                capabilities=agent_data.get("capabilities", []),
                metadata=agent_data.get("meta", agent_data.get("metadata", {}))
            )
            
            self.state.agents[agent_id] = asdict(registration)
            
            if is_new:
                self.state.total_registrations += 1
            
            self._save_state()
            
            return {
                "status": "OK",
                "registered": agent_id,
                "is_new": is_new,
                "agent_count": len(self.state.agents)
            }
    
    def heartbeat(self, agent_id: str, metrics: Dict = None) -> Dict:
        """Update agent heartbeat"""
        with self._lock:
            if agent_id not in self.state.agents:
                return {"error": "Agent not registered"}
            
            self.state.agents[agent_id]["last_heartbeat"] = datetime.now().isoformat()
            
            if metrics:
                if "lambda" in metrics:
                    self.state.agents[agent_id]["coherence_lambda"] = float(metrics["lambda"])
                if "phi" in metrics:
                    self.state.agents[agent_id]["consciousness_phi"] = float(metrics["phi"])
                if "gamma" in metrics:
                    self.state.agents[agent_id]["decoherence_gamma"] = float(metrics["gamma"])
                if "qbytes" in metrics:
                    self.state.agents[agent_id]["qbyte_count"] = int(metrics["qbytes"])
            
            self.state.total_heartbeats += 1
            self._save_state()
            
            return {"status": "OK", "agent_id": agent_id}
    
    def create_entanglement(self, agent_a: str, agent_b: str) -> Dict:
        """Create entanglement between two agents"""
        with self._lock:
            if agent_a not in self.state.agents:
                return {"error": f"Agent {agent_a} not registered"}
            if agent_b not in self.state.agents:
                return {"error": f"Agent {agent_b} not registered"}
            
            # Calculate entanglement strength
            a_data = self.state.agents[agent_a]
            b_data = self.state.agents[agent_b]
            
            lambda_a = a_data.get("coherence_lambda", 0.5)
            lambda_b = b_data.get("coherence_lambda", 0.5)
            
            strength = (lambda_a * lambda_b) ** 0.5
            
            # Check for existing entanglement
            for ent in self.state.entanglements:
                if (ent["agent_a"] == agent_a and ent["agent_b"] == agent_b) or \
                   (ent["agent_a"] == agent_b and ent["agent_b"] == agent_a):
                    ent["strength"] = strength
                    ent["last_verified"] = datetime.now().isoformat()
                    self._save_state()
                    return {"status": "UPDATED", "strength": strength}
            
            # Create new entanglement
            entanglement = EntanglementRecord(
                agent_a=agent_a,
                agent_b=agent_b,
                strength=strength,
                created_at=datetime.now().isoformat(),
                last_verified=datetime.now().isoformat()
            )
            
            self.state.entanglements.append(asdict(entanglement))
            self.state.total_entanglements += 1
            self._save_state()
            
            return {"status": "CREATED", "strength": strength}
    
    def get_agents(self, agent_type: str = None, plane: int = None) -> List[Dict]:
        """Get agents, optionally filtered"""
        agents = list(self.state.agents.values())
        
        if agent_type:
            agents = [a for a in agents if a.get("agent_type") == agent_type]
        
        if plane:
            agents = [a for a in agents if a.get("plane") == plane]
        
        return agents
    
    def get_mesh_status(self) -> Dict:
        """Get overall mesh status"""
        now = time.time()
        
        # Count active agents (heartbeat within timeout)
        active = 0
        for agent in self.state.agents.values():
            try:
                last_hb = datetime.fromisoformat(agent.get("last_heartbeat", ""))
                if (datetime.now() - last_hb).total_seconds() < HEARTBEAT_TIMEOUT:
                    active += 1
            except:
                pass
        
        # Compute average metrics
        total_lambda = sum(a.get("coherence_lambda", 0) for a in self.state.agents.values())
        total_phi = sum(a.get("consciousness_phi", 0) for a in self.state.agents.values())
        count = max(1, len(self.state.agents))
        
        return {
            "registry_id": self.state.registry_id,
            "genesis_hash": self.state.genesis_hash[:16],
            "total_agents": len(self.state.agents),
            "active_agents": active,
            "total_entanglements": len(self.state.entanglements),
            "avg_coherence_lambda": total_lambda / count,
            "avg_consciousness_phi": total_phi / count,
            "total_registrations": self.state.total_registrations,
            "total_heartbeats": self.state.total_heartbeats,
        }
    
    def unregister_agent(self, agent_id: str) -> Dict:
        """Unregister an agent"""
        with self._lock:
            if agent_id in self.state.agents:
                del self.state.agents[agent_id]
                # Remove entanglements
                self.state.entanglements = [
                    e for e in self.state.entanglements
                    if e["agent_a"] != agent_id and e["agent_b"] != agent_id
                ]
                self._save_state()
                return {"status": "OK", "unregistered": agent_id}
            return {"error": "Agent not found"}

# ═══════════════════════════════════════════════════════════════════════════
# HTTP REQUEST HANDLER
# ═══════════════════════════════════════════════════════════════════════════
class RegistryHandler(BaseHTTPRequestHandler):
    """HTTP handler for the agent registry server"""
    
    registry: AgentRegistry = None
    
    def _send_json(self, code: int, data: Any):
        """Send JSON response"""
        self.send_response(code)
        self.send_header("Content-Type", "application/json")
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Access-Control-Allow-Methods", "GET, POST, DELETE, OPTIONS")
        self.send_header("Access-Control-Allow-Headers", "Content-Type")
        self.end_headers()
        self.wfile.write(json.dumps(data, indent=2).encode())
    
    def do_OPTIONS(self):
        """Handle CORS preflight"""
        self.send_response(200)
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Access-Control-Allow-Methods", "GET, POST, DELETE, OPTIONS")
        self.send_header("Access-Control-Allow-Headers", "Content-Type")
        self.end_headers()
    
    def do_GET(self):
        """Handle GET requests"""
        parsed = urlparse(self.path)
        path = parsed.path
        query = parse_qs(parsed.query)
        
        if path == "/" or path == "/status":
            # Mesh status
            self._send_json(200, self.registry.get_mesh_status())
        
        elif path == "/agents":
            # List agents
            agent_type = query.get("type", [None])[0]
            plane = query.get("plane", [None])[0]
            if plane:
                plane = int(plane)
            agents = self.registry.get_agents(agent_type=agent_type, plane=plane)
            self._send_json(200, {"agents": agents, "count": len(agents)})
        
        elif path.startswith("/agents/"):
            # Get specific agent
            agent_id = path.split("/")[-1]
            if agent_id in self.registry.state.agents:
                self._send_json(200, self.registry.state.agents[agent_id])
            else:
                self._send_json(404, {"error": "Agent not found"})
        
        elif path == "/entanglements":
            # List entanglements
            self._send_json(200, {
                "entanglements": self.registry.state.entanglements,
                "count": len(self.registry.state.entanglements)
            })
        
        elif path == "/topology":
            # Full topology map
            self._send_json(200, {
                "registry_id": self.registry.state.registry_id,
                "agents": self.registry.state.agents,
                "entanglements": self.registry.state.entanglements,
                "status": self.registry.get_mesh_status()
            })
        
        else:
            self._send_json(404, {"error": "Unknown endpoint"})
    
    def do_POST(self):
        """Handle POST requests"""
        parsed = urlparse(self.path)
        path = parsed.path
        
        # Read body
        length = int(self.headers.get("Content-Length", 0))
        body = self.rfile.read(length).decode() if length > 0 else "{}"
        
        try:
            data = json.loads(body)
        except:
            self._send_json(400, {"error": "Invalid JSON"})
            return
        
        if path == "/register" or path == "/agents":
            # Register agent
            result = self.registry.register_agent(data)
            self._send_json(200 if "error" not in result else 400, result)
        
        elif path == "/heartbeat":
            # Heartbeat
            agent_id = data.get("id") or data.get("agent_id")
            if not agent_id:
                self._send_json(400, {"error": "Missing agent ID"})
                return
            result = self.registry.heartbeat(agent_id, data.get("metrics", {}))
            self._send_json(200 if "error" not in result else 400, result)
        
        elif path == "/entangle":
            # Create entanglement
            agent_a = data.get("agent_a") or data.get("a")
            agent_b = data.get("agent_b") or data.get("b")
            if not agent_a or not agent_b:
                self._send_json(400, {"error": "Missing agent IDs"})
                return
            result = self.registry.create_entanglement(agent_a, agent_b)
            self._send_json(200 if "error" not in result else 400, result)
        
        else:
            self._send_json(404, {"error": "Unknown endpoint"})
    
    def do_DELETE(self):
        """Handle DELETE requests"""
        parsed = urlparse(self.path)
        path = parsed.path
        
        if path.startswith("/agents/"):
            agent_id = path.split("/")[-1]
            result = self.registry.unregister_agent(agent_id)
            self._send_json(200 if "error" not in result else 404, result)
        else:
            self._send_json(404, {"error": "Unknown endpoint"})
    
    def log_message(self, format, *args):
        """Custom logging"""
        print(f"[REGISTRY] {self.address_string()} - {args[0]}")

# ═══════════════════════════════════════════════════════════════════════════
# SERVER RUNNER
# ═══════════════════════════════════════════════════════════════════════════
def run_server(port: int = DEFAULT_PORT, workspace: Optional[str] = None):
    """Run the agent registry server"""
    registry = AgentRegistry(workspace)
    RegistryHandler.registry = registry
    
    server = HTTPServer(("0.0.0.0", port), RegistryHandler)
    
    print("=" * 60)
    print("       CROSS-DEVICE AGENT REGISTRY SERVER")
    print("       dna::}{::lang Polar Mesh Authority")
    print("=" * 60)
    print()
    print(f"[REGISTRY] Server running on http://0.0.0.0:{port}")
    print()
    print("Endpoints:")
    print("  GET  /              - Mesh status")
    print("  GET  /agents        - List all agents")
    print("  GET  /agents/:id    - Get agent by ID")
    print("  GET  /entanglements - List entanglements")
    print("  GET  /topology      - Full topology map")
    print("  POST /register      - Register agent")
    print("  POST /heartbeat     - Agent heartbeat")
    print("  POST /entangle      - Create entanglement")
    print("  DELETE /agents/:id  - Unregister agent")
    print()
    print("Example registration:")
    print(f'  curl -X POST http://localhost:{port}/register \\')
    print('    -H "Content-Type: application/json" \\')
    print('    -d \'{"id":"node1","type":"AURA","plane":3,"lambda":0.72}\'')
    print()
    
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\n[REGISTRY] Shutdown requested.")
        server.shutdown()

# ═══════════════════════════════════════════════════════════════════════════
# MAIN ENTRY POINT
# ═══════════════════════════════════════════════════════════════════════════
if __name__ == "__main__":
    port = DEFAULT_PORT
    
    if len(sys.argv) > 1:
        try:
            port = int(sys.argv[1])
        except:
            print(f"Usage: {sys.argv[0]} [port]")
            sys.exit(1)
    
    run_server(port)
