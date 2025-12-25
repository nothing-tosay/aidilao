import urllib.request
import os

model_path = "lid.176.ftz"
if not os.path.exists(model_path):
    print("Đang tải model FastText (~1MB)...")
    url = "https://dl.fbaipublicfiles.com/fasttext/supervised-models/lid.176.ftz"
    urllib.request.urlretrieve(url, model_path)
    print("Tải xong! File lid.176.ftz đã nằm cùng thư mục.")
else:
    print("Model đã tồn tại rồi.")
