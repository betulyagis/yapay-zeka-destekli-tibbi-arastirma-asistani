# Yapay Zekâ Destekli Tıbbi Araştırma Asistanı

## Proje Hakkında

Yapay Zekâ Destekli Tıbbi Araştırma Asistanı, bilimsel makalelerin incelenmesini, analiz edilmesini ve birden fazla araştırmanın karşılaştırılmasını kolaylaştırmak amacıyla geliştirilmiş Python tabanlı bir uygulamadır.

Uygulama, kullanıcıların PDF formatındaki bilimsel makaleleri yükleyerek yapay zekâ desteğiyle makaleleri analiz etmelerini, farklı araştırmaların bulgularını karşılaştırmalarını ve yüklenen kaynaklara dayalı sorularına yanıt almalarını sağlar.

## Özellikler

- **PubMed Araştırması:** PubMed üzerinden bilimsel makale arama.
- **PDF Yükleme:** Birden fazla bilimsel makaleyi aynı anda yükleme.
- **Metin Çıkarma:** PDF dosyalarındaki metinleri sayfa numaralarıyla birlikte çıkarma.
- **Yapay Zekâ Destekli Analiz:** Makalelerin amaç, yöntem, bulgu ve sonuçlarının incelenmesi.
- **Makaleleri Karşılaştırma:** Birden fazla makalenin ortak ve farklı yönlerini analiz etme.
- **RAG Tabanlı Soru-Cevap:** Yüklenen makalelerden ilgili metin parçalarını bularak soruları kaynaklara dayalı yanıtlama.
- **Hibrit Bilgi Erişimi:** TF-IDF ve BM25 yöntemlerinden yararlanarak soruyla ilgili metin parçalarını belirleme.
- **Kaynak ve Alıntı Doğrulama:** Oluşturulan yanıtlardaki kaynak ve alıntıların yüklenen makale metinleriyle uyumunu kontrol etme.
- **Soru Geçmişi:** Önceki soruları ve yanıtları görüntüleme.

## Kullanılan Teknolojiler

- Python
- Streamlit
- Google Gemini API
- PubMed API (NCBI E-utilities)
- PyPDF
- Requests
- Scikit-learn
- Python-dotenv

## Kurulum

Projeyi bilgisayarınıza indirdikten sonra gerekli kütüphaneleri yükleyin:

```bash
pip install -r requirements.txt
```

Google Gemini API anahtarınızı proje klasöründe bulunan `.env` dosyasına aşağıdaki şekilde tanımlayın:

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
4. Yapay zekâ destekli analiz özelliğini kullanın.
5. Birden fazla makalenin bulgularını karşılaştırın.
6. Yüklediğiniz makaleler hakkında sorular sorun.
7. Yanıtlardaki kaynak ve alıntı bilgilerini inceleyin.

## Sınırlılıklar

- PDF dosyalarından metin çıkarma işlemi yapılmaktadır.
- Görsel, grafik ve tablolar doğrudan analiz edilmemektedir.
- Yanıtlar, yüklenen makalelerden çıkarılabilen metin içerikleriyle sınırlıdır.
- Kaynak ve alıntı doğrulaması, alıntının kaynak metinde bulunup bulunmadığını kontrol eder; bilimsel doğruluğu tek başına garanti etmez.
- Yapay zekâ tarafından oluşturulan sonuçlar bilimsel değerlendirme amacıyla kontrol edilmelidir.

## Önemli Not

Bu uygulama bilimsel araştırmaları ve literatür inceleme süreçlerini desteklemek amacıyla geliştirilmiştir. Tanı koyma, tedavi önerme veya profesyonel tıbbi karar verme amacı taşımaz.

## Proje Ekibi

- Elifnaz Düzce
- Betül Yağış
