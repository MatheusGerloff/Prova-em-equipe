import streamlit as st
import numpy as np
import matplotlib.pyplot as plt
from scipy.integrate import quad

# 1. Configuração de página no estilo "Dashboard" (oculta o menu lateral por padrão)
st.set_page_config(page_title="Acúmulo de Sedimentos", layout="wide", initial_sidebar_state="collapsed")

# Cabeçalho limpo
st.markdown("<h1 style='text-align: center; color: #2c3e50;'>Análise de Deposição de Sedimentos</h1>", unsafe_allow_html=True)
st.markdown("---")

# Função Matemática
def D(t, k):
    return k / (t**3 + 6*t**2 + 11*t + 6)

# 2. Divisão da tela em colunas (Priorizando parâmetros de um lado e cálculos exatos de outro)
col_params, col_metrics = st.columns([1, 2], gap="large")

with col_params:
    st.markdown("### ⚙️ Parâmetros de Entrada")
    st.info("Ajuste os valores para recalcular o sistema em tempo real.")
    
    # Sliders centralizados na tela principal em vez de escondidos no menu lateral
    k = st.slider("Carga Inicial (k)", min_value=10, max_value=500, value=100, step=10)
    T = st.slider("Tempo de Integração (T)", min_value=1, max_value=100, value=50, step=1)

# Cálculos em background
integral_num_1_a_T, _ = quad(D, 1, T, args=(k,))
integral_exata_infinita = (k / 2) * np.log(4/3)

with col_metrics:
    st.markdown("### 📊 Resultados do Volume Acumulado")
    st.write("Valores atualizados com base nos parâmetros inseridos:")
    
    # Uso de st.metric para dar um destaque visual forte aos campos de resultado numérico
    m1, m2 = st.columns(2)
    m1.metric(
        label="Volume em Tempo Finito (Ano 1 a T)", 
        value=f"{integral_num_1_a_T:.4f} ton", 
        delta="Cálculo Numérico", delta_color="off"
    )
    m2.metric(
        label="Volume Máximo Teórico (0 a ∞)", 
        value=f"{integral_exata_infinita:.4f} ton", 
        delta="Cálculo Analítico (Exato)", delta_color="off"
    )

st.markdown("---")

# 3. Visualização Dinâmica mais "Clean" (Focada nos dados)
st.markdown("### Perfil Gráfico de Decaimento D(t)")

# Preparação dos dados
t_plot = np.linspace(0, max(T + 10, 20), 500)
y_plot = D(t_plot, k)

# Configuração do gráfico com Matplotlib
fig, ax = plt.subplots(figsize=(12, 3.5))

# Linha principal com cor sólida e contraste
ax.plot(t_plot, y_plot, color='#2c3e50', linewidth=2.5, label='Taxa de Deposição D(t)')

# Preenchimento suave da área
t_fill = np.linspace(0, T, 500)
y_fill = D(t_fill, k)
ax.fill_between(t_fill, y_fill, color='#3498db', alpha=0.25, label=f'Acúmulo (Anos 0 a {T})')

# Ajustes estéticos (removendo "poluição" visual)
ax.set_xlim(0, max(T + 10, 20))
ax.set_ylim(0, max(y_plot) * 1.1)
ax.set_xlabel('Tempo (anos)', fontsize=10, fontweight='bold', color='#555555')
ax.set_ylabel('Taxa (ton/ano)', fontsize=10, fontweight='bold', color='#555555')

# Remove as bordas superior e direita do gráfico
ax.spines['top'].set_visible(False)
ax.spines['right'].set_visible(False)
ax.spines['left'].set_color('#cccccc')
ax.spines['bottom'].set_color('#cccccc')

# Grade sutil apenas para facilitar a leitura
ax.grid(True, linestyle=':', alpha=0.5, color='#95a5a6')
ax.legend(frameon=False, loc='upper right')

# Renderiza
st.pyplot(fig)