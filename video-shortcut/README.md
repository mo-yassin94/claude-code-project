# تنزيل فيديو — iPhone Shortcut

خد اللينك كوبي (فيسبوك، إنستجرام، تيك توك، يوتيوب)، ودوس على الشورت كات من الكنترول سنتر، والفيديو يتحفظ في الصور.

> `dl.py` اتجرّب على لينك فيديو مباشر على لينكس بس. لسه ماتجرّبش على آيفون ولا على المواقع نفسها.

## التجهيز
1. نزّل **a-Shell** من App Store (النسخة الكاملة، مش mini).
2. افتحه واكتب:
   ```
   pip install -U yt-dlp yt-dlp-ejs yt-dlp-apple-webkit-jsi
   ```
3. احفظ `dl.py` في **Files ← On My iPhone ← a-Shell**.

## شورت كات `SaveVid` (الاسم بالظبط)
1. **Get File** (a-Shell): `vid/video.mp4`
2. **Save to Photo Album**
3. **Show Notification**: `الفيديو اتحفظ ✅`

## شورت كات `تنزيل فيديو`
1. **Text** وجواه المتغير **Clipboard**
2. **URL Encode**
3. **Execute Command** (a-Shell)، مع اختيار **Open the app / In App**. مكان `X` حط المتغير **URL Encoded Text**:
   ```
   python3 ~/Documents/dl.py 'X'
   ```

بعدها ضيفه في الكنترول سنتر: **+ ← Add a Control ← Shortcut**.

## الحدود
- الفيديوهات العامة بس؛ الخاصة أو اللي محتاجة تسجيل دخول مش هتنزل.
- الصور مش مدعومة، ولو البوست فيه أكتر من فيديو بينزل أول واحد.
- ماتخرجش من a-Shell وقت التنزيل.
