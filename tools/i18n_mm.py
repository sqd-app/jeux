"""Textes propres à Mot mystère, 23 langues. Les textes communs sont dans assets/sqd-i18n.js.

r2, r3, m2 et m3 reprennent les textes de Vrai ou Fake ; miss et hit ceux de Plus ou Moins.
{n} = nombre d'essais (règle), {v} = valeur.
Pour modifier un texte : le changer ici, puis réinjecter dans la démo :
    python3 tools/i18n_mm.py catalogue/mot-mystere/index.html
"""
import json, os, re, sys

ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ICI)
from i18n_core import load

NEW = ['game', 'title', 'intro', 'r1', 'allSeen', 'm1', 'hint', 'enter', 'skip', 'word', 'tries', 'tries1', 'short']
FROM_VOF = ['r2', 'r3', 'm2', 'm3']
FROM_PM = ['miss', 'hit']
N = ' '

S = {
 'fr': ['Mot mystère', 'Mot <span>mystère</span>', 'Un indice, un mot caché, 6 essais. Trouve-le avant les autres.',
        'pour trouver un max de mots.', 'Tu as fait le tour des mots' + N + '!', 'Pas facile, ces mots' + N + '! Regarde le récap.',
        'Vert : bien placée. Jaune : dans le mot, mais ailleurs. Gris : absente.', 'Entrée', 'Passer',
        'Le mot' + N + ': {v}', 'Trouvé en {v} essais', 'Trouvé du premier coup' + N + '!', 'Pas assez de lettres'],
 'en': ['Mystery Word', 'Mystery <span>Word</span>', 'One clue, one hidden word, 6 tries. Find it first.',
        'to find as many words as you can.', 'That’s every word!', 'Tricky words, right? Check the recap.',
        'Green: right spot. Yellow: in the word, wrong spot. Grey: not in it.', 'Enter', 'Skip',
        'The word: {v}', 'Found in {v} tries', 'Found first time!', 'Not enough letters'],
 'es': ['Palabra misteriosa', 'Palabra <span>misteriosa</span>', 'Una pista, una palabra oculta, 6 intentos. Encuéntrala antes que nadie.',
        'para encontrar el máximo de palabras.', '¡Ya no quedan palabras!', '¡Nada fáciles estas palabras! Mira el resumen.',
        'Verde: bien colocada. Amarillo: está, pero en otro sitio. Gris: no está.', 'Enviar', 'Pasar',
        'La palabra: {v}', 'Encontrada en {v} intentos', '¡A la primera!', 'Faltan letras'],
 'it': ['Parola misteriosa', 'Parola <span>misteriosa</span>', 'Un indizio, una parola nascosta, 6 tentativi. Trovala per primo.',
        'per trovare più parole possibile.', 'Parole finite!', 'Mica facili queste parole! Guarda il riepilogo.',
        'Verde: al posto giusto. Giallo: c’è, ma altrove. Grigio: non c’è.', 'Invio', 'Salta',
        'La parola: {v}', 'Trovata in {v} tentativi', 'Al primo colpo!', 'Mancano lettere'],
 'de': ['Geheimwort', 'Geheim<span>wort</span>', 'Ein Hinweis, ein verstecktes Wort, 6 Versuche. Finde es als Erstes.',
        'um so viele Wörter wie möglich zu finden.', 'Keine Wörter mehr übrig!', 'Gar nicht so leicht, oder? Schau dir die Auswertung an.',
        'Grün: richtige Stelle. Gelb: im Wort, falsche Stelle. Grau: nicht drin.', 'Enter', 'Weiter',
        'Das Wort: {v}', 'In {v} Versuchen gefunden', 'Beim ersten Versuch!', 'Zu wenige Buchstaben'],
 'nl': ['Geheim woord', 'Geheim <span>woord</span>', 'Eén hint, één verborgen woord, 6 pogingen. Vind het als eerste.',
        'om zoveel mogelijk woorden te vinden.', 'Alle woorden gehad!', 'Lastige woorden, hè? Bekijk het overzicht.',
        'Groen: juiste plek. Geel: zit erin, andere plek. Grijs: zit er niet in.', 'Enter', 'Overslaan',
        'Het woord: {v}', 'Gevonden in {v} pogingen', 'In één keer goed!', 'Te weinig letters'],
 'pt': ['Palavra mistério', 'Palavra <span>mistério</span>', 'Uma pista, uma palavra escondida, 6 tentativas. Descobre-a primeiro.',
        'para descobrir o máximo de palavras.', 'Já não há mais palavras!', 'Nada fáceis estas palavras! Vê o resumo.',
        'Verde: no sítio certo. Amarelo: está, mas noutro sítio. Cinzento: não está.', 'Enviar', 'Passar',
        'A palavra: {v}', 'Descoberta em {v} tentativas', 'À primeira!', 'Faltam letras'],
 'pt-br': ['Palavra misteriosa', 'Palavra <span>misteriosa</span>', 'Uma pista, uma palavra escondida, 6 tentativas. Descubra antes de todo mundo.',
        'para descobrir o máximo de palavras.', 'Acabaram as palavras!', 'Nada fáceis essas palavras! Veja o resumo.',
        'Verde: no lugar certo. Amarelo: está, mas em outro lugar. Cinza: não está.', 'Enviar', 'Pular',
        'A palavra: {v}', 'Descoberta em {v} tentativas', 'De primeira!', 'Faltam letras'],
 'ru': ['Загаданное слово', 'Загаданное <span>слово</span>', 'Подсказка, загаданное слово и 6 попыток. Отгадай первым.',
        'чтобы отгадать как можно больше слов.', 'Слова закончились!', 'Непростые слова, правда? Посмотри итоги.',
        'Зелёный: на своём месте. Жёлтый: есть, но в другом месте. Серый: нет в слове.', 'Ввод', 'Пропустить',
        'Слово: {v}', 'Отгадано с {v} попыток', 'С первой попытки!', 'Не хватает букв'],
 'pl': ['Tajemnicze słowo', 'Tajemnicze <span>słowo</span>', 'Jedna podpowiedź, ukryte słowo, 6 prób. Znajdź je pierwszy.',
        'żeby odgadnąć jak najwięcej słów.', 'Koniec słów!', 'Niełatwe te słowa! Zobacz podsumowanie.',
        'Zielony: dobre miejsce. Żółty: jest, ale gdzie indziej. Szary: brak.', 'Enter', 'Pomiń',
        'Słowo: {v}', 'Odgadnięte w {v} próbach', 'Za pierwszym razem!', 'Za mało liter'],
 'ro': ['Cuvântul misterios', 'Cuvântul <span>misterios</span>', 'Un indiciu, un cuvânt ascuns, 6 încercări. Găsește-l primul.',
        'ca să găsești cât mai multe cuvinte.', 'Gata cuvintele!', 'Nu-s ușoare cuvintele astea! Vezi rezumatul.',
        'Verde: la locul ei. Galben: e în cuvânt, dar în altă parte. Gri: lipsește.', 'Enter', 'Sari',
        'Cuvântul: {v}', 'Găsit din {v} încercări', 'Din prima!', 'Prea puține litere'],
 'cs': ['Tajné slovo', 'Tajné <span>slovo</span>', 'Jedna nápověda, skryté slovo, 6 pokusů. Najdi ho jako první.',
        'na uhodnutí co nejvíce slov.', 'Slova došla!', 'Nebyla to snadná slova! Podívej se na přehled.',
        'Zelená: správné místo. Žlutá: ve slově, jinde. Šedá: chybí.', 'Enter', 'Přeskočit',
        'Slovo: {v}', 'Uhodnuto na {v} pokusů', 'Hned napoprvé!', 'Málo písmen'],
 'sk': ['Tajné slovo', 'Tajné <span>slovo</span>', 'Jedna nápoveda, skryté slovo, 6 pokusov. Nájdi ho ako prvý.',
        'na uhádnutie čo najviac slov.', 'Slová sa minuli!', 'Neboli to ľahké slová! Pozri sa na prehľad.',
        'Zelená: správne miesto. Žltá: v slove, inde. Sivá: chýba.', 'Enter', 'Preskočiť',
        'Slovo: {v}', 'Uhádnuté na {v} pokusov', 'Hneď na prvýkrát!', 'Málo písmen'],
 'hu': ['Rejtett szó', 'Rejtett <span>szó</span>', 'Egy tipp, egy rejtett szó, 6 próba. Találd meg elsőként.',
        'hogy minél több szót kitalálj.', 'Elfogytak a szavak!', 'Nem voltak könnyűek! Nézd meg az összesítőt.',
        'Zöld: jó helyen. Sárga: benne van, de máshol. Szürke: nincs benne.', 'Enter', 'Kihagyom',
        'A szó: {v}', '{v} próbából megvan', 'Elsőre megvan!', 'Kevés a betű'],
 'tr': ['Gizli kelime', 'Gizli <span>kelime</span>', 'Bir ipucu, gizli bir kelime, 6 deneme. İlk sen bul.',
        'olabildiğince çok kelime bulmak için.', 'Kelimeler bitti!', 'Kolay değildi, değil mi? Özete bak.',
        'Yeşil: doğru yerde. Sarı: kelimede var, başka yerde. Gri: yok.', 'Gir', 'Geç',
        'Kelime: {v}', '{v} denemede bulundu', 'İlk denemede!', 'Harf eksik'],
 'th': ['คำปริศนา', 'คำ<span>ปริศนา</span>', 'หนึ่งคำใบ้ หนึ่งคำลับ 6 ครั้ง หาให้เจอก่อนใคร',
        'เพื่อหาคำให้ได้มากที่สุด', 'เล่นครบทุกคำแล้ว!', 'คำยากใช่ไหมล่ะ ดูสรุปกัน',
        'เขียว: ถูกตำแหน่ง เหลือง: มีในคำแต่ผิดตำแหน่ง เทา: ไม่มี', 'ตกลง', 'ข้าม',
        'คำตอบ: {v}', 'เจอใน {v} ครั้ง', 'เจอตั้งแต่ครั้งแรก!', 'ตัวอักษรไม่ครบ'],
 'zh-hans': ['神秘单词', '神秘<span>单词</span>', '一条提示，一个隐藏单词，6 次机会。抢先猜出来。',
        '尽可能多地猜出单词。', '单词都玩完了！', '这些词不简单吧？看看总结。',
        '绿色：位置正确。黄色：有这个字母，但位置不对。灰色：没有。', '确认', '跳过',
        '单词：{v}', '{v} 次猜中', '一次猜中！', '字母不够'],
 'zh-hant': ['神秘單詞', '神秘<span>單詞</span>', '一條提示，一個隱藏單詞，6 次機會。搶先猜出來。',
        '盡可能多地猜出單詞。', '單詞都玩完了！', '這些詞不簡單吧？看看總結。',
        '綠色：位置正確。黃色：有這個字母，但位置不對。灰色：沒有。', '確認', '跳過',
        '單詞：{v}', '{v} 次猜中', '一次猜中！', '字母不夠'],
 'ms': ['Perkataan Misteri', 'Perkataan <span>Misteri</span>', 'Satu petunjuk, satu perkataan tersembunyi, 6 cubaan. Cari dulu.',
        'untuk meneka seberapa banyak perkataan.', 'Perkataan sudah habis!', 'Susah juga, kan? Lihat ringkasan.',
        'Hijau: tempat betul. Kuning: ada, tapi di tempat lain. Kelabu: tiada.', 'Masuk', 'Langkau',
        'Perkataan: {v}', 'Ditemui dalam {v} cubaan', 'Kali pertama terus!', 'Huruf tidak cukup'],
 'ar': ['الكلمة الغامضة', 'الكلمة <span>الغامضة</span>', 'تلميح واحد، كلمة مخفية، 6 محاولات. اعثر عليها قبل الجميع.',
        'للعثور على أكبر عدد من الكلمات.', 'انتهت الكلمات!', 'كلمات صعبة، أليس كذلك؟ انظر إلى الملخص.',
        'أخضر: في مكانه. أصفر: موجود في مكان آخر. رمادي: غير موجود.', 'إدخال', 'تخطَّ',
        'الكلمة: {v}', 'عُثر عليها في {v} محاولات', 'من أول محاولة!', 'الحروف غير كافية'],
 'ko': ['미스터리 단어', '미스터리 <span>단어</span>', '힌트 하나, 숨은 단어 하나, 기회는 6번. 가장 먼저 찾아보세요.',
        '최대한 많은 단어를 찾아보세요.', '단어를 모두 풀었어요!', '쉽지 않았죠? 요약을 확인해 보세요.',
        '초록: 제자리. 노랑: 단어에 있지만 다른 자리. 회색: 없음.', '확인', '건너뛰기',
        '정답: {v}', '{v}번 만에 찾음', '한 번에 찾았어요!', '글자가 부족해요'],
 'vi': ['Từ bí ẩn', 'Từ <span>bí ẩn</span>', 'Một gợi ý, một từ ẩn, 6 lượt đoán. Tìm ra trước mọi người.',
        'để tìm được càng nhiều từ càng tốt.', 'Đã hết từ rồi!', 'Không dễ đâu nhỉ? Xem phần tổng kết.',
        'Xanh lá: đúng chỗ. Vàng: có trong từ, sai chỗ. Xám: không có.', 'Nhập', 'Bỏ qua',
        'Từ đúng: {v}', 'Tìm ra sau {v} lượt', 'Đoán trúng ngay lần đầu!', 'Chưa đủ chữ cái'],
 'ja': ['ミステリーワード', 'ミステリー<span>ワード</span>', 'ヒントはひとつ、隠れた単語、チャンスは6回。誰より早く当てよう。',
        'できるだけ多くの単語を当てよう。', '単語は全部出たよ！', 'なかなか難しいでしょ？まとめを確認しよう。',
        '緑：位置も正解。黄：文字はあるが位置が違う。灰：含まれない。', '決定', 'スキップ',
        '正解：{v}', '{v}回で正解', '一発で正解！', '文字が足りない'],
}

