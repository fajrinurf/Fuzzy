import streamlit as st
import numpy as np
import matplotlib.pyplot as plt

# ==========================================
# 1. MEMBERSHIP FUNCTIONS
# ==========================================

# --- Waktu (Time) ---
def wktsbh(x):
    if x < 5: return 1
    elif 5 <= x < 7: return (7 - x) / (7 - 5)
    else: return 0

def wktpg(x):
    if 5 < x <= 7: return (x - 5) / (7 - 5)
    elif 7 < x <= 10: return 1
    elif 10 < x <= 11: return (11 - x) / (11 - 10)
    else: return 0

def wktsg(x):
    if 10 < x <= 11: return (x - 10) / (11 - 10)
    elif 11 < x <= 14: return 1
    elif 14 < x <= 15: return (15 - x) / (15 - 14)
    else: return 0

def wktsr(x):
    if 14 < x <= 15: return (x - 14) / (15 - 14)
    elif 15 < x <= 17: return 1
    elif 17 < x <= 18: return (18 - x) / (18 - 17)
    else: return 0

def wktmlm(x):
    if x < 17: return 0
    elif 17 <= x < 18: return (x - 17) / (18 - 17)
    else: return 1

# --- Kelembaban (Humidity) ---
def angkrg(x):
    if x < 35: return 1
    elif 35 <= x < 45: return (45 - x) / (45 - 35)
    else: return 0

def angnorm(x):
    if 35 < x <= 45: return (x - 35) / (45 - 35)
    elif 45 < x <= 50: return 1
    elif 50 < x <= 65: return (65 - x) / (65 - 50)
    else: return 0

def anglmb(x):
    if x < 50: return 0
    elif 50 <= x <= 65: return (x - 50) / (65 - 50)
    else: return 1

# --- Suhu (Temperature) ---
def shdingin(x):
    if x < 12: return 1
    elif 12 <= x < 19: return (19 - x) / (19 - 12)
    else: return 0

def shnormal(x):
    if 12 < x <= 19: return (x - 12) / (19 - 12)
    elif 19 < x <= 20: return 1
    elif 20 < x <= 27: return (27 - x) / (27 - 20)
    else: return 0

def shhangat(x):
    if 20 < x <= 27: return (x - 20) / (27 - 20)
    elif 27 < x <= 30: return 1
    elif 30 < x <= 36: return (36 - x) / (36 - 30)
    else: return 0

def shpanas(x):
    if x < 30: return 0
    elif 30 <= x <= 36: return (x - 30) / (36 - 30)
    else: return 1

# --- Kondisi (Output) ---
def kdstutup(x):
    if x < 50: return 1
    elif 50 <= x < 80: return (80 - x) / (80 - 50)
    else: return 0

def kdsbuka(x):
    if x < 50: return 0
    elif 50 <= x <= 80: return (x - 50) / (80 - 50)
    else: return 1


# ==========================================
# 2. STREAMLIT APP UI
# ==========================================

st.set_page_config(page_title="Fuzzy Window Controller", layout="wide")

st.title("🤖 Robot Control System for Window Automation")
st.markdown("This application uses **Fuzzy Logic** to decide whether to **Open** or **Close** a window curtain based on Time, Humidity, and Temperature.")
st.markdown("---")

# --- SIDEBAR INPUTS ---
st.sidebar.header("🎛️ Input Parameters")

input_waktu = st.sidebar.slider("Waktu (Time - Hours)", min_value=0.0, max_value=24.0, value=7.0, step=0.1)
input_kelembaban = st.sidebar.slider("Kelembaban (Humidity - %)", min_value=0.0, max_value=100.0, value=20.0, step=1.0)
input_suhu = st.sidebar.slider("Suhu (Temperature - °C)", min_value=-10.0, max_value=50.0, value=30.0, step=1.0)

st.sidebar.markdown("---")
# Number of samples for defuzzification (Centroid method precision)
num_samples = st.sidebar.number_input("Defuzzification Samples", min_value=10, max_value=1000, value=100, step=10)


# ==========================================
# 3. FUZZIFICATION & VISUALIZATION
# ==========================================

st.subheader("1. Fuzzification (Membership Functions)")

col1, col2, col3 = st.columns(3)

