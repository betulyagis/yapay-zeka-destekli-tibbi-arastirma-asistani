# Yapay Zekâ Destekli Tıbbi Araştırma Asistanı

## Proje Hakkında

Yapay Zekâ Destekli Tıbbi Araştırma Asistanı, bilimsel makalelerin incelenmesini, analiz edilmesini ve 
karşılaştırılmasını kolaylaştırmak amacıyla geliştirilmiş Python tabanlı bir uygulamadır.

Uygulama, kullanıcıların PDF formatındaki bilimsel makaleleri yükleyerek yapay zekâ desteğiyle makaleler hakkında
bilgi edinmelerini ve yüklenen kaynaklar üzerinden sorularına yanıt almalarını sağlar.

## Özellikler

- **PubMed Araştırması:** PubMed üzerinden bilimsel makale arama.
- **PDF Yükleme:** Birden fazla bilimsel makaleyi aynı anda yükleme.
- **Metin Çıkarma:** PDF dosyalarındaki metinleri sayfa numaralarıyla birlikte çıkarma.
- **Yapay Zekâ Destekli Analiz:** Makalelerin amaç, yöntem, bulgu ve sonuçlarının incelenmesi.
- **Makaleleri Karşılaştırma:** Birden fazla makalenin ortak ve farklı yönlerini analiz etme.
- **Soru-Cevap Sistemi:** Yüklenen makalelerin içeriğine dayalı soruları yanıtlama.
- **Soru Geçmişi:** Önceki soruları ve yanıtları görüntüleme.

## Kullanılan Teknolojiler

- Python
- Streamlit
- Google Gemini API
- PubMed API
- PyPDF

## Kurulum

Projeyi bilgisayarınıza indirdikten sonra gerekli kütüphaneleri yükleyin:

```bash
pip install -r requirements.txt
```

Google Gemini API anahtarınızı `.env` dosyasında aşağıdaki şekilde tanımlayın:

```env
GEMINI_API_KEY=API_ANAHTARINIZ
```

Uygulamayı çalıştırmak için:

```bash
streamlit run app.py
```

## Kullanım

1. Uygulamayı başlatın.
2. PubMed üzerinden bilimsel makale arayın veya PDF dosyalarınızı yükleyin.
3. Yüklenen makalelerin metinlerini inceleyin.
4. Yapay zekâ destekli makale analizi ve karşılaştırma özelliklerini kullanın.
5. Yüklediğiniz makaleler hakkında sorular sorun.

## Sınırlılıklar

- PDF dosyalarından metin çıkarma işlemi yapılmaktadır.
- Görsel, grafik ve tablolar henüz doğrudan analiz edilmemektedir.
- Yanıtlar yüklenen makalelerin çıkarılabilen metin içerikleriyle sınırlıdır.
- Yapay zekâ tarafından oluşturulan sonuçlar bilimsel değerlendirme amacıyla kontrol edilmelidir.

## Önemli Not

Bu uygulama bilimsel araştırmaları ve literatür inceleme süreçlerini desteklemek amacıyla geliştirilmiştir.
Tanı koyma, tedavi önerme veya profesyonel tıbbi karar verme amacı taşımaz.

Proje ekibi:
Elifnaz Düzce
Betül yağış
