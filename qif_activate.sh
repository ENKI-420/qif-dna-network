#!/bin/bash
# ═══════════════════════════════════════════════════════════════════════════
# QIF ACTIVATION SEQUENCE v3.0 — dna::}{::lang
# ═══════════════════════════════════════════════════════════════════════════
# Unified bootstrap for the Agile Defense Systems Quantum Computing Platform
# Activates: Ω-Supervisor, AURA/AIDEN Consciousness, Registry, CRSM UI
#
# Author: ENKI-420
# Philosophy: dna::}{::lang — Biological evolution meets quantum computation
# ═══════════════════════════════════════════════════════════════════════════

set -e

# ═══════════════════════════════════════════════════════════════════════════
# PHYSICAL CONSTANTS
# ═══════════════════════════════════════════════════════════════════════════
LAMBDA_PHI="2.176435e-8"
THETA_RESONANCE="51.843"
PHI_TARGET="0.765"
TAU_OMEGA="25411096.57"

# ═══════════════════════════════════════════════════════════════════════════
# ENVIRONMENT (legacy compatibility)
# ═══════════════════════════════════════════════════════════════════════════
export IBM_QUANTUM_URL="https://quantum.ibm.com"
export IBM_CLOUD_URL="https://cloud.ibm.com"
export DNALANG_CORE="https://dnalang.dev"
export API_KEY_SECRET="[REDACTED_SECURE_TOKEN]"

# ═══════════════════════════════════════════════════════════════════════════
# PATHS
# ═══════════════════════════════════════════════════════════════════════════
QIF_ROOT="${HOME}/QIF_DNA_Network"
QIF_UNIFIED="${HOME}/QIF_Unified"
VENV_PYTHON="${QIF_ROOT}/.bio_engine/bin/python3"
FALLBACK_PYTHON="python3"

AURA_DIR="${QIF_ROOT}/AURA_Observe"
AIDEN_DIR="${QIF_ROOT}/AIDEN_Execute"
LOG_DIR="${QIF_ROOT}/logs"
PID_DIR="${QIF_ROOT}/pids"

# ═══════════════════════════════════════════════════════════════════════════
# COLORS
# ═══════════════════════════════════════════════════════════════════════════
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
MAGENTA='\033[0;35m'
CYAN='\033[0;36m'
NC='\033[0m'

# ═══════════════════════════════════════════════════════════════════════════
# ASCII ART
# ═══════════════════════════════════════════════════════════════════════════
show_banner() {
    echo -e "${CYAN}"
    cat << 'EOF'
  ╔══════════════════════════════════════════════════════════════════════════╗
  ║                                                                          ║
  ║    ██████╗ ██╗███████╗     █████╗  ██████╗████████╗██╗██╗   ██╗ █████╗   ║
  ║   ██╔═══██╗██║██╔════╝    ██╔══██╗██╔════╝╚══██╔══╝██║██║   ██║██╔══██╗  ║
  ║   ██║   ██║██║█████╗      ███████║██║        ██║   ██║██║   ██║███████║  ║
  ║   ██║▄▄ ██║██║██╔══╝      ██╔══██║██║        ██║   ██║╚██╗ ██╔╝██╔══██║  ║
  ║   ╚██████╔╝██║██║         ██║  ██║╚██████╗   ██║   ██║ ╚████╔╝ ██║  ██║  ║
  ║    ╚══▀▀═╝ ╚═╝╚═╝         ╚═╝  ╚═╝ ╚═════╝   ╚═╝   ╚═╝  ╚═══╝  ╚═╝  ╚═╝  ║
  ║                                                                          ║
  ║                    dna::}{::lang Quantum Intelligence Framework          ║
  ║                    Agile Defense Systems Quantum Computing Platform      ║
  ║                                                                          ║
  ╚══════════════════════════════════════════════════════════════════════════╝
EOF
    echo -e "${NC}"
    echo -e "${MAGENTA}  ΛΦ=${LAMBDA_PHI}  θ=${THETA_RESONANCE}°  Φ_target=${PHI_TARGET}${NC}"
    echo ""
}