# --- PLOT WAKTU ---
with col1:
    st.markdown("**Waktu (Time)**")

    # Calculate membership values
    val_subuh = wktsbh(input_waktu)
    val_pagi = wktpg(input_waktu)
    val_siang = wktsg(input_waktu)
    val_sore = wktsr(input_waktu)
    val_malam = wktmlm(input_waktu)

    # Display values
    st.write(f"Subuh: `{val_subuh:.2f}`")
    st.write(f"Pagi: `{val_pagi:.2f}`")
    st.write(f"Siang: `{val_siang:.2f}`")
    st.write(f"Sore: `{val_sore:.2f}`")
    st.write(f"Malam: `{val_malam:.2f}`")

    # Plot
    fig1, ax1 = plt.subplots(figsize=(5, 3))
    x_range = np.arange(0, 24.1, 0.1)
    ax1.plot(x_range, [wktsbh(x) for x in x_range], label='Subuh', color='blue')
    ax1.plot(x_range, [wktpg(x) for x in x_range], label='Pagi', color='orange')
    ax1.plot(x_range, [wktsg(x) for x in x_range], label='Siang', color='green')
    ax1.plot(x_range, [wktsr(x) for x in x_range], label='Sore', color='red')
    ax1.plot(x_range, [wktmlm(x) for x in x_range], label='Malam', color='purple')
    ax1.axvline(input_waktu, color='black', linestyle='--', linewidth=1.5, label='Input')
    ax1.set_title('Membership Function: Waktu')
    ax1.legend(fontsize='small')
    st.pyplot(fig1)

# --- PLOT KELEMBABAN ---
with col2:
    st.markdown("**Kelembaban (Humidity)**")

    # Calculate membership values
    val_kering = angkrg(input_kelembaban)
    val_normal_hum = angnorm(input_kelembaban)
    val_lembab = anglmb(input_kelembaban)

    # Display values
    st.write(f"Kering: `{val_kering:.2f}`")
    st.write(f"Normal: `{val_normal_hum:.2f}`")
    st.write(f"Lembab: `{val_lembab:.2f}`")

    # Plot
    fig2, ax2 = plt.subplots(figsize=(5, 3))
    x_range = np.arange(0, 101, 1)
    ax2.plot(x_range, [angkrg(x) for x in x_range], label='Kering', color='red')
    ax2.plot(x_range, [angnorm(x) for x in x_range], label='Normal', color='green')
    ax2.plot(x_range, [anglmb(x) for x in x_range], label='Lembab', color='blue')
    ax2.axvline(input_kelembaban, color='black', linestyle='--', linewidth=1.5, label='Input')
    ax2.set_title('Membership Function: Kelembaban')
    ax2.legend(fontsize='small')
    st.pyplot(fig2)

# --- PLOT SUHU ---
with col3:
    st.markdown("**Suhu (Temperature)**")

    # Calculate membership values
    val_dingin = shdingin(input_suhu)
    val_normal_temp = shnormal(input_suhu)
    val_hangat = shhangat(input_suhu)
    val_panas = shpanas(input_suhu)

    # Display values
    st.write(f"Dingin: `{val_dingin:.2f}`")
    st.write(f"Normal: `{val_normal_temp:.2f}`")
    st.write(f"Hangat: `{val_hangat:.2f}`")
    st.write(f"Panas: `{val_panas:.2f}`")

    # Plot
    fig3, ax3 = plt.subplots(figsize=(5, 3))
    x_range = np.arange(-10, 51, 1)
    ax3.plot(x_range, [shdingin(x) for x in x_range], label='Dingin', color='blue')
    ax3.plot(x_range, [shnormal(x) for x in x_range], label='Normal', color='green')
    ax3.plot(x_range, [shhangat(x) for x in x_range], label='Hangat', color='orange')
    ax3.plot(x_range, [shpanas(x) for x in x_range], label='Panas', color='red')
    ax3.axvline(input_suhu, color='black', linestyle='--', linewidth=1.5, label='Input')
    ax3.set_title('Membership Function: Suhu')
    ax3.legend(fontsize='small')
    st.pyplot(fig3)


# ==========================================
# 4. INFERENCE ENGINE (RULES)
# ==========================================
st.markdown("---")
st.subheader("2. Inference Engine")

# Mapping indices to values
# Waktu: 0=Subuh, 1=Pagi, 2=Siang, 3=Sore, 4=Malam
waktu_vals = [val_subuh, val_pagi, val_siang, val_sore, val_malam]
# Suhu: 0=Dingin, 1=Normal, 2=Hangat, 3=Panas
suhu_vals = [val_dingin, val_normal_temp, val_hangat, val_panas]
# Kelembaban: 0=Kering, 1=Normal, 2=Lembab
humi_vals = [val_kering, val_normal_hum, val_lembab]

# Initialize max activation for each output
# We use max() aggregation
max_buka = 0.0
max_tutup = 0.0

active_rules = []

