"""Textes propres à Code secret, 23 langues. Les textes communs sont dans assets/sqd-i18n.js.

r3, m2 et m3 reprennent les textes de Vrai ou Fake ; miss et hit ceux de Plus ou Moins.
{v} = valeur.
Pour modifier un texte : le changer ici, puis réinjecter dans la démo :
    python3 tools/i18n_cs.py catalogue/code-secret/index.html
"""
import json, os, re, sys

ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ICI)
from i18n_core import load

NEW = ['game', 'title', 'intro', 'r1', 'r2c', 'allSeen', 'm1', 'hint', 'ask', 'check', 'skip', 'codeN', 'tries', 'tries1', 'secret', 'short']
FROM_VOF = ['r3', 'm2', 'm3']
FROM_PM = ['miss', 'hit']
N = ' '

S = {
 'fr': ['Code secret', 'Code <span>secret</span>', '4 couleurs cachées, 8 essais. Craque un max de codes avant la fin du chrono.', 'pour craquer un max de codes.', 'par code craqué. Pas de malus.', 'Plus de codes en stock' + N + '!', 'Ces codes ne se laissent pas faire' + N + '! Regarde le récap.', '● Noir' + N + ': bonne couleur, bien placée. ○ Blanc' + N + ': bonne couleur, mal placée. Chaque couleur sert une fois au plus.', 'Trouve les 4 couleurs, dans le bon ordre.', 'Valider', 'Passer', 'Code {v}', 'Craqué en {v} essais', 'Craqué du premier coup' + N + '!', 'Le code' + N + ': {v}', 'Il manque des couleurs'],
 'en': ['Secret Code', 'Secret <span>Code</span>', '4 hidden colours, 8 tries. Crack as many codes as you can before time runs out.', 'to crack as many codes as you can.', 'per code cracked. No penalty.', 'No more codes!', 'These codes fought back! Check the recap.', '● Black: right colour, right spot. ○ White: right colour, wrong spot. Each colour is used once at most.', 'Find the 4 colours, in the right order.', 'Check', 'Skip', 'Code {v}', 'Cracked in {v} tries', 'Cracked first time!', 'The code: {v}', 'Some colours are missing'],
 'es': ['Código secreto', 'Código <span>secreto</span>', '4 colores ocultos, 8 intentos. Descifra el máximo de códigos antes de que acabe el tiempo.', 'para descifrar el máximo de códigos.', 'por código descifrado. Sin penalización.', '¡No quedan más códigos!', '¡Estos códigos se resistieron! Mira el resumen.', '● Negro: color correcto, bien colocado. ○ Blanco: color correcto, mal colocado. Cada color se usa una vez como máximo.', 'Encuentra los 4 colores, en el orden correcto.', 'Validar', 'Pasar', 'Código {v}', 'Descifrado en {v} intentos', '¡A la primera!', 'El código: {v}', 'Faltan colores'],
 'it': ['Codice segreto', 'Codice <span>segreto</span>', '4 colori nascosti, 8 tentativi. Decifra più codici possibile prima della fine.', 'per decifrare più codici possibile.', 'per codice decifrato. Nessuna penalità.', 'Codici finiti!', 'Codici tosti, eh? Guarda il riepilogo.', '● Nero: colore giusto, al posto giusto. ○ Bianco: colore giusto, posto sbagliato. Ogni colore si usa al massimo una volta.', 'Trova i 4 colori, nell’ordine giusto.', 'Conferma', 'Salta', 'Codice {v}', 'Decifrato in {v} tentativi', 'Al primo colpo!', 'Il codice: {v}', 'Mancano dei colori'],
 'de': ['Geheimcode', 'Geheim<span>code</span>', '4 versteckte Farben, 8 Versuche. Knack so viele Codes wie möglich, bevor die Zeit abläuft.', 'um so viele Codes wie möglich zu knacken.', 'pro geknacktem Code. Kein Abzug.', 'Keine Codes mehr!', 'Die Codes haben sich gewehrt! Schau dir die Auswertung an.', '● Schwarz: richtige Farbe, richtige Stelle. ○ Weiß: richtige Farbe, falsche Stelle. Jede Farbe höchstens einmal.', 'Finde die 4 Farben in der richtigen Reihenfolge.', 'Prüfen', 'Weiter', 'Code {v}', 'In {v} Versuchen geknackt', 'Beim ersten Versuch!', 'Der Code: {v}', 'Es fehlen Farben'],
 'nl': ['Geheime code', 'Geheime <span>code</span>', '4 verborgen kleuren, 8 pogingen. Kraak zoveel mogelijk codes voor de tijd op is.', 'om zoveel mogelijk codes te kraken.', 'per gekraakte code. Geen strafpunten.', 'Geen codes meer!', 'Taaie codes, hè? Bekijk het overzicht.', '● Zwart: juiste kleur, juiste plek. ○ Wit: juiste kleur, verkeerde plek. Elke kleur hooguit één keer.', 'Vind de 4 kleuren, in de juiste volgorde.', 'Controleer', 'Overslaan', 'Code {v}', 'Gekraakt in {v} pogingen', 'In één keer goed!', 'De code: {v}', 'Er ontbreken kleuren'],
 'pt': ['Código secreto', 'Código <span>secreto</span>', '4 cores escondidas, 8 tentativas. Decifra o máximo de códigos antes do fim do tempo.', 'para decifrar o máximo de códigos.', 'por código decifrado. Sem penalização.', 'Não há mais códigos!', 'Estes códigos resistiram! Vê o resumo.', '● Preto: cor certa, no sítio certo. ○ Branco: cor certa, sítio errado. Cada cor usa-se no máximo uma vez.', 'Encontra as 4 cores, pela ordem certa.', 'Validar', 'Passar', 'Código {v}', 'Decifrado em {v} tentativas', 'À primeira!', 'O código: {v}', 'Faltam cores'],
 'pt-br': ['Código secreto', 'Código <span>secreto</span>', '4 cores escondidas, 8 tentativas. Decifre o máximo de códigos antes do tempo acabar.', 'para decifrar o máximo de códigos.', 'por código decifrado. Sem penalidade.', 'Acabaram os códigos!', 'Esses códigos resistiram! Veja o resumo.', '● Preto: cor certa, no lugar certo. ○ Branco: cor certa, lugar errado. Cada cor é usada no máximo uma vez.', 'Encontre as 4 cores, na ordem certa.', 'Validar', 'Pular', 'Código {v}', 'Decifrado em {v} tentativas', 'De primeira!', 'O código: {v}', 'Faltam cores'],
 'ru': ['Секретный код', 'Секретный <span>код</span>', '4 скрытых цвета, 8 попыток. Взломай как можно больше кодов, пока идёт время.', 'чтобы взломать как можно больше кодов.', 'за каждый взломанный код. Без штрафов.', 'Коды закончились!', 'Коды оказались крепкими! Посмотри итоги.', '● Чёрный: цвет и место верны. ○ Белый: цвет верный, место нет. Каждый цвет не больше одного раза.', 'Найди 4 цвета в правильном порядке.', 'Проверить', 'Пропустить', 'Код {v}', 'Взломан с {v} попыток', 'С первой попытки!', 'Код: {v}', 'Не хватает цветов'],
 'pl': ['Tajny kod', 'Tajny <span>kod</span>', '4 ukryte kolory, 8 prób. Złam jak najwięcej kodów przed końcem czasu.', 'żeby złamać jak najwięcej kodów.', 'za każdy złamany kod. Bez kar.', 'Koniec kodów!', 'Te kody się nie dały! Zobacz podsumowanie.', '● Czarny: dobry kolor, dobre miejsce. ○ Biały: dobry kolor, złe miejsce. Każdy kolor najwyżej raz.', 'Znajdź 4 kolory w dobrej kolejności.', 'Sprawdź', 'Pomiń', 'Kod {v}', 'Złamany w {v} próbach', 'Za pierwszym razem!', 'Kod: {v}', 'Brakuje kolorów'],
 'ro': ['Codul secret', 'Codul <span>secret</span>', '4 culori ascunse, 8 încercări. Sparge cât mai multe coduri până se termină timpul.', 'ca să spargi cât mai multe coduri.', 'pentru fiecare cod spart. Fără penalizare.', 'Gata codurile!', 'Codurile astea au rezistat! Vezi rezumatul.', '● Negru: culoare bună, la locul ei. ○ Alb: culoare bună, loc greșit. Fiecare culoare cel mult o dată.', 'Găsește cele 4 culori, în ordinea corectă.', 'Verifică', 'Sari', 'Codul {v}', 'Spart din {v} încercări', 'Din prima!', 'Codul: {v}', 'Lipsesc culori'],
 'cs': ['Tajný kód', 'Tajný <span>kód</span>', '4 skryté barvy, 8 pokusů. Prolom co nejvíc kódů, než vyprší čas.', 'na prolomení co nejvíce kódů.', 'za každý prolomený kód. Bez trestů.', 'Kódy došly!', 'Ty kódy se nedaly! Podívej se na přehled.', '● Černá: správná barva i místo. ○ Bílá: správná barva, špatné místo. Každá barva nejvýš jednou.', 'Najdi 4 barvy ve správném pořadí.', 'Ověřit', 'Přeskočit', 'Kód {v}', 'Prolomeno na {v} pokusů', 'Hned napoprvé!', 'Kód: {v}', 'Chybí barvy'],
 'sk': ['Tajný kód', 'Tajný <span>kód</span>', '4 skryté farby, 8 pokusov. Prelom čo najviac kódov, kým vyprší čas.', 'na prelomenie čo najviac kódov.', 'za každý prelomený kód. Bez trestov.', 'Kódy sa minuli!', 'Tie kódy sa nedali! Pozri sa na prehľad.', '● Čierna: správna farba aj miesto. ○ Biela: správna farba, zlé miesto. Každá farba najviac raz.', 'Nájdi 4 farby v správnom poradí.', 'Overiť', 'Preskočiť', 'Kód {v}', 'Prelomené na {v} pokusov', 'Hneď na prvýkrát!', 'Kód: {v}', 'Chýbajú farby'],
 'hu': ['Titkos kód', 'Titkos <span>kód</span>', '4 rejtett szín, 8 próba. Törj fel minél több kódot, amíg tart az idő.', 'hogy minél több kódot feltörj.', 'minden feltört kódért. Nincs levonás.', 'Elfogytak a kódok!', 'Ezek a kódok nem adták magukat! Nézd meg az összesítőt.', '● Fekete: jó szín, jó helyen. ○ Fehér: jó szín, rossz helyen. Minden szín legfeljebb egyszer.', 'Találd meg a 4 színt, jó sorrendben.', 'Ellenőrzés', 'Kihagyom', '{v}. kód', '{v} próbából feltörve', 'Elsőre feltörve!', 'A kód: {v}', 'Hiányzó színek'],
 'tr': ['Gizli şifre', 'Gizli <span>şifre</span>', '4 gizli renk, 8 deneme. Süre bitmeden olabildiğince çok şifre kır.', 'olabildiğince çok şifre kırmak için.', 'her kırılan şifre için. Ceza yok.', 'Şifreler bitti!', 'Bu şifreler direndi! Özete bak.', '● Siyah: doğru renk, doğru yer. ○ Beyaz: doğru renk, yanlış yer. Her renk en fazla bir kez.', '4 rengi doğru sırayla bul.', 'Kontrol et', 'Geç', 'Şifre {v}', '{v} denemede kırıldı', 'İlk denemede!', 'Şifre: {v}', 'Renk eksik'],
 'th': ['รหัสลับ', 'รหัส<span>ลับ</span>', '4 สีที่ซ่อนอยู่ 8 ครั้ง ไขรหัสให้ได้มากที่สุดก่อนหมดเวลา', 'เพื่อไขรหัสให้ได้มากที่สุด', 'ต่อรหัสที่ไขได้ ไม่มีหักคะแนน', 'รหัสหมดแล้ว!', 'รหัสพวกนี้ไม่ง่ายเลย ดูสรุปกัน', '● ดำ: สีถูก ตำแหน่งถูก ○ ขาว: สีถูก ตำแหน่งผิด แต่ละสีใช้ได้ไม่เกินหนึ่งครั้ง', 'หา 4 สีให้ถูกลำดับ', 'ตรวจ', 'ข้าม', 'รหัส {v}', 'ไขได้ใน {v} ครั้ง', 'ไขได้ตั้งแต่ครั้งแรก!', 'รหัส: {v}', 'สียังไม่ครบ'],
 'zh-hans': ['秘密代码', '秘密<span>代码</span>', '4 种隐藏颜色，8 次机会。在时间结束前破解尽可能多的代码。', '尽可能多地破解代码。', '每破解一个代码。不扣分。', '没有更多代码了！', '这些代码真难破！看看总结。', '● 黑：颜色和位置都对。○ 白：颜色对，位置不对。每种颜色最多用一次。', '按正确顺序找出 4 种颜色。', '确认', '跳过', '代码 {v}', '{v} 次破解', '一次破解！', '代码：{v}', '颜色不够'],
 'zh-hant': ['秘密代碼', '秘密<span>代碼</span>', '4 種隱藏顏色，8 次機會。在時間結束前破解盡可能多的代碼。', '盡可能多地破解代碼。', '每破解一個代碼。不扣分。', '沒有更多代碼了！', '這些代碼真難破！看看總結。', '● 黑：顏色和位置都對。○ 白：顏色對，位置不對。每種顏色最多用一次。', '按正確順序找出 4 種顏色。', '確認', '跳過', '代碼 {v}', '{v} 次破解', '一次破解！', '代碼：{v}', '顏色不夠'],
 'ms': ['Kod Rahsia', 'Kod <span>Rahsia</span>', '4 warna tersembunyi, 8 cubaan. Pecahkan seberapa banyak kod sebelum masa tamat.', 'untuk memecahkan seberapa banyak kod.', 'bagi setiap kod dipecahkan. Tiada penalti.', 'Kod sudah habis!', 'Kod ini degil! Lihat ringkasan.', '● Hitam: warna betul, tempat betul. ○ Putih: warna betul, tempat salah. Setiap warna paling banyak sekali.', 'Cari 4 warna, ikut susunan yang betul.', 'Semak', 'Langkau', 'Kod {v}', 'Dipecahkan dalam {v} cubaan', 'Kali pertama terus!', 'Kod: {v}', 'Warna tidak cukup'],
 'ar': ['الرمز السري', 'الرمز <span>السري</span>', '4 ألوان مخفية و8 محاولات. اكسر أكبر عدد من الرموز قبل انتهاء الوقت.', 'لكسر أكبر عدد من الرموز.', 'لكل رمز تكسره. بلا خصم.', 'انتهت الرموز!', 'هذه الرموز قاومت! انظر إلى الملخص.', '● أسود: اللون والمكان صحيحان. ○ أبيض: اللون صحيح والمكان خطأ. كل لون مرة واحدة على الأكثر.', 'اعثر على الألوان الأربعة بالترتيب الصحيح.', 'تحقّق', 'تخطَّ', 'الرمز {v}', 'كُسر في {v} محاولات', 'من أول محاولة!', 'الرمز: {v}', 'الألوان غير كافية'],
 'ko': ['비밀 코드', '비밀 <span>코드</span>', '숨은 색 4개, 기회는 8번. 시간 안에 최대한 많은 코드를 풀어 보세요.', '최대한 많은 코드를 풀어 보세요.', '코드 하나 풀 때마다. 감점은 없어요.', '코드가 더 없어요!', '만만치 않은 코드였죠? 요약을 확인해 보세요.', '● 검정: 색과 자리 모두 맞음. ○ 흰색: 색은 맞지만 자리가 다름. 각 색은 한 번까지만.', '4가지 색을 올바른 순서로 찾으세요.', '확인', '건너뛰기', '코드 {v}', '{v}번 만에 풂', '한 번에 풀었어요!', '정답: {v}', '색이 부족해요'],
 'vi': ['Mã bí mật', 'Mã <span>bí mật</span>', '4 màu ẩn, 8 lượt. Phá càng nhiều mã càng tốt trước khi hết giờ.', 'để phá được càng nhiều mã càng tốt.', 'cho mỗi mã phá được. Không bị trừ điểm.', 'Hết mã rồi!', 'Mấy mã này lì thật! Xem phần tổng kết.', '● Đen: đúng màu, đúng chỗ. ○ Trắng: đúng màu, sai chỗ. Mỗi màu dùng tối đa một lần.', 'Tìm 4 màu theo đúng thứ tự.', 'Kiểm tra', 'Bỏ qua', 'Mã {v}', 'Phá sau {v} lượt', 'Phá ngay lần đầu!', 'Mã: {v}', 'Chưa đủ màu'],
 'ja': ['シークレットコード', 'シークレット<span>コード</span>', '隠れた4色、チャンスは8回。時間内にできるだけ多くのコードを解こう。', 'できるだけ多くのコードを解こう。', 'コードを1つ解くごとに。減点なし。', 'コードはもうない！', '手強いコードだったね！まとめを確認しよう。', '● 黒：色も位置も正解。○ 白：色は正解、位置が違う。各色は1回まで。', '4色を正しい順番で当てよう。', '判定', 'スキップ', 'コード {v}', '{v}回で解読', '一発で解読！', '正解：{v}', '色が足りない'],
}