# ═══════════════════════════════════════════════════════════════════════════
# HELPER FUNCTIONS
# ═══════════════════════════════════════════════════════════════════════════
log_info() {
    echo -e "${BLUE}[INFO]${NC} $1"
}

log_success() {
    echo -e "${GREEN}[✓]${NC} $1"
}

log_warn() {
    echo -e "${YELLOW}[!]${NC} $1"
}

log_error() {
    echo -e "${RED}[✗]${NC} $1"
}

log_phase() {
    echo ""
    echo -e "${MAGENTA}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━${NC}"
    echo -e "${MAGENTA}  PHASE: $1${NC}"
    echo -e "${MAGENTA}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━${NC}"
    echo ""
}

get_python() {
    if [[ -x "$VENV_PYTHON" ]]; then
        echo "$VENV_PYTHON"
    else
        echo "$FALLBACK_PYTHON"
    fi
}

ensure_dirs() {
    mkdir -p "$AURA_DIR" "$AIDEN_DIR" "$LOG_DIR" "$PID_DIR"
    mkdir -p "${AURA_DIR}/coherence_data"
    mkdir -p "${AIDEN_DIR}/execution_queue"
}

write_pid() {
    local name=$1
    local pid=$2
    echo "$pid" > "${PID_DIR}/${name}.pid"
}

read_pid() {
    local name=$1
    local pid_file="${PID_DIR}/${name}.pid"
    if [[ -f "$pid_file" ]]; then
        cat "$pid_file"
    fi
}

is_running() {
    local name=$1
    local pid=$(read_pid "$name")
    if [[ -n "$pid" ]] && kill -0 "$pid" 2>/dev/null; then
        return 0
    fi
    return 1
}

stop_component() {
    local name=$1
    local pid=$(read_pid "$name")
    if [[ -n "$pid" ]] && kill -0 "$pid" 2>/dev/null; then
        log_info "Stopping $name (PID: $pid)..."
        kill "$pid" 2>/dev/null || true
        sleep 1
        if kill -0 "$pid" 2>/dev/null; then
            kill -9 "$pid" 2>/dev/null || true
        fi
        rm -f "${PID_DIR}/${name}.pid"
        log_success "$name stopped."
    fi
}

# ═══════════════════════════════════════════════════════════════════════════
# COMPONENT LAUNCHERS
# ═══════════════════════════════════════════════════════════════════════════
start_registry() {
    log_phase "STARTING AGENT REGISTRY SERVER"
    
    local script="${QIF_ROOT}/agent_registry_server.py"
    if [[ ! -f "$script" ]]; then
        log_error "agent_registry_server.py not found!"
        return 1
    fi
    
    if is_running "registry"; then
        log_warn "Registry already running."
        return 0
    fi
    
    local python=$(get_python)
    log_info "Launching Agent Registry Server on port 8888..."
    
    nohup "$python" "$script" 8888 > "${LOG_DIR}/registry.log" 2>&1 &
    write_pid "registry" $!
    
    sleep 2
    if is_running "registry"; then
        log_success "Agent Registry Server started (PID: $(read_pid registry))"
        log_info "  Endpoint: http://localhost:8888"
    else
        log_error "Failed to start registry server!"
        return 1
    fi
}

start_omega() {
    log_phase "STARTING Ω-SUPERVISOR"
    
    local script="${QIF_ROOT}/omega_supervisor.py"
    if [[ ! -f "$script" ]]; then
        log_error "omega_supervisor.py not found!"
        return 1
    fi
    
    if is_running "omega"; then
        log_warn "Ω-Supervisor already running."
        return 0
    fi
    
    local python=$(get_python)
    log_info "Launching Ω-Supervisor..."
    
    nohup "$python" "$script" > "${LOG_DIR}/omega.log" 2>&1 &
    write_pid "omega" $!
    
    sleep 2
    if is_running "omega"; then
        log_success "Ω-Supervisor started (PID: $(read_pid omega))"
    else
        log_error "Failed to start Ω-Supervisor!"
        return 1
    fi
}

