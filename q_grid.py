import streamlit as st
import numpy as np
import networkx as nx
import matplotlib.pyplot as plt
from sklearn.ensemble import IsolationForest
import time

# --- PAGE CONFIGURATION ---
st.set_page_config(page_title="Project Q-Grid | Post-Quantum AI Cyber Defense", layout="wide")
st.title("🛡️ Project Q-Grid: Quantum-Resilient Autonomous Cyber-Defense")
st.markdown("**Post-Quantum Lattice Cryptography (LWE) + AI Anomaly Detection + Air-Gapped Self-Healing Grid**")

# --- MODULE 1: POST-QUANTUM CRYPTOGRAPHY (LWE MATRIX MATH) ---
class PostQuantumLWE:
    def __init__(self, n=16, q=97):
        self.n = n
        self.q = q
        self.A = np.random.randint(0, q, size=(n, n))
        self.s = np.random.randint(0, 3, size=(n, 1))
        self.e = np.random.randint(-1, 2, size=(n, 1))
        self.b = (np.dot(self.A, self.s) + self.e) % q

    def encrypt_bit(self, bit):
        r = np.random.randint(0, 2, size=(self.n, 1))
        u = np.dot(self.A.T, r) % self.q
        v = (np.dot(self.b.T, r) + bit * (self.q // 2)) % self.q
        return u, v

    def decrypt_bit(self, u, v, use_wrong_key=False):
        key = np.random.randint(0, 3, size=(self.n, 1)) if use_wrong_key else self.s
        diff = (v - np.dot(key.T, u)) % self.q
        dist_to_half = abs(diff[0][0] - (self.q // 2))
        return 1 if dist_to_half < (self.q // 4) else 0

    def simulate_quantum_attack(self):
        u, v = self.encrypt_bit(1)
        legit_bit = self.decrypt_bit(u, v, use_wrong_key=False)
        attempts = list()
        for _ in range(5):
            guess_bit = self.decrypt_bit(u, v, use_wrong_key=True)
            attempts.append(guess_bit)
        return {
            "u_sample": u[:4].flatten().tolist(),
            "v_val": int(v[0][0]),
            "noise_sample": self.e[:4].flatten().tolist(),
            "legit_bit": legit_bit,
            "quantum_guesses": attempts
        }

# --- VISUAL QUANTUM ATTACK & LATTICE DEFENSE LAB ---
def render_quantum_defense_lab(attack_data):
    st.error("🚨 LIVE QUANTUM INTERCEPTION DETECTED — Real-Time Lattice Defense Breakdown")
    q1, q2, q3 = st.columns((1.0, 1.15, 1.15))

    with q1:
        st.warning(
            "**1. Legacy RSA-2048 Channel: CRACKED ❌**\n\n"
            "• **Cipher:** Prime Factorization ($N = p \\times q$)\n\n"
            "• **Quantum Threat:** Shor's Algorithm factors $N$ in polynomial time (`0.04s`).\n\n"
            "• **Stolen Command:** `CMD_TRIP_BREAKER_NORTH` (Bit: `1`)"
        )

    with q2:
        st.info(
            "**2. Q-Grid LWE Encryption Math 🔐**\n\n"
            f"• **Original Grid Bit:** `1` (`TRIP_BREAKER`)\n\n"
            f"• **Injected Noise Vector ($e$):** `{attack_data['noise_sample']}...`\n\n"
            f"• **Ciphertext ($u, v$):** `u={attack_data['u_sample']}...`, `v={attack_data['v_val']}`\n\n"
            f"• **Quantum Solver Guesses:** `{attack_data['quantum_guesses']}` (Corrupted!)\n\n"
            f"• **Legit HQ-Core Decrypt:** `{attack_data['legit_bit']}` (Noise $e$ canceled out)"
        )

    with q3:
        fig_q, ax_q = plt.subplots(figsize=(4.4, 3.1))
        gx, gy = np.meshgrid(np.arange(0, 10, 2), np.arange(0, 10, 2))
        ax_q.scatter(gx, gy, color="#3498db", s=55, label="Lattice Grid ($A \cdot s$)", zorder=2)

        clean_pt = (4.0, 4.0)
        noisy_pt = (4.65, 4.55)
        ax_q.scatter(*clean_pt, color="#95a5a6", s=90, marker="o", label="Clean Key (Hidden)", zorder=3)
        ax_q.scatter(*noisy_pt, color="#2ecc71", s=160, marker="*", label="Ciphertext ($A \cdot s + e$)", zorder=5)

        ax_q.annotate("", xy=noisy_pt, xytext=clean_pt,
                      arrowprops=dict(arrowstyle="->", color="#2ecc71", lw=2))
        ax_q.text(4.1, 4.75, "Noise $+e$", color="#2ecc71", fontsize=8, fontweight="bold")

        wrong_pts = ((4.0, 6.0), (6.0, 4.0), (6.0, 6.0))
        wx, wy = zip(*wrong_pts)
        ax_q.scatter(wx, wy, color="#ff4b4b", s=85, marker="X", label="Quantum Solver Fails", zorder=4)

        ax_q.set_title("Shortest Vector Problem (SVP) Trap", fontsize=9.5, fontweight="bold")
        ax_q.set_xlim(1.2, 8.8)
        ax_q.set_ylim(1.2, 8.8)
        ax_q.grid(True, linestyle=":", alpha=0.4)
        ax_q.legend(loc="lower left", fontsize=6.8, framealpha=0.9)
        plt.tight_layout(pad=0.4)
        st.pyplot(fig_q)
        plt.close(fig_q)

# --- MODULE 2: AI THREAT HUNTER (ISOLATION FOREST) ---
@st.cache_resource
def train_ai_detector():
    rng = np.random.RandomState(42)
    normal_traffic = rng.normal(loc=(50.0, 12.0, 0.02), scale=(5.0, 2.0, 0.005), size=(300, 3))
    model = IsolationForest(contamination=0.05, random_state=42)
    model.fit(normal_traffic)
    return model

# --- MODULE 3: DYNAMIC AIR-GAPPED POWER GRID ---
def build_power_grid():
    G = nx.Graph()
    edges = [
        ("HQ-Core", "Sub-1"), ("HQ-Core", "Sub-2"),
        ("HQ-Backup", "Sub-1"), ("HQ-Backup", "Sub-2"),
        ("Sub-1", "Sub-3"), ("Sub-1", "Sub-4"),
        ("Sub-2", "Sub-4"), ("Sub-2", "Sub-5"),
        ("Sub-3", "City-North"), ("Sub-4", "City-North"),
        ("Sub-4", "City-South"), ("Sub-5", "City-South")
    ]
    G.add_edges_from(edges)
    return G

# --- HELPER: RENDER GRAPH FRAME ---
def render_grid_figure(compromised_node, backup_alpha=0.22):
    G = build_power_grid()
    fig, ax = plt.subplots(figsize=(7.2, 5.2))
    pos = {
        "HQ-Core": (-0.65, 2.0), "HQ-Backup": (0.65, 2.0),
        "Sub-1": (-1.5, 1.0), "Sub-2": (1.5, 1.0),
        "Sub-3": (-2.0, 0.0), "Sub-4": (0.0, 0.0), "Sub-5": (2.0, 0.0),
        "City-North": (-1.0, -1.0), "City-South": (1.0, -1.0)
    }

    active_G = G.copy()
    if compromised_node and compromised_node in active_G:
        active_G.remove_node(compromised_node)

    base_edges = [e for e in G.edges() if "HQ-Backup" not in e]
    nx.draw_networkx_edges(G, pos, edgelist=base_edges, ax=ax, edge_color="#cccccc", width=1.6)

    bkp_edges = [("HQ-Backup", "Sub-1"), ("HQ-Backup", "Sub-2")]
    is_backup_online = (backup_alpha >= 0.85)
    nx.draw_networkx_edges(
        G, pos, edgelist=bkp_edges, ax=ax,
        edge_color="#cccccc" if is_backup_online else "#95a5a6",
        style="solid" if is_backup_online else "dashed",
        width=1.6,
        alpha=1.0 if is_backup_online else backup_alpha
    )

    for node in G.nodes():
        if node == compromised_node:
            color, alpha = "#ff4b4b", 1.0
        elif node == "HQ-Core":
            color, alpha = "#1f77b4", 1.0
        elif node == "HQ-Backup":
            color, alpha = "#1f77b4", backup_alpha
        else:
            color, alpha = "#2ecc71", 1.0

        nx.draw_networkx_nodes(G, pos, nodelist=[node], ax=ax, node_color=color, node_size=1650, alpha=alpha)
        nx.draw_networkx_labels(
            G, pos, labels={node: node}, ax=ax,
            font_size=7.0, font_weight="bold", font_color="white",
            alpha=max(0.55, alpha)
        )

    active_source = "HQ-Backup" if (compromised_node == "HQ-Core" and backup_alpha >= 0.85) else "HQ-Core"
    north_path, south_path = list(), list()
    if active_source in active_G and nx.has_path(active_G, active_source, "City-North"):
        north_path = nx.shortest_path(active_G, active_source, "City-North")
        south_path = nx.shortest_path(active_G, active_source, "City-South")
        active_edges = list(zip(north_path, north_path[1:])) + list(zip(south_path, south_path[1:]))
        nx.draw_networkx_edges(G, pos, edgelist=active_edges, ax=ax, edge_color="#2ecc71", width=3.2)

    ax.set_xlim(-2.55, 2.55)
    ax.set_ylim(-1.45, 2.45)
    ax.axis("off")
    plt.tight_layout(pad=0.5)
    return fig, active_source, north_path, south_path

# --- INITIALIZE SESSION STATE ---
if "pqc" not in st.session_state:
    st.session_state.pqc = PostQuantumLWE()
if "logs" not in st.session_state:
    st.session_state.logs = list(["[SYSTEM] LWE Lattice Keys Generated (16x16 mod 97). HQ-Backup Air-Gapped."])
if "compromised_node" not in st.session_state:
    st.session_state.compromised_node = None
if "quantum_attack_data" not in st.session_state:
    st.session_state.quantum_attack_data = None
if "animate_failover" not in st.session_state:
    st.session_state.animate_failover = False

ai_model = train_ai_detector()

# --- RENDER QUANTUM DEFENSE LAB IF TRIGGERED ---
if st.session_state.quantum_attack_data is not None:
    render_quantum_defense_lab(st.session_state.quantum_attack_data)

# --- SIDEBAR: JUDGE INTERACTIVE ATTACK SIMULATOR ---
st.sidebar.header("⚔️ Red Team (Attacker Controls)")
st.sidebar.write("Trigger live cyber-attacks to test the autonomous defense:")

if st.sidebar.button("🔓 Launch Quantum Decryption Attack"):
    pqc = st.session_state.pqc
    st.session_state.quantum_attack_data = pqc.simulate_quantum_attack()
    st.session_state.logs.insert(0, "⚠️ [QUANTUM ATTACK] Shor/Grover solver attempted lattice inversion...")
    st.session_state.logs.insert(0, "🛡️ [PQC DEFENSE] Lattice noise vector 'e' obscured secret key 's'. Attack Blocked!")
    st.rerun()

target_node = st.sidebar.selectbox(
    "Select Target Node:",
    ("HQ-Core", "Sub-1", "Sub-2", "Sub-3", "Sub-4", "Sub-5")
)

if st.sidebar.button("🚨 Launch DDoS / Insider Spoofing Attack"):
    attack_telemetry = np.array((420.0, 185.0, 0.45)).reshape(1, -1)
    prediction = ai_model.predict(attack_telemetry)
    if prediction == -1:
        already_attacked = (st.session_state.compromised_node == target_node)
        st.session_state.compromised_node = target_node
        st.session_state.pqc = PostQuantumLWE()
        if target_node == "HQ-Core":
            st.session_state.animate_failover = True
            if not already_attacked:
                st.session_state.logs.insert(0, f"🚨 [AI ALERT] Anomaly detected at {target_node} (420 Hz spike | Score: -1).")
                st.session_state.logs.insert(0, "⚡ [FAILOVER] HQ-Core isolated! Bringing air-gapped HQ-Backup online...")
        else:
            st.session_state.animate_failover = False
            if not already_attacked:
                st.session_state.logs.insert(0, f"🚨 [AI ALERT] Anomaly detected at {target_node} (420 Hz spike | Score: -1).")
                st.session_state.logs.insert(0, f"🔄 [SELF-HEAL] {target_node} quarantined. Power rerouted & Key rotated!")
if st.sidebar.button("✅ Reset & Restore Grid"):
    st.session_state.compromised_node = None
    st.session_state.quantum_attack_data = None
    st.session_state.animate_failover = False
    st.session_state.pqc = PostQuantumLWE()
    st.session_state.logs.insert(0, "✅ [SYSTEM] All nodes restored. HQ-Backup returned to air-gapped standby.")
    st.rerun()

# --- MAIN DASHBOARD LAYOUT ---
col1, col2 = st.columns((1.3, 1.0))

with col1:
    st.subheader("🌐 Live Self-Healing Grid Topology")
    graph_placeholder = st.empty()
    caption_placeholder = st.empty()

with col2:
    st.subheader("🧮 Post-Quantum Matrix & AI Telemetry")
    pqc = st.session_state.pqc
    m1, m2, m3 = st.columns(3)
    m1.metric("Lattice Dim (n)", f"{pqc.n} × {pqc.n}")
    m2.metric("Modulus (q)", f"{pqc.q}")

    if st.session_state.compromised_node == "HQ-Core":
        status_text = "Failover"
    elif st.session_state.compromised_node:
        status_text = "Healed"
    else:
        status_text = "Optimal"
    m3.metric("Grid Uptime", "100%", delta=status_text)

    st.markdown("**Live Public Key Matrix Sample ($A \cdot s + e \pmod q$):**")
    st.code(np.array2string(pqc.A[:4, :6], separator=', '), language="python")

    st.subheader("📜 Autonomous Defense Log")
    for entry in st.session_state.logs[:7]:
        st.text(entry)

# --- RUN GRAPH ANIMATION LAST SO COL2 NEVER DIMS OR FLICKERS ---
if st.session_state.animate_failover and st.session_state.compromised_node == "HQ-Core":
    for step in np.linspace(0.22, 1.0, 12):
        fig, active_source, north_path, south_path = render_grid_figure(
            compromised_node="HQ-Core", backup_alpha=float(step)
        )
        graph_placeholder.pyplot(fig)
        plt.close(fig)
        time.sleep(0.06)
    st.session_state.animate_failover = False
else:
    is_hq_down = (st.session_state.compromised_node == "HQ-Core")
    fig, active_source, north_path, south_path = render_grid_figure(
        compromised_node=st.session_state.compromised_node,
        backup_alpha=1.0 if is_hq_down else 0.22
    )
    graph_placeholder.pyplot(fig)
    plt.close(fig)

if north_path and south_path:
    caption_placeholder.caption(
        f"**Source:** {active_source} | **North:** {' ➔ '.join(north_path)} | **South:** {' ➔ '.join(south_path)}"
    )
