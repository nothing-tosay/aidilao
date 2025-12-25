from django.shortcuts import render
import fasttext

model = fasttext.load_model('lid.176.ftz')

LANG_NAMES = {
    'vi': 'Tiếng Việt', 'en': 'Tiếng Anh', 'fr': 'Tiếng Pháp',
    'zh': 'Tiếng Trung', 'ja': 'Tiếng Nhật', 'ko': 'Tiếng Hàn',
    'es': 'Tiếng Tây Ban Nha', 'ru': 'Tiếng Nga', 'th': 'Tiếng Thái',
    'id': 'Tiếng Indonesia', 'ms': 'Tiếng Mã Lai', 'hi': 'Tiếng Hindi',
}

def detect_language(text):
    if not text.strip():
        return "Không có nội dung"
    
    # Thay thế xuống dòng bằng khoảng trắng (giúp detect chính xác hơn)
    text = text.replace('\n', ' ')

    # CHỈ GỌI PREDICT 1 LẦN DUY NHẤT
    labels, scores = model.predict(text, k=1)
    
    label = labels[0]        # ví dụ: '__label__vi'
    score = scores[0]        # ví dụ: 0.99234
    
    lang_code = label.replace('__label__', '')
    lang_name = LANG_NAMES.get(lang_code, lang_code.upper())
    
    return f"{lang_name} ({lang_code}) - Độ tin cậy: {score:.2%}"

def home(request):
    result = ""
    if request.method == "POST":
        text = request.POST.get("text", "")
        result = detect_language(text)
    
    return render(request, "home.html", {"result": result})