# Bouton Valider sous le clavier (clé enter), consigne du 1er essai et exemple de l'accueil
EXTRA = {
 "enter": {
  "fr": "Valider",
  "en": "Submit",
  "es": "Validar",
  "it": "Conferma",
  "de": "Bestätigen",
  "nl": "Bevestigen",
  "pt": "Validar",
  "pt-br": "Confirmar",
  "ru": "Проверить",
  "pl": "Sprawdź",
  "ro": "Verifică",
  "cs": "Ověřit",
  "sk": "Overiť",
  "hu": "Mehet",
  "tr": "Onayla",
  "th": "ยืนยัน",
  "zh-hans": "确定",
  "zh-hant": "確定",
  "ms": "Hantar",
  "ar": "تأكيد",
  "ko": "확인",
  "vi": "Xác nhận",
  "ja": "決定"
 },
 "start": {
  "fr": "Tape un mot de {n} lettres, puis Valider.",
  "en": "Type a {n}-letter word, then Submit.",
  "es": "Escribe una palabra de {n} letras y pulsa Validar.",
  "it": "Scrivi una parola di {n} lettere, poi Conferma.",
  "de": "Tipp ein Wort mit {n} Buchstaben, dann Bestätigen.",
  "nl": "Typ een woord van {n} letters en tik op Bevestigen.",
  "pt": "Escreve uma palavra de {n} letras e carrega em Validar.",
  "pt-br": "Digite uma palavra de {n} letras e toque em Confirmar.",
  "ru": "Введи слово из {n} букв и нажми «Проверить».",
  "pl": "Wpisz słowo z {n} liter i naciśnij Sprawdź.",
  "ro": "Scrie un cuvânt de {n} litere, apoi Verifică.",
  "cs": "Napiš slovo o {n} písmenech a klepni na Ověřit.",
  "sk": "Napíš slovo s {n} písmenami a ťukni na Overiť.",
  "hu": "Írj be egy {n} betűs szót, majd Mehet.",
  "tr": "{n} harfli bir kelime yaz, sonra Onayla.",
  "th": "พิมพ์คำ {n} ตัวอักษร แล้วกดยืนยัน",
  "zh-hans": "输入一个 {n} 个字母的单词，然后点确定。",
  "zh-hant": "輸入一個 {n} 個字母的單詞，然後點確定。",
  "ms": "Taip perkataan {n} huruf, kemudian Hantar.",
  "ar": "اكتب كلمة من {n} أحرف ثم اضغط تأكيد.",
  "ko": "{n}글자 단어를 입력하고 확인을 누르세요.",
  "vi": "Gõ một từ {n} chữ cái rồi bấm Xác nhận.",
  "ja": "{n}文字の単語を入力して、決定を押そう。"
 },
 "exTitle": {
  "fr": "Exemple",
  "en": "Example",
  "es": "Ejemplo",
  "it": "Esempio",
  "de": "Beispiel",
  "nl": "Voorbeeld",
  "pt": "Exemplo",
  "pt-br": "Exemplo",
  "ru": "Пример",
  "pl": "Przykład",
  "ro": "Exemplu",
  "cs": "Příklad",
  "sk": "Príklad",
  "hu": "Példa",
  "tr": "Örnek",
  "th": "ตัวอย่าง",
  "zh-hans": "示例",
  "zh-hant": "示例",
  "ms": "Contoh",
  "ar": "مثال",
  "ko": "예시",
  "vi": "Ví dụ",
  "ja": "例"
 },
 "exOk": {
  "fr": "{v} : bonne lettre, bien placée",
  "en": "{v}: right letter, right spot",
  "es": "{v}: letra correcta, bien colocada",
  "it": "{v}: lettera giusta, al posto giusto",
  "de": "{v}: richtiger Buchstabe, richtige Stelle",
  "nl": "{v}: juiste letter, juiste plek",
  "pt": "{v}: letra certa, no sítio certo",
  "pt-br": "{v}: letra certa, no lugar certo",
  "ru": "{v}: верная буква на своём месте",
  "pl": "{v}: dobra litera, dobre miejsce",
  "ro": "{v}: literă corectă, la locul ei",
  "cs": "{v}: správné písmeno, správné místo",
  "sk": "{v}: správne písmeno, správne miesto",
  "hu": "{v}: jó betű, jó helyen",
  "tr": "{v}: doğru harf, doğru yerde",
  "th": "{v}: ตัวอักษรถูก ตำแหน่งถูก",
  "zh-hans": "{v}：字母和位置都对",
  "zh-hant": "{v}：字母和位置都對",
  "ms": "{v}: huruf betul, tempat betul",
  "ar": "{v}: حرف صحيح في مكانه",
  "ko": "{v}: 글자와 자리 모두 맞음",
  "vi": "{v}: đúng chữ, đúng chỗ",
  "ja": "{v}：文字も位置も正解"
 },
 "exIn": {
  "fr": "{v} : dans le mot, mais ailleurs",
  "en": "{v}: in the word, wrong spot",
  "es": "{v}: está en la palabra, pero en otro sitio",
  "it": "{v}: c’è nella parola, ma altrove",
  "de": "{v}: im Wort, aber an anderer Stelle",
  "nl": "{v}: zit in het woord, op een andere plek",
  "pt": "{v}: está na palavra, mas noutro sítio",
  "pt-br": "{v}: está na palavra, mas em outro lugar",
  "ru": "{v}: есть в слове, но в другом месте",
  "pl": "{v}: jest w słowie, ale gdzie indziej",
  "ro": "{v}: e în cuvânt, dar în altă parte",
  "cs": "{v}: je ve slově, ale jinde",
  "sk": "{v}: je v slove, ale inde",
  "hu": "{v}: benne van, de máshol",
  "tr": "{v}: kelimede var, başka yerde",
  "th": "{v}: มีในคำแต่ผิดตำแหน่ง",
  "zh-hans": "{v}：单词里有，但位置不对",
  "zh-hant": "{v}：單詞裡有，但位置不對",
  "ms": "{v}: ada dalam perkataan, di tempat lain",
  "ar": "{v}: موجود في الكلمة في مكان آخر",
  "ko": "{v}: 단어에 있지만 다른 자리",
  "vi": "{v}: có trong từ, sai chỗ",
  "ja": "{v}：単語にあるが位置が違う"
 },
 "exAb": {
  "fr": "{v} : pas dans le mot",
  "en": "{v}: not in the word",
  "es": "{v}: no están en la palabra",
  "it": "{v}: non ci sono",
  "de": "{v}: nicht im Wort",
  "nl": "{v}: zitten niet in het woord",
  "pt": "{v}: não estão na palavra",
  "pt-br": "{v}: não estão na palavra",
  "ru": "{v}: нет в слове",
  "pl": "{v}: nie ma ich w słowie",
  "ro": "{v}: nu sunt în cuvânt",
  "cs": "{v}: ve slově nejsou",
  "sk": "{v}: v slove nie sú",
  "hu": "{v}: nincsenek benne",
  "tr": "{v}: kelimede yok",
  "th": "{v}: ไม่มีในคำ",
  "zh-hans": "{v}：单词里没有",
  "zh-hant": "{v}：單詞裡沒有",
  "ms": "{v}: tiada dalam perkataan",
  "ar": "{v}: غير موجودة في الكلمة",
  "ko": "{v}: 단어에 없음",
  "vi": "{v}: không có trong từ",
  "ja": "{v}：単語に含まれない"
 }
}

