import streamlit as st
from core.hardware_check import get_system_specs
from core.model_manager import download_model
from core.translator_core import ChattyEngine

APP_NAME = "Chatty - Easy Going Translator"
st.set_page_config(page_title=APP_NAME, layout="wide", page_icon="🚀")

# Inițializare variabile de sesiune
if 'ready' not in st.session_state: st.session_state['ready'] = False
if 'last_result' not in st.session_state: st.session_state['last_result'] = ""
if 'source_lang' not in st.session_state: st.session_state['source_lang'] = "Detectare automată"
if 'target_lang' not in st.session_state: st.session_state['target_lang'] = "Engleză"

def trigger_translation(mode):
    """Funcție centralizată pentru a preveni crash-urile la re-execuție"""
    if st.session_state.get('input_text'):
        with st.spinner(f"⚡ Se generează varianta {mode}..."):
            try:
                res = st.session_state['engine'].translate(
                    text=st.session_state['input_text'],
                    source_lang=st.session_state.get('source_lang', "Detectare automată"),
                    target_lang=st.session_state.get('target_lang', "Engleză"),
                    style=mode
                )
                st.session_state['last_result'] = res
            except Exception as e:
                st.error(f"Eroare motor: {e}")
    else:
        st.warning("Te rog să introduci un text!")

# --- UI ---
if not st.session_state['ready']:
    st.title("🤖 Chatty - Setup")
    if st.button("🚀 PORNEȘTE MOTORUL"):
        specs = get_system_specs()
        m_type = "Massive" if specs['ram'] >= 16 else "Light"
        path = download_model(model_type=m_type)
        st.session_state['engine'] = ChattyEngine(path)
        st.session_state['ready'] = True
        st.rerun()
else:
    st.title(f"🚀 {APP_NAME}")
    
    col1, col2 = st.columns([1, 1.2]) # Col2 mai lată pentru vizibilitate
    
    with col1:
        st.selectbox("Limbă sursă", ["Detectare automată", "Română", "Engleză", "Spaniolă"], key="source_lang")
        st.text_area("Text de tradus:", height=150, key="input_text", placeholder="Scrie aici...")
        
        # Butonul Standard care pornește fluxul
        if st.button("✨ TRADUCERE STANDARD", use_container_width=True):
            trigger_translation("Standard")
        
    with col2:
        st.selectbox("Limbă destinație", ["Română", "Engleză", "Spaniolă"], key="target_lang")
        if st.session_state['last_result']:
            # Folosim st.code pentru butonul de Copy inclus nativ
            st.code(st.session_state['last_result'], language="text")
            
            # --- Butoane de Rafinare (apar doar după prima traducere) ---
            st.write("---")
            st.caption("Ajustează stilul dacă rezultatul standard nu te mulțumește:")
            
            ref_col1, ref_col2 = st.columns(2)
            with ref_col1:
                if st.button("🍻 Stil Colocvial", use_container_width=True):
                    trigger_translation("Casual")
            with ref_col2:
                if st.button("⚙️ Stil Oficial / Tehnic", use_container_width=True):
                    trigger_translation("Technical")
        else:
            st.info("Rezultatul va apărea aici după ce apeși butonul de traducere.")