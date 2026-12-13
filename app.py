
import streamlit as st
import requests
from dotenv import load_dotenv
import os

load_dotenv()
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

st.set_page_config(
    page_title="Yapay Zekâ Destekli Tıbbi Araştırma Asistanı",
    page_icon="🔬",
    layout="wide"
)


st.markdown("""
<style>

.stApp {
    background-color: #F5F8FC;
}

h1, h2, h3 {
    color: #17365D;
}

.stButton > button {
    background-color: #17365D;
    color: white;
    border-radius: 8px;
    border: none;
    padding: 0.5rem 1rem;
}

.stButton > button:hover {
    background-color: #254F7C;
    color: white;
}

</style>
""", unsafe_allow_html=True)


def gemini_analiz_et(metin):
    url = "https://generativelanguage.googleapis.com/v1beta/models/gemini-3.5-flash-lite:generateContent"

    basliklar = {
        "Content-Type": "application/json",
        "x-goog-api-key": GEMINI_API_KEY
    }

    veri = {
        "contents": [{
            "parts": [{
                "text": metin
            }]
        }]
    }

    cevap = requests.post(
        url,
        headers=basliklar,
        json=veri,
        timeout=120
    )

    cevap.raise_for_status()

    sonuc = cevap.json()
    return sonuc["candidates"][0]["content"]["parts"][0]["text"]


import xml.etree.ElementTree as ET
from pypdf import PdfReader
from io import BytesIO

st.title("🔬 Yapay Zekâ Destekli Tıbbi Araştırma Asistanı")

st.markdown(
    """
    <p style="font-size:17px; color:#52657A;">
        Bilimsel makaleleri keşfedin, araştırma dosyalarınızı analiz edin
        ve yapay zekâ desteğiyle akademik çalışmalarınızı kolaylaştırın.
    </p>
    """,
    unsafe_allow_html=True
)

st.divider()

# -------------------------------
# 1. PUBMED MAKALE ARAMA
# -------------------------------

st.header("📚 Bilimsel Makale Ara")
st.caption("PubMed veri tabanında araştırma konunuza uygun bilimsel yayınları bulun.")

konu = st.text_input("Araştırmak istediğiniz konuyu yazın:")

if st.button("Makale Ara"):

    if konu.strip():

        try:
            arama_url = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi"

            arama_parametreleri = {
                "db": "pubmed",
                "term": konu,
                "retmax": 5,
                "retmode": "json"
            }

            cevap = requests.get(
                arama_url,
                params=arama_parametreleri,
                timeout=30
            )
            cevap.raise_for_status()

            veriler = cevap.json()
            makale_idleri = veriler["esearchresult"]["idlist"]

            if makale_idleri:

                detay_url = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi"

                detay_parametreleri = {
                    "db": "pubmed",
                    "id": ",".join(makale_idleri),
                    "retmode": "xml"
                }

                detay_cevap = requests.get(
                    detay_url,
                    params=detay_parametreleri,
                    timeout=30
                )
                detay_cevap.raise_for_status()

                kok = ET.fromstring(detay_cevap.content)

                st.subheader("Bulunan Bilimsel Makaleler")

                for makale in kok.findall(".//PubmedArticle"):

                    baslik = makale.findtext(
                        ".//ArticleTitle",
                        default="Başlık bulunamadı"
                    )

                    yazarlar = []

                    for yazar in makale.findall(".//Author"):
                        soyad = yazar.findtext("LastName", default="")
                        ad = yazar.findtext("ForeName", default="")

                        if soyad or ad:
                            yazarlar.append(f"{ad} {soyad}".strip())

                    yil = makale.findtext(
                        ".//PubDate/Year",
                        default="Yıl bilgisi bulunamadı"
                    )

                    ozet_parcalari = []

                    for parca in makale.findall(".//Abstract/AbstractText"):
                        metin = "".join(parca.itertext())
                        bolum = parca.attrib.get("Label", "")

                        if bolum:
                            ozet_parcalari.append(f"{bolum}: {metin}")
                        else:
                            ozet_parcalari.append(metin)

                    ozet = "\n\n".join(ozet_parcalari)

                    pmid = makale.findtext(".//PMID", default="")

                    with st.expander(baslik):
                        st.write("**Yazarlar:**", ", ".join(yazarlar) or "Bulunamadı")
                        st.write("**Yayın yılı:**", yil)
                        st.write("**Özet:**", ozet or "Özet bulunamadı.")

                        if pmid:
                            st.markdown(
                                f"[PubMed bağlantısı](https://pubmed.ncbi.nlm.nih.gov/{pmid}/)"
                            )

            else:
                st.warning("Makale bulunamadı.")

        except Exception as hata:
            st.error(f"PubMed arama hatası: {hata}")

    else:
        st.warning("Lütfen bir araştırma konusu girin.")