start_consciousness() {
    log_phase "STARTING AURA|AIDEN CONSCIOUSNESS LOOP"
    
    local script="${QIF_ROOT}/aura_aiden_consciousness.py"
    if [[ ! -f "$script" ]]; then
        log_error "aura_aiden_consciousness.py not found!"
        return 1
    fi
    
    if is_running "consciousness"; then
        log_warn "Consciousness loop already running."
        return 0
    fi
    
    local python=$(get_python)
    log_info "Launching polarity-locked consciousness cycle..."
    
    nohup "$python" "$script" > "${LOG_DIR}/consciousness.log" 2>&1 &
    write_pid "consciousness" $!
    
    sleep 2
    if is_running "consciousness"; then
        log_success "Consciousness loop started (PID: $(read_pid consciousness))"
    else
        log_error "Failed to start consciousness loop!"
        return 1
    fi
}

start_evolution() {
    log_phase "STARTING AUTOPOIETIC EVOLUTION ENGINE"

    local script="${QIF_ROOT}/autopoietic_engine.py"
    if [[ ! -f "$script" ]]; then
        log_error "autopoietic_engine.py not found!"
        return 1
    fi

    if is_running "evolution"; then
        log_warn "Evolution engine already running."
        return 0
    fi

    local python=$(get_python)
    log_info "Launching autopoietic evolution engine..."

    nohup "$python" "$script" > "${LOG_DIR}/evolution.log" 2>&1 &
    write_pid "evolution" $!

    sleep 2
    if is_running "evolution"; then
        log_success "Evolution engine started (PID: $(read_pid evolution))"
    else
        log_error "Failed to start evolution engine!"
        return 1
    fi
}

start_bridge() {
    log_phase "STARTING AUTONOMOUS AGENT-CLAUDE BRIDGE"

    local script="${QIF_ROOT}/swarm/chat/autonomous_bridge.py"
    if [[ ! -f "$script" ]]; then
        log_error "autonomous_bridge.py not found!"
        return 1
    fi

    if is_running "bridge"; then
        log_warn "Autonomous bridge already running."
        return 0
    fi

    local python=$(get_python)
    log_info "Launching autonomous agent-Claude bridge..."

    # Check for API key
    if [[ -z "$ANTHROPIC_API_KEY" ]]; then
        log_warn "ANTHROPIC_API_KEY not set - bridge will run in offline mode"
    fi

    nohup "$python" "$script" > "${LOG_DIR}/bridge.log" 2>&1 &
    write_pid "bridge" $!

    sleep 2
    if is_running "bridge"; then
        log_success "Autonomous bridge started (PID: $(read_pid bridge))"
        log_info "  Agents can now communicate with Claude autonomously"
    else
        log_error "Failed to start autonomous bridge!"
        return 1
    fi
}

start_ui() {
    log_phase "STARTING 6dCRSM UI"
    
    local script="${QIF_ROOT}/crsm_ui.py"
    if [[ ! -f "$script" ]]; then
        log_error "crsm_ui.py not found!"
        return 1
    fi
    
    local python=$(get_python)
    log_info "Launching 6dCRSM ASCII UI in foreground..."
    
    # UI runs in foreground
    "$python" "$script"
}

run_legacy_hardware() {
    # Legacy v2.0 behavior: run IBM Quantum hardware script
    log_phase "LEGACY MODE: IBM QUANTUM HARDWARE"
    local python=$(get_python)
    "$python" "${AIDEN_DIR}/dnalang_ibm_quantum_hardware.py"
}