def build():
    vof = load(os.path.join(ICI, 'i18n_vof.py'), 'i18n_vof').T
    pm = load(os.path.join(ICI, 'i18n_pm.py'), 'i18n_pm').build()
    T = {}
    for lg, vals in S.items():
        assert len(vals) == len(NEW), (lg, len(vals))
        d = dict(zip(NEW, vals))
        d.update({k: vof[lg][k] for k in FROM_VOF})
        d.update({k: pm[lg][k] for k in FROM_PM})
        for k, vals in EXTRA.items(): d[k] = vals[lg]
        T[lg] = d
    assert set(T) == set(vof), set(vof) ^ set(T)
    for lg, d in T.items():
        assert '<span>' in d['title'], lg
        for k in ('word', 'tries'): assert '{v}' in d[k], (lg, k)
        for k, v in d.items():
            if '—' in v or '–' in v: sys.exit(f'tiret long : {lg} {k}')
    return T

if __name__ == '__main__':
    T = build()
    js = json.dumps(T, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/')
    if len(sys.argv) < 2:
        print(js); sys.exit(0)
    page = sys.argv[1]
    h = open(page, encoding='utf-8').read()
    motif = re.compile(r'(<script type="application/json" id="i18n">)(.*?)(</script>)', re.S)
    if len(motif.findall(h)) != 1:
        sys.exit('Bloc i18n introuvable (ou en double) dans ' + page)
    h = motif.sub(lambda m: m.group(1) + js + m.group(3), h)
    open(page, 'w', encoding='utf-8').write(h)
    print(page, ':', len(T), 'langues injectées')
