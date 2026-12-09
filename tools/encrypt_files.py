"""重新加密「文件索引」清單並寫入 index.html。
用法：python3 encrypt_files.py files.json ../site/index.html [密碼，預設 admin]
需要：pip install cryptography
files.json 格式：[[資料夾, 檔名, 說明, 日期 YYYY-MM-DD, 連結], ...]
"""
import sys, re, json, os, base64
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
from cryptography.hazmat.primitives import hashes

src, html = sys.argv[1], sys.argv[2]
pw = (sys.argv[3] if len(sys.argv) > 3 else "admin").encode()
files = json.load(open(src, encoding="utf-8"))
salt, iv = os.urandom(16), os.urandom(12)
key = PBKDF2HMAC(hashes.SHA256(), 32, salt, 250000).derive(pw)  # 迭代次數要同 index.html 入面一致
ct = AESGCM(key).encrypt(iv, json.dumps(files, ensure_ascii=False).encode(), None)
b = lambda x: base64.b64encode(x).decode()
c = b(ct)
chunks = ",\n".join(json.dumps(c[i:i + 500]).replace("/", "\\/") for i in range(0, len(c), 500))  # 分行，並將 "/" 寫成 "\/"：Google Apps Script 會將字串入面嘅 // 當註解
enc = '{"s":%s,"i":%s,"c":[\n%s\n]}' % (json.dumps(b(salt)).replace("/", "\\/"), json.dumps(b(iv)).replace("/", "\\/"), chunks)
s = open(html, encoding="utf-8").read()
s, n = re.subn(r"const ENC=\{.*?\};", lambda m: "const ENC=" + enc + ";", s, count=1, flags=re.S)
assert n == 1, "index.html 搵唔到 const ENC"
open(html, "w", encoding="utf-8").write(s)
print(f"OK：{len(files)} 個檔案已加密寫入 {html}")