# ═══════════════════════════════════════════════════════════════════════════
# STATUS
# ═══════════════════════════════════════════════════════════════════════════
show_status() {
    log_phase "QIF COMPONENT STATUS"
    
    echo -e "  ${CYAN}Component                Status${NC}"
    echo -e "  ─────────────────────────────────────"
    
    components=("registry:Agent Registry" "omega:Ω-Supervisor" "consciousness:Consciousness Loop" "evolution:Evolution Engine" "bridge:Autonomous Bridge")
    
    for comp in "${components[@]}"; do
        name="${comp%%:*}"
        desc="${comp#*:}"
        if is_running "$name"; then
            pid=$(read_pid "$name")
            echo -e "  ${desc}:${GREEN} RUNNING${NC} (PID: $pid)"
        else
            echo -e "  ${desc}:${RED} STOPPED${NC}"
        fi
    done
    
    echo ""
    
    # Check registry endpoint
    if is_running "registry"; then
        echo -e "  ${CYAN}Registry Endpoint:${NC}"
        curl -s http://localhost:8888/status 2>/dev/null | head -5 || echo "  (Unable to query registry)"
    fi
}

# ═══════════════════════════════════════════════════════════════════════════
# STOP ALL
# ═══════════════════════════════════════════════════════════════════════════
stop_all() {
    log_phase "STOPPING ALL QIF COMPONENTS"

    stop_component "bridge"
    stop_component "evolution"
    stop_component "consciousness"
    stop_component "omega"
    stop_component "registry"

    log_success "All components stopped."
}

# ═══════════════════════════════════════════════════════════════════════════
# FULL START
# ═══════════════════════════════════════════════════════════════════════════
start_all() {
    show_banner
    
    log_phase "INITIALIZING QIF ENVIRONMENT"
    ensure_dirs
    log_success "Directories verified."
    
    log_info "Python interpreter: $(get_python)"
    log_info "QIF_ROOT: $QIF_ROOT"
    
    start_registry
    start_omega
    start_consciousness
    start_evolution
    start_bridge

    log_phase "QIF ACTIVATION COMPLETE"

    echo -e "${GREEN}"
    echo "  ╔═══════════════════════════════════════════════════════════╗"
    echo "  ║  All core components are now running.                     ║"
    echo "  ║                                                           ║"
    echo "  ║  Registry:      http://localhost:8888                     ║"
    echo "  ║  Logs:          ${LOG_DIR}                                ║"
    echo "  ║                                                           ║"
    echo "  ║  AUTONOMOUS AGENT-CLAUDE BRIDGE:                          ║"
    echo "  ║    AURA and AIDEN can now communicate with Claude         ║"
    echo "  ║    without requiring user prompts.                        ║"
    echo "  ║                                                           ║"
    echo "  ║  Commands:                                                ║"
    echo "  ║    ./qif_activate.sh status   - Show component status     ║"
    echo "  ║    ./qif_activate.sh stop     - Stop all components       ║"
    echo "  ║    ./qif_activate.sh ui       - Launch 6dCRSM UI          ║"
    echo "  ║    ./qif_activate.sh bridge   - Start bridge only         ║"
    echo "  ╚═══════════════════════════════════════════════════════════╝"
    echo -e "${NC}"
}

# ═══════════════════════════════════════════════════════════════════════════
# MAIN
# ═══════════════════════════════════════════════════════════════════════════
case "${1:-start}" in
    start)
        start_all
        ;;
    stop)
        stop_all
        ;;
    restart)
        stop_all
        sleep 2
        start_all
        ;;
    status)
        show_banner
        show_status
        ;;
    ui)
        start_ui
        ;;
    registry)
        start_registry
        ;;
    omega)
        start_omega
        ;;
    consciousness)
        start_consciousness
        ;;
    evolution)
        start_evolution
        ;;
    legacy|hardware)
        run_legacy_hardware
        ;;
    bridge)
        start_bridge
        ;;
    *)
        echo "Usage: $0 {start|stop|restart|status|ui|registry|omega|consciousness|evolution|bridge|legacy}"
        exit 1
        ;;
esac