# -------------------------------
# 2. PDF MAKALE YÜKLEME
# -------------------------------

st.divider()

st.header("📄 Bilimsel Makale PDF Yükleme")
st.caption(
    "Araştırmak istediğiniz bilimsel makaleleri PDF formatında yükleyerek "
    "yapay zekâ destekli analiz ve karşılaştırma işlemlerini gerçekleştirebilirsiniz."
)

st.write(
    "Bir veya birden fazla bilimsel makale PDF dosyası yükleyebilirsiniz."
)


yuklenen_dosyalar = st.file_uploader(
    "Analiz etmek istediğiniz PDF makalelerini seçin:",
    type=["pdf"],
    accept_multiple_files=True
)

makale_metinleri = []
if yuklenen_dosyalar:

    st.success(f"{len(yuklenen_dosyalar)} PDF dosyası yüklendi.")

    for dosya in yuklenen_dosyalar:

        st.subheader(dosya.name)

        try:
            pdf = PdfReader(BytesIO(dosya.getvalue()))

            metin = ""

            for sayfa_no, sayfa in enumerate(pdf.pages, start=1):
                sayfa_metni = sayfa.extract_text() or ""
                metin += f"\n[PDF SAYFA {sayfa_no}]\n"
                metin += sayfa_metni + "\n"

            if metin.strip():

                makale_metinleri.append({
    "ad": dosya.name,
    "metin": metin
})

                st.success("Makale metni başarıyla çıkarıldı.")
                st.write(f"Sayfa sayısı: {len(pdf.pages)}")
                st.write(f"Karakter sayısı: {len(metin)}")

                with st.expander("Yüklenen Makale Metnini Görüntüle"):
                    st.caption(
    "Bu bölümde, yüklediğiniz PDF dosyasından okunabilen metin içeriği "
    "görüntülenmektedir. Görsel, grafik ve tablo gibi içerikler bu aşamada "
    "doğrudan analiz edilmemektedir."
)
                    st.text(metin[:10000])

                if st.button(
                    "Yapay zekâ ile analiz et",
                    key=f"analiz_{dosya.name}"
                ):

                    if not GEMINI_API_KEY:
                        st.error(
                            "API anahtarı bulunamadı. .env dosyasını kontrol edin."
                        )

                    else:
                        with st.spinner("Makale analiz ediliyor..."):

                            istem = f"""
Sen bilimsel makaleleri inceleyen bir tıbbi araştırma asistanısın.

Aşağıdaki makaleyi yalnızca verilen metne dayanarak analiz et.

Şu başlıkları kullan:

1. Araştırmanın amacı
2. Kullanılan materyal ve yöntem
3. Araştırmanın örneklemi
4. Temel bulgular
5. Araştırmanın sonuçları
6. Çalışmanın sınırlılıkları
7. Önemli kanıt parçaları ve bunların PDF sayfa numaraları

Kurallar:
- Metinde bulunmayan bilgileri uydurma.
- Bilgiye ulaşılamıyorsa "Makalede belirtilmemiş" yaz.
- Bulgular ile araştırmacıların yorumlarını birbirinden ayır.
- Önemli iddiaların yanında ilgili PDF sayfa numarasını belirt.
- Kesin olmayan bilgileri kesinmiş gibi sunma.

MAKALE METNİ:
{metin}
"""

                            try:
                                sonuc = gemini_analiz_et(istem)

                                st.subheader("🤖 Yapay Zekâ Analiz Sonucu")
                                st.markdown(sonuc)

                            except Exception as hata:
                                st.error(
                                    f"Analiz sırasında hata oluştu: {hata}"
                                )

            else:
                st.warning(
                    "Bu PDF'den metin çıkarılamadı. "
                    "Dosya taranmış görüntülerden oluşuyor olabilir."
                )

        except Exception as hata:
            st.error(f"PDF okunurken hata oluştu: {hata}")
    
    st.divider()
    st.subheader("📊 Birden Fazla Makaleyi Karşılaştır")

    if len(makale_metinleri) >= 2:

        if st.button("Makaleleri Karşılaştır"):

            if not GEMINI_API_KEY:
                st.error("API anahtarı bulunamadı.")

            else:
                with st.spinner("Makaleler karşılaştırılıyor..."):

                    karsilastirma_metni = ""

                    for makale in makale_metinleri:
                        karsilastirma_metni += (
                            f"\n\nMAKALE ADI: {makale['ad']}\n"
                            f"MAKALE METNİ:\n{makale['metin']}\n"
                        )

                    

                    istem = f"""
Sen bilimsel literatür incelemesi yapan, kanıta dayalı çalışan
bir tıbbi araştırma asistanısın.

Aşağıdaki bilimsel makaleleri yalnızca kendilerine ait metinlere
dayanarak karşılaştır.

ÖNEMLİ:
Her makalenin metni, kendisine ait MAKALE ADI etiketiyle başlar.
Makalelerin bilgilerini birbirine karıştırma.

KARŞILAŞTIRMA BAŞLIKLARI:

1. Makalelerin ortak noktaları
- Ortak araştırma konularını ve bulguları açıkla.
- Ortak noktaların hangi makalelerde bulunduğunu belirt.

2. Makalelerin farklılıkları
- Araştırma amaçlarını, kapsamlarını ve yaklaşımlarını karşılaştır.
- Derleme ve özgün araştırma gibi çalışma türlerini ayırt et.
- Yayın yıllarını belirt.

3. Birbiriyle çelişen bulgular
- Gerçek bir bilimsel çelişki olup olmadığını değerlendir.
- Farklı sonuçların tür, örneklem, yöntem veya deney koşullarından
kaynaklanıp kaynaklanmadığını incele.
- Çelişki bulunmuyorsa bunu açıkça belirt.

4. Kullanılan yöntemlerin karşılaştırılması
- Araştırma yöntemlerini ayrı ayrı açıkla.
- Kullanılan analiz, ölçüm ve deney tekniklerini belirt.
- Yöntem farklılıklarının sonuçları nasıl etkileyebileceğini değerlendir.

5. Araştırma örneklemlerinin karşılaştırılması
- İncelenen organizmaları, örneklem büyüklüklerini ve özelliklerini belirt.
- Derleme makalelerinde tek bir örneklem bulunmadığını dikkate al.

6. Temel bulguların karşılaştırılması
- Önemli bulguları ayrı ayrı açıkla.
- Sayısal sonuçları yalnızca metinde açıkça verildiğinde kullan.
- Bulguların hangi makaleye ait olduğunu belirt.

7. Araştırmaların sınırlılıkları
- Her makalenin belirttiği sınırlılıkları açıkla.
- Yazarların tartıştığı belirsizlikleri ve olası karıştırıcı faktörleri belirt.
- Makalede belirtilmeyen sınırlılıkları varmış gibi sunma.

8. Kaynak ilişkisi ve kanıt düzeyi
- Makalelerin birbirlerine atıf yapıp yapmadığını incele.
- Bir derleme makalesinin diğer makaledeki araştırmayı kaynak
olarak kullanıp kullanmadığını belirt.
- Aynı araştırmanın iki makalede ele alınmasını iki bağımsız
deneysel kanıt gibi sunma.
- Kanıtların deneysel, gözlemsel veya derleme niteliğinde
olduğunu birbirinden ayır.

9. Araştırmaların güvenilirliği ve kanıt sınırlılıkları

- Her makalenin araştırma tasarımını ve kanıt düzeyini değerlendir.
- Örneklem büyüklüğünün ve örneklem özelliklerinin sonuçlara
  etkisini incele.
- Kullanılan yöntemlerin araştırma sorusunu yanıtlamak için
  ne ölçüde uygun olduğunu değerlendir.
- Ölçüm ve analiz yöntemlerinden kaynaklanabilecek sınırlılıkları belirt.
- Sonuçların başka türlere, popülasyonlara veya koşullara
  genellenebilirliğini değerlendir.
- Araştırmacıların belirttiği olası karıştırıcı faktörleri açıkla.
- Makalede bulunmayan bilgiler üzerinden güvenilirlik
  değerlendirmesi uydurma.
- Kesin bir güvenilirlik puanı verme; değerlendirmeni
  metindeki kanıtlara dayandır.

10. Genel değerlendirme
- İki makalenin birbirini nasıl tamamladığını açıkla.
- Birlikte değerlendirildiklerinde hangi bilimsel çıkarımların
yapılabileceğini belirt.
- Kanıtların yetersiz olduğu konularda kesin hüküm verme.

KAYNAK GÖSTERME KURALLARI:

- Makale adlarını verilen dosya adlarıyla aynen kullan.
- Her makaleye Makale 1, Makale 2 gibi bir numara ver.
- Önemli bilgilerin yanında ilgili makale numarasını belirt.
- PDF sayfa numaralarını yalnızca [PDF SAYFA ...] işaretlerinden
yararlanarak ver.
- Sayfa numarasından emin değilsen numara uydurma.
- Metinde bulunmayan yazar, tarih, deney veya kaynak bilgisi ekleme.
- Bir makalenin kaynak gösterdiği başka bir çalışmayı,
incelenen makalenin kendi deneyi gibi sunma.

BİLİMSEL GÜVENİLİRLİK KURALLARI:

- İstatistiksel olarak anlamlı sonuçları, klinik veya biyolojik
  açıdan kesin kanıt olarak yorumlama.
- Yüzde ve oranları aktarırken mümkünse ilgili grup büyüklüklerini
  belirt; yüzdelik fark ile yüzde puan farkını birbirine karıştırma.
- Yalnızca verilen metinleri kullan.
- Bulgular ile yazar yorumlarını birbirinden ayır.
- Gerçek bir çelişki yoksa çelişki oluşturma.
- İlişki bulunmasını doğrudan neden-sonuç ilişkisi olarak yorumlama.
- Kesin olmayan bilgileri kesinmiş gibi sunma.
- Bilgi bulunmuyorsa "Metinde belirtilmemiş" yaz.

YAZIM BİÇİMİ:

- Türkçe ve akademik bir dil kullan.
- Başlıkları düzenli biçimde oluştur.
- Makalelerin temel özelliklerini karşılaştırmalı bir tabloyla göster.
- Gereksiz tekrar yapma.
- Dosya adlarını cümlelerin ortasında parçalama.

MAKALELER:
{karsilastirma_metni}
"""




                    try:
                        sonuc = gemini_analiz_et(istem)

                        st.subheader("Makalelerin Karşılaştırma Sonucu")
                        st.markdown(sonuc)

                    except Exception as hata:
                        st.error(
                            f"Karşılaştırma sırasında hata oluştu: {hata}"
                        )

    else:
        st.info(
            "Makaleleri karşılaştırabilmek için en az iki PDF yüklemelisiniz."
        )
    
    
    st.divider()

    st.subheader("💬 Yüklenen Makalelere Soru Sor")
    st.caption(
    "Yüklediğiniz bilimsel makalelerin içeriğine dayanarak "
    "sorularınızı yanıtlayabilirsiniz."
)

    if "soru_gecmisi" not in st.session_state:
        st.session_state.soru_gecmisi = []

    # Önceki soruları ve yanıtları göster
    for soru, yanit in st.session_state.soru_gecmisi:
        st.markdown("**Sorunuz:**")
        st.write(soru)

        st.markdown("**Yanıt:**")
        st.markdown(yanit)

        st.divider()

    # Yeni soru formu
    with st.form("soru_formu", clear_on_submit=True):

        kullanici_sorusu = st.text_area(
            "Makaleler hakkında merak ettiğiniz soruyu yazın:"
        )

        soruyu_gonder = st.form_submit_button("Soruyu Yanıtla")

    if soruyu_gonder:

        if not GEMINI_API_KEY:
            st.error("API anahtarı bulunamadı.")

        elif not kullanici_sorusu.strip():
            st.warning("Lütfen bir soru yazın.")

        else:
            with st.spinner("Makaleler inceleniyor ve sorunuz yanıtlanıyor..."):

                tum_makaleler = ""

                for makale in makale_metinleri:
                    tum_makaleler += (
                        f"\n\nMAKALE ADI: {makale['ad']}\n"
                        f"MAKALE METNİ:\n{makale['metin']}\n"
                    )

                istem = f"""
Sen kanıta dayalı çalışan bir tıbbi araştırma asistanısın.

Kullanıcının sorusunu yalnızca aşağıda verilen makale
metinlerine dayanarak yanıtla.

KURALLAR:
- Yalnızca yüklenen makalelerdeki bilgileri kullan.
- Makalelerde bulunmayan bilgileri uydurma.
- Yanıtında hangi makaleden yararlandığını belirt.
- Mümkün olduğunda PDF sayfa numarasını belirt.
- Bulgular ile araştırmacıların yorumlarını birbirinden ayır.
- Bilgi bulunmuyorsa bunu açıkça söyle.
- Kesin olmayan bilgileri kesinmiş gibi sunma.
- Türkçe ve anlaşılır bir dil kullan.
- Tıbbi teşhis veya tedavi önerisi verme.

KULLANICININ SORUSU:
{kullanici_sorusu}

YÜKLENEN MAKALELER:
{tum_makaleler}
"""

                try:
                    sonuc = gemini_analiz_et(istem)

                    st.session_state.soru_gecmisi.append(
                        (kullanici_sorusu, sonuc)
                    )

                    st.rerun()

                except Exception as hata:
                    st.error(
                        f"Soru yanıtlanırken hata oluştu: {hata}"
                    )