# Iterate through all combinations (5 * 4 * 3 = 60 rules)
for i in range(5): # Waktu
    for j in range(4): # Suhu
        for k in range(3): # Kelembaban
            # Calculate rule firing strength (Min)
            alpha = min(waktu_vals[i], suhu_vals[j], humi_vals[k])

            if alpha > 0:
                decision = ""

                # Apply Logic from Notebook

                # Rule BUKA (Open)
                # IF (Waktu = Pagi|Siang|Sore) AND (Kelembaban = Kering) AND (Suhu = Dingin|Normal)
                is_day = (i == 1 or i == 2 or i == 3)

                if is_day and (k == 0) and (j == 0 or j == 1):
                    decision = "Buka"
                # IF (Waktu = Pagi|Siang|Sore) AND (Kelembaban = Normal) [Any Suhu]
                elif is_day and (k == 1):
                    decision = "Buka"
                # IF (Waktu = Pagi|Siang|Sore) AND (Kelembaban = Lembab) [Any Suhu]
                elif is_day and (k == 2):
                    decision = "Buka"
                else:
                    decision = "Tutup"

                # Aggregation (Max)
                if decision == "Buka":
                    max_buka = max(max_buka, alpha)
                else:
                    max_tutup = max(max_tutup, alpha)

                waktu_labels = ['Subuh', 'Pagi', 'Siang', 'Sore', 'Malam']
                suhu_labels = ['Dingin', 'Normal', 'Hangat', 'Panas']
                humi_labels = ['Kering', 'Normal', 'Lembab']

                active_rules.append(f"IF Waktu is **{waktu_labels[i]}** AND Suhu is **{suhu_labels[j]}** AND Humidity is **{humi_labels[k]}** THEN **{decision}** (α={alpha:.2f})")

with st.expander("Show Active Rules"):
    for rule in active_rules:
        st.markdown(f"- {rule}")

col_inf1, col_inf2 = st.columns(2)
col_inf1.metric("Max Activation for OPEN (Buka)", f"{max_buka:.3f}")
col_inf2.metric("Max Activation for CLOSE (Tutup)", f"{max_tutup:.3f}")


# ==========================================
# 5. DEFUZZIFICATION (Centroid)
# ==========================================
st.markdown("---")
st.subheader("3. Defuzzification (Result)")

# Generate points for integration (Centroid)
x_points = np.linspace(0, 100, num_samples)
y_points = []

for x in x_points:
    # Aggregated fuzzy output set
    # The output is the UNION (MAX) of the clipped output membership functions
    mu_tutup = min(max_tutup, kdstutup(x)) # Clip Tutup
    mu_buka = min(max_buka, kdsbuka(x))    # Clip Buka

    y = max(mu_tutup, mu_buka) # Aggregation
    y_points.append(y)

y_points = np.array(y_points)

# Calculate Centroid
if np.sum(y_points) == 0:
    centroid = 50.0 # Default/Fallback
else:
    centroid = np.sum(x_points * y_points) / np.sum(y_points)

# Visualization of Output
fig_out, ax_out = plt.subplots(figsize=(10, 4))
x_range_out = np.arange(0, 101, 1)

# Original Shapes (dashed)
ax_out.plot(x_range_out, [kdstutup(x) for x in x_range_out], 'r--', alpha=0.3, label='Tutup (Original)')
ax_out.plot(x_range_out, [kdsbuka(x) for x in x_range_out], 'g--', alpha=0.3, label='Buka (Original)')

# Clipped Shapes (filled)
ax_out.fill_between(x_points, y_points, color='blue', alpha=0.4, label='Aggregated Output')

# Centroid Line
ax_out.axvline(centroid, color='black', linewidth=3, label=f'Centroid: {centroid:.2f}')

ax_out.set_title('Output Membership Function & Defuzzification')
ax_out.set_xlabel('Window State (0=Closed, 100=Open)')
ax_out.legend()
st.pyplot(fig_out)

# Final Decision Logic
# Based on the notebook, higher value means Open.
# Usually, Mamdani crisp value is thresholded.
# Notebook logic:
# if mamdani < 50: garis = max(tutup, buka) (Logic in notebook was mostly for drawing the line height)
# Let's interpret the crisp value.
# 0-50 -> Close, 50-100 -> Open seems reasonable given the MFs crossing at 50-65 roughly.
# Actually, looking at the graph: Tutup drops 80->50, Buka rises 50->80.
# Intersection is at 65.
# Let's use 50 as the middle ground or just display the state based on comparison.

final_decision = "UNKNOWN"
if centroid < 50:
    final_decision = "CLOSE (Tutup)"
    decision_color = "red"
else:
    final_decision = "OPEN (Buka)"
    decision_color = "green"

st.markdown(f"### Final Result: <span style='color:{decision_color}'>{final_decision}</span>", unsafe_allow_html=True)
st.markdown(f"**Crisp Output Value**: `{centroid:.2f}`")

st.info("Note: The decision is based on the centroid value. < 50 is considered Closed, >= 50 is considered Open.")
