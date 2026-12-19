"""Builds English versions of the names and notes in index.html's snapshot.
Usage: python3 tools/en_names.py index.html  -> writes the <script id="snapEn"> block."""
import json, re, sys

MULTI = {"عبد الله":"Abdallah","عبد القادر":"Abdelgadir","عبد الرحمن":"Abdelrahman","عبد المنعم":"Abdelmoneim","عبد الكافي":"Abdelkafi","عبد الملك":"Abdelmalik","عبد الماجد":"Abdelmajid","عبد المجيد":"Abdelmajeed","عبد الوهاب":"Abdelwahab","عبد الناصر":"Abdelnasir","عبد العزيز":"Abdelaziz","عبد الباقي":"Abdelbagi","عبد العاطي":"Abdelati","عوض الله":"Awadallah","خير الله":"Khairallah","خادم الله":"Khadimallah","فضل المولى":"Fadl Al-Mawla","حسب الرسول":"Hasab Al-Rasoul","عز الدين":"Izz Al-Din","سيف الدين":"Saif Al-Din","نور الدين":"Nour Al-Din","نصر الدين":"Nasr Al-Din","فخر الدين":"Fakhr Al-Din","فرج الله":"Farajallah","فج النور":"Fajj Al-Nour","شبك النور":"Shabak Al-Nour","عطا الفضيل":"Atta Al-Fudail","محمد الخير":"Mohamed Al-Khair","محمد اللمين":"Mohamed Al-Lamin","محمد سعيد":"Mohamed Saeed","محمد المصطفى":"Mohamed Al-Mustafa","محمد المجتبى":"Mohamed Al-Mujtaba","أم الحسين":"Umm Al-Hussein","أم نعيم":"Umm Naeem","أم هاني":"Umm Hani","أم بشاير":"Umm Bashayir","أم جاهين":"Umm Jahin","حاج حمد":"Haj Hamad","جيب السيد":"Jib Al-Sayyid","حلة يونس":"Hillat Younis","حلة كلي":"Hillat Kuli","أبو شورة":"Abu Shoura","أبو شارب":"Abu Sharib","أسرة الكد":"the Al-Kid family"}

WORD = dict(x.split(":") for x in """آسيا:Asia آمال:Amal آمنة:Amna أبشر:Absher أبكر:Abakar أحلام:Ahlam أحمد:Ahmed أسماء:Asma أماني:Amani أمل:Amal أميرة:Amira أمين:Amin أنس:Anas إبراهيم:Ibrahim إسحاق:Ishaq إسماعيل:Ismail إشراق:Ishraq إلياس:Elias إنصاف:Insaf إيباء:Ibaa إيمان:Iman البرقيق:Al-Burgeig البشر:Al-Bashar البقوق:Al-Bagoug التاج:Al-Taj التجاني:Al-Tijani التوم:Al-Toum التومة:Al-Touma الجعلي:Al-Jaali الحاج:Al-Haj الحسن:Al-Hassan الحسين:Al-Hussein الخديوي:Al-Khedawi الخير:Al-Khair الدسوقي:Al-Dasougi الرشيد:Al-Rashid الرنك:Renk الريح:Al-Rayah الريد:Al-Reid الزين:Al-Zein السارة:Al-Sara السريرة:Al-Sarira السليك:Al-Sulaik الشاذلي:Al-Shazali الشام:Al-Sham الصادق:Al-Sadig الطاهر:Al-Tahir الطيب:Al-Tayeb العبد:Al-Abd العفاية:Al-Afaya العوض:Al-Awad المبارك:Al-Mubarak المدني:Al-Madani المكي:Al-Makki النافشة:Al-Nafsha النعمة:Al-Nima النور:Al-Nour بابكر:Babiker بتول:Batoul بتوهب:Batwahab بخيت:Bakhit بدرية:Badriya بسينة:Busaina بشاير:Bashayir بشرى:Bushra بشير:Bashir بكري:Bakri بلالة:Balala بلة:Bella بلك:Balak بنقلة:Bangala تقوى:Taqwa تماضر:Tumadir تهاني:Tahani تيسير:Taysir جعفر:Jaafar جلال:Jalal جليلة:Jalila جمال:Jamal حاتم:Hatim حامد:Hamid حسن:Hassan حسنين:Hasanein حسينة:Husseina حكمات:Hikmat حليمة:Halima حمد:Hamad حنان:Hanan حنين:Hunain حواء:Hawa حوى:Hawa حياة:Hayat حيدر:Haidar خالد:Khalid ختم:Khatim خديجة:Khadija خضر:Khidir خليل:Khalil خولة:Khawla دان:Dan دانية:Dania درية:Durriya دعاك:Daak رابحة:Rabha رانيا:Rania ربك:Rabak ربيعة:Rabia رجاء:Raja رحاب:Rehab رزان:Razan رقية:Ruqayya ريان:Rayan رية:Riya ريم:Reem زبيدة:Zubaida زروق:Zarroug زهرة:Zahra زهير:Zuhair زينب:Zainab سارة:Sara سامية:Samia ستنا:Sitana ستونة:Sitouna سعاد:Suad سعد:Saad سعدية:Saadiya سعيد:Saeed سعيدة:Saeeda سكينة:Sakina سلمة:Salma سليمان:Suleiman سمهن:Samhan سمية:Sumaya سميح:Samih سومي:Sumi سيدة:Sayyida شكاك:Shakkak شندي:Shendi شهد:Shahd شيماء:Shaimaa صلاح:Salah طارق:Tariq طه:Taha طيفور:Taifour عائشة:Aisha عاتكة:Atika عادل:Adil عاطف:Atif عامر:Amir عايد:Ayid عايدة:Aida عباس:Abbas عبيد:Ubaid عبير:Abeer عثمان:Osman عزة:Azza عصام:Isam علوية:Alawiya علي:Ali عماد:Imad عمر:Omer عوض:Awad عوضية:Awadiya غفيرة:Ghafira فاطمة:Fatima فحل:Fahal كباشي:Kabbashi كتو:Kitto كرار:Karrar كرومة:Karouma كريم:Karim كلثوم:Kulthum كلي:Kuli كمال:Kamal كوثر:Kawthar كيغا:Kiga كيقه:Kiga لبنى:Lubna مبارك:Mubarak مجذوب:Majzoub محجوب:Mahjoub محمد:Mohamed محمود:Mahmoud مختار:Mukhtar مدني:Madani مدينة:Madina مرغني:Mirghani مريم:Mariam مزمل:Muzammil مسرة:Masarra مصطفى:Mustafa معاوية:Muawiya معتصم:Mutasim منال:Manal منن:Minan منى:Muna مهدية:Mahdiya مواهب:Mawahib ميسرة:Maisara نادية:Nadia نجوى:Najwa نجيب:Najib نعمات:Niemat نعمة:Nima نعيمة:Naeema نفيسة:Nafisa نور:Nour نورة:Noura نون:Noon هاجر:Hajar هاشم:Hashim هبة:Hiba هناء:Hanaa وداد:Widad ورّاق:Warrag وليد:Walid ياسر:Yasir ياسين:Yasin يقين:Yaqeen يوسف:Yousif يونس:Younis ود:Wad بن:bin بنت:bint بت:bint أبو:Abu أم:Umm حلة:Hillat الماحي:Al-Mahi فضل:Fadl""".split())