# 6 essais par code, une pastille sous chaque couleur (vert / jaune / gris)
HINT = {
 "fr": "Vert : bien placée. Jaune : dans le code, mais ailleurs. Gris : absente. Chaque couleur sert une fois au plus.",
 "en": "Green: right spot. Yellow: in the code, wrong spot. Grey: not in it. Each colour is used once at most.",
 "es": "Verde: bien colocado. Amarillo: está, pero en otro sitio. Gris: no está. Cada color se usa una vez como máximo.",
 "it": "Verde: al posto giusto. Giallo: c’è, ma altrove. Grigio: non c’è. Ogni colore si usa al massimo una volta.",
 "de": "Grün: richtige Stelle. Gelb: im Code, falsche Stelle. Grau: nicht drin. Jede Farbe höchstens einmal.",
 "nl": "Groen: juiste plek. Geel: zit erin, andere plek. Grijs: zit er niet in. Elke kleur hooguit één keer.",
 "pt": "Verde: no sítio certo. Amarelo: está, mas noutro sítio. Cinzento: não está. Cada cor usa-se no máximo uma vez.",
 "pt-br": "Verde: no lugar certo. Amarelo: está, mas em outro lugar. Cinza: não está. Cada cor é usada no máximo uma vez.",
 "ru": "Зелёный: на своём месте. Жёлтый: есть, но в другом месте. Серый: нет в коде. Каждый цвет не больше одного раза.",
 "pl": "Zielony: dobre miejsce. Żółty: jest, ale gdzie indziej. Szary: brak. Każdy kolor najwyżej raz.",
 "ro": "Verde: la locul ei. Galben: e în cod, dar în altă parte. Gri: lipsește. Fiecare culoare cel mult o dată.",
 "cs": "Zelená: správné místo. Žlutá: v kódu, jinde. Šedá: chybí. Každá barva nejvýš jednou.",
 "sk": "Zelená: správne miesto. Žltá: v kóde, inde. Sivá: chýba. Každá farba najviac raz.",
 "hu": "Zöld: jó helyen. Sárga: benne van, de máshol. Szürke: nincs benne. Minden szín legfeljebb egyszer.",
 "tr": "Yeşil: doğru yerde. Sarı: şifrede var, başka yerde. Gri: yok. Her renk en fazla bir kez.",
 "th": "เขียว: ถูกตำแหน่ง เหลือง: มีในรหัสแต่ผิดตำแหน่ง เทา: ไม่มี แต่ละสีใช้ได้ไม่เกินหนึ่งครั้ง",
 "zh-hans": "绿色：位置正确。黄色：有这个颜色，但位置不对。灰色：没有。每种颜色最多用一次。",
 "zh-hant": "綠色：位置正確。黃色：有這個顏色，但位置不對。灰色：沒有。每種顏色最多用一次。",
 "ms": "Hijau: tempat betul. Kuning: ada, tapi di tempat lain. Kelabu: tiada. Setiap warna paling banyak sekali.",
 "ar": "أخضر: في مكانه. أصفر: موجود في مكان آخر. رمادي: غير موجود. كل لون مرة واحدة على الأكثر.",
 "ko": "초록: 제자리. 노랑: 코드에 있지만 다른 자리. 회색: 없음. 각 색은 한 번까지만.",
 "vi": "Xanh lá: đúng chỗ. Vàng: có trong mã, sai chỗ. Xám: không có. Mỗi màu dùng tối đa một lần.",
 "ja": "緑：位置も正解。黄：色はあるが位置が違う。灰：含まれない。各色は1回まで。"
}
for _lg in S:
    assert S[_lg][2].count('8') == 1, _lg
    S[_lg][2] = S[_lg][2].replace('8', '6'); S[_lg][7] = HINT[_lg]

def build():
    vof = load(os.path.join(ICI, 'i18n_vof.py'), 'i18n_vof').T
    pm = load(os.path.join(ICI, 'i18n_pm.py'), 'i18n_pm').build()
    T = {}
    for lg, vals in S.items():
        assert len(vals) == len(NEW), (lg, len(vals))
        d = dict(zip(NEW, vals))
        d.update({k: vof[lg][k] for k in FROM_VOF})
        d.update({k: pm[lg][k] for k in FROM_PM})
        T[lg] = d
    assert set(T) == set(vof), set(vof) ^ set(T)
    for lg, d in T.items():
        assert '<span>' in d['title'], lg
        for k in ('codeN', 'tries', 'secret'): assert '{v}' in d[k], (lg, k)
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
