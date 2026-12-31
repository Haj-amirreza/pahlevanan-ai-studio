# انتخاب ابزار برای آرشیو فارسی

بررسی مستندات و مخزن‌ها در ۲۰۲۶/۱۲/۳۱. README سی مخزن پیوندشده از طریق GitHub خوانده یا دسترسی آن کنترل شد. مسیر قدیمی Praat به مخزن فعلی اصلاح شد. این بررسی آزمایش روی ویدئوهای سریال نیست. اولویت با اجرای محلی روی لپ‌تاپ با ۱۶ گیگابایت رم و ۴ گیگابایت حافظهٔ گرافیکی است. برچسب‌های مجوز مربوط به هسته یا کد هستند مگر اینکه وزن هم تصریح شده باشد. در نصب واقعی نسخه، شناسهٔ commit، وزن، مجوز و وابستگی‌ها را ثابت کنید.

|کار|انتخاب و جایگزین|مزیت، محدودیت و روش آزمون|
|---|---|---|
|۱. قاب و برش|[FFmpeg](https://github.com/FFmpeg/FFmpeg) با LGPL یا GPL وابسته به build و [PySceneDetect](https://github.com/Breakthrough/PySceneDetect) با BSD-3-Clause|اول زمان واقعی فریم با ffprobe و سپس تشخیص تطبیقی. آستانهٔ ثابت FFmpeg ارزان‌تر است. فلاش، حرکت سریع و دیزالو را جدا بشمارید.|
|۲. تطبیق نقش|[DINOv2](https://github.com/facebookresearch/dinov2) کوچک، Apache-2.0 و [cvat](https://github.com/CVAT-ai/cvat) هسته MIT|از برش تأییدشده بردار بسازید و نزدیک‌ترین نمونه‌ها را بازبینی کنید. CVAT برای برچسب و بازبینی است. چهره، لباس و قامت را جدا بسنجید. یک فصل را برای آزمون کنار بگذارید.|
|۳. شیء و محیط|[GroundingDINO](https://github.com/IDEA-Research/GroundingDINO) و [SAM 2](https://github.com/facebookresearch/sam2) هر دو Apache-2.0 برای کد اصلی|اولی کادر با عبارت متنی، دومی ماسک و پیگیری در یک نما. هیچ‌یک نام محله را نمی‌داند. روی ۴ گیگ از کادر دستی و بردار پس‌زمینه شروع کنید. با هر برش پیگیری را از نو آغاز کنید.|
|۴. OCR|[Tesseract fas](https://github.com/tesseract-ocr/tessdata) و [EasyOCR](https://github.com/JaidedAI/EasyOCR)، Apache-2.0|تیتر ثابت را از چند فریم ادغام و با fas+eng روی CPU بخوانید. برای متن پراکنده EasyOCR با fa و en را امتحان کنید. خطا را یک بار با املای اصلی و یک بار با ی و ک یکسان‌شده بسنجید.|
|۵. گفتار فارسی|[faster-whisper](https://github.com/SYSTRAN/faster-whisper) و [whisper.cpp](https://github.com/ggml-org/whisper.cpp) و [Whisper](https://github.com/openai/whisper)، MIT|مدل چندزبانه small روی CPU با INT8 و زبان fa نقطهٔ شروع است. whisper.cpp برای نصب سبک و کوانتیزه. مدل‌های en. برای فارسی مناسب نیستند. نرخ خطای نام خاص را جدا بسنجید.|
|۶. گویندگان|[pyannote-audio](https://github.com/pyannote/pyannote-audio) با کد MIT و [Community-1](https://huggingface.co/pyannote/speaker-diarization-community-1) با CC BY 4.0|دریافت اولیه با پذیرش شروط و توکن، سپس محلی. خروجی انحصاری برای اتصال به زیرنویس و خروجی عادی برای حفظ هم‌پوشانی. در حجم کم برچسب دستی معیار مقایسه است.|
|۷. صدای فارسی|[Praat](https://github.com/praat/praat.github.io) با GPL، [Piper](https://github.com/OHF-Voice/piper1-gpl) با GPL-3.0 و [مدل امیر](https://huggingface.co/rhasspy/piper-voices/blob/main/fa/fa_IR/amir/medium/MODEL_CARD)|Praat برای زیر و بمی و مکث، Piper برای تست صدای عمومی فارسی ۲۲۰۵۰ هرتز. کارت مدل CC0 را برای داده ذکر می‌کند. مجوز خود وزن را جدا کنترل کنید. [نسخهٔ قدیمی](https://github.com/rhasspy/piper) بایگانی شده است.|
|۸. شیء سه‌بعدی|[TripoSR](https://github.com/VAST-AI-Research/TripoSR) با MIT شامل وزن، [Hunyuan3D-2](https://github.com/Tencent-Hunyuan/Hunyuan3D-2) با [شرایط اختصاصی](https://github.com/Tencent-Hunyuan/Hunyuan3D-2/blob/main/LICENSE)|طبق README اولی حدود ۶ گیگ، دومی ۶ برای شکل و مجموع ۱۶ برای شکل و بافت. هر دو بالاتر از بودجهٔ پیش‌فرض. شرایط Tencent محدودیت قلمرویی از جمله اتحادیه اروپا، بریتانیا و کره جنوبی دارد. پشت جسم تک‌نما حدس است.|
|۹. محیط سه‌بعدی|[colmap](https://github.com/colmap/colmap) با BSD-3-Clause و [nerfstudio](https://github.com/nerfstudio-project/nerfstudio) با Apache-2.0|COLMAP برای تطبیق چنددید و دوربین، Nerfstudio برای بازنمایی نماها. نقاشی تخت با حرکت لایه‌ها اغلب اختلاف منظر معتبر ندارد. در آن حالت طرح دستی فضا از روی شواهد دقیق‌تر است.|
|۱۰. ریگ و حرکت|[blender](https://github.com/blender/blender) با GPL و [godot](https://github.com/godotengine/godot) با MIT|Rigify در Blender برای ساخت ریگ، Godot برای بازهدف‌گیری حرکت و آزمون اسکلت. در مرحلهٔ آینده مقیاس، لغزش کف پا و تماس دو حریف را با حرکت آزمایشی مستقل بسنجید.|
|۱۱. موسیقی و افکت|[lmms](https://github.com/LMMS/lmms) با GPL و [audiocraft](https://github.com/facebookresearch/audiocraft) با کد MIT و وزن CC BY-NC 4.0|LMMS برای آهنگسازی مستقل محلی و افکت مصنوعی مناسب‌تر است. وزن‌های MusicGen و AudioGen را برای کار تجاری پیش‌فرض نگیرید. مجوز نمونه‌های صوتی جداست.|
|۱۲. داده و مرور|[SQLite](https://github.com/sqlite/sqlite) هسته مالکیت عمومی، [datasette](https://github.com/simonw/datasette) و [streamlit](https://github.com/streamlit/streamlit) با Apache-2.0|اکنون Markdown کافی است. برای جست‌وجوی وسیع SQLite و Datasette فقط‌خواندنی. برای فرم بازبینی و اصلاح، Streamlit با اعتبارسنجی و سابقهٔ تغییر.|
|۱۳. اتصال|[MCP Python SDK](https://github.com/modelcontextprotocol/python-sdk) و [fastapi](https://github.com/fastapi/fastapi)، MIT|MCP برای خواندن محدود رکورد و FastAPI برای صف پردازش. کارهای تکراری را مستقیم در اسکریپت انجام دهید. مدل فقط ابهام‌ها را ببیند.|

## پردازش زبان فارسی

[Ravan](https://github.com/Lockedindev0/ravan) با MIT برای آماده‌سازی متن جهت خوانش است. [Zir-o-Zebar](https://github.com/mallahyari/zir-o-zebar) برای حرکت‌گذاری مرورگری است. مجوز اصلی MIT با استثنای وابستگی‌ها و فونت‌های OFL است. هر دو مخزن و LICENSE مستقیماً بررسی شدند. متن اصیل، نسخهٔ جست‌وجو و متن آمادهٔ خوانش در سه فیلد مستقل بمانند. تلفظ صَفی، صفّار، معیّر و مفرد با صدای منبع کنترل شود. متن بازنویسی‌شده وارد رونوشت اصلی نشود.

## هزینهٔ قابل محاسبه

|گزینه|مبنای عمومی|مثال برنامه‌ریزی|
|---|---|---|
|محلی|برای اجرای مستقیم ابزارهای آزاد روی سخت‌افزار موجود، کارمزد API صفر است. [بنچمارک faster-whisper](https://github.com/SYSTRAN/faster-whisper#benchmark) برای ۱۳ دقیقه ورودی، small و INT8 روی i7-12700K با ۸ رشته، ۱۰۲ ثانیه و ۱۴۷۷ مگابایت RAM گزارش می‌کند.|برای رایانهٔ هدف زمان اندازه‌گیری نشده. مصرف فرضی ۱۰۰ وات برای ۱۰ ساعت برابر یک کیلووات‌ساعت است. نرخ قبض، استهلاک، ذخیره‌سازی و وقت بازبین اضافه می‌شود.|
|اجاره|[Runpod RTX 4090](https://www.runpod.io/gpu-models/rtx-4090) با ۲۴ گیگ، از ۰٫۸۹ دلار برای ساعت GPU|۲ ساعت از ۱٫۷۸ و ۱۰ ساعت از ۸٫۹۰ دلار، پیش از ذخیره‌سازی، انتقال، زمان بیکاری و مالیات. ساعت GPU با ساعت ویدئو فرق دارد.|
|رونویسی API|[نرخ OpenAI](https://platform.openai.com/pricing/) برای gpt-4o-mini-transcribe حدود ۰٫۰۰۳ و gpt-4o-transcribe حدود ۰٫۰۰۶ دلار بر دقیقه|۹۰ دقیقه حدود ۰٫۲۷ یا ۰٫۵۴ دلار. اگر ۷۸ قسمت هرکدام ۳۰ دقیقه باشند، ۲۳۴۰ دقیقه حدود ۷٫۰۲ یا ۱۴٫۰۴ دلار. مدت واقعی و اجازهٔ ارسال هنوز مشخص نیست.|

قبل از سفارش قیمت را دوباره کنترل کنید. هزینهٔ واقعی هر ساعت ویدئو برابر است با مجموع برق، اجاره، API، ذخیره و دستمزد بازبینی تقسیم بر ساعات منبع. برای مقایسه، همان ده دقیقه را در هر گزینه اجرا و زمان کل، بیشینهٔ حافظه، تعداد اصلاح‌ها و هزینهٔ بازبینی ثبت کنید. هیچ سرویس پولی یا مدل سنگینی اجرا نشده است.

## حداقل تبادل داده

برای MCP سه فراخوانی خواندنی پیشنهاد می‌شود. get_episode(id) یک ردیف، list_gaps(limit,cursor) حداکثر ۲۰ مورد و get_evidence(id) فقط نشانی و زمان‌کد برگرداند. API محلی شناسهٔ کار را برگرداند و فایل حجیم نزد پردازشگر بماند. کلیدها، صوت و محتوای خصوصی وارد مخزن عمومی نشوند.
