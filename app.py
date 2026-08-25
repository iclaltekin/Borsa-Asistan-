import streamlit as st
from crewai import Crew, Process
from agents import market_agent, strategist_agent, create_tasks
import os

# Sistemin çalışması için OpenAI API Key gereklidir. 
# Staj sunumu/demosu yaparken buraya kendi gerçek anahtarını girebilirsin.

# Sayfa Tasarımı
st.set_page_config(page_title="Otonom Finans Asistanı", layout="centered")
st.title("📈 Otonom Finansal Analiz Asistanı")
st.markdown("**Agentic Otomasyon ve Finansal Veri Sentezi Demosu**")
st.markdown("---")

# Kullanıcı Giriş Alanı
hisse = st.text_input("Analiz edilecek hisse sembolünü girin (Örnek: THYAO.IS, AAPL):", "THYAO.IS")

# Çalıştırma Butonu
if st.button("Ajanları Çalıştır ve Analiz Et"):
    if hisse:
        with st.spinner(f"{hisse} için ajanlar devrede... Veriler toplanıyor ve strateji raporu yazılıyor..."):
            try:
                # 1. Görevleri hazırlıyoruz
                gorevler = create_tasks(hisse)
                
                # 2. Ekibi (Crew) kuruyoruz
                ekip = Crew(
                    agents=[market_agent, strategist_agent],
                    tasks=gorevler,
                    verbose=True,
                    process=Process.sequential # Sırayla çalış: Önce 1. ajan veriyi çeker, sonra 2. ajan raporu yazar.
                )
                
                # 3. Sisteme "Başla" komutunu veriyoruz
                sonuc = ekip.kickoff()
                
                # 4. Sonuçları ekrana yazdırıyoruz
                st.success("Analiz Tamamlandı!")
                st.markdown("### 📊 Yatırım Stratejisti Raporu")
                st.write(sonuc.raw) # Ajanın ürettiği metni yazdır
                
            except Exception as e:
                st.error("Sistem çalışırken bir hata oluştu.")
                st.warning("Not: Sistemin tam çalışması için kodun başındaki OPENAI_API_KEY kısmına geçerli bir anahtar girmeniz gerekmektedir.")
                st.info(f"Hata detayı: {str(e)}")
    else:
        st.warning("Lütfen analize başlamadan önce bir hisse sembolü girin.")