PHRASES = [  # applied in order, before names
 ("ابن — الاسم لاحقاً","son — name to be added"),("بنت — الاسم لاحقاً","daughter — name to be added"),
 ("أبناؤها في فرعه","her children are in his branch"),
 ("توفي في سن ١٦، رحمه الله","died at age 16, may God have mercy on him"),
 ("توفي قبل أن يتزوج","died before marrying"),("توفيت قبل أن تتزوج","died before marrying"),
 ("توفي ولم يتزوج","died unmarried"),("توفي صبياً","died as a boy"),
 ("تزوجت أكثر من مرة ولم تنجب","married more than once, no children"),
 ("لم يتزوج ولم ينجب","never married, no children"),("لم ينجب","no children"),("لم تنجب","no children"),
 ("آخرهم:","the last:"),("زوجتاه: من ربك ومن الرنك","Wives: from Rabak and from Renk"),
 ("زوجتاه:","Wives:"),("زوجته:","Wife:"),("زوجها:","Husband:"),("أمه:","Mother:"),("أمها:","Mother:"),
 ("زوجته من","Wife from"),("أمه من","Mother from"),("أمها من","Mother from"),("وزوجة من","and a wife from"),
 ("يُلقّب","known as"),("تُلقّب","known as"),(" في "," in "),("،",","),
]

def en(text):
    t = text.strip()
    for a, b in PHRASES: t = t.replace(a, b)
    for a in sorted(MULTI, key=len, reverse=True): t = re.sub(r'(?<![\u0600-\u06ff])'+a+r'(?![\u0600-\u06ff])', MULTI[a], t)
    t = re.sub(r'[\u0600-\u06ff\u0651]+', lambda m: WORD.get(m.group(0), m.group(0)), t)
    if re.search(r'[\u0600-\u06ff]', t): raise SystemExit("untranslated: %r -> %r" % (text, t))
    return t

if __name__ == "__main__":
    p = sys.argv[1]; s = open(p, encoding="utf-8").read()
    docs = json.loads(re.search(r'<script type="application/json" id="snap">(.*?)</script>', s, re.S).group(1))["docs"]
    out = {}
    for k, v in docs.items():
        if v.get("del"): continue
        e = {}
        if v.get("name", "").strip(): e["n"] = en(v["name"])
        if v.get("sub", "").strip(): e["s"] = en(v["sub"])
        if e: out[k] = e
    block = '<script type="application/json" id="snapEn">' + json.dumps(out, ensure_ascii=False) + '</script>'
    s = re.sub(r'<script type="application/json" id="snapEn">.*?</script>', lambda m: block, s, flags=re.S) if 'id="snapEn"' in s \
        else s.replace('<script type="application/json" id="snap">', block + '\n<script type="application/json" id="snap">', 1)
    open(p, "w", encoding="utf-8").write(s)
    print(len(out), "entries")
