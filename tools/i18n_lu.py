"""Textes propres à Line Up, 23 langues. Les textes communs sont dans assets/sqd-i18n.js.

r3, m2 et m3 reprennent les textes de Vrai ou Fake ; miss et hit ceux de Plus ou Moins.
Pour modifier un texte : le changer ici, puis réinjecter dans la démo :
    python3 tools/i18n_lu.py catalogue/line-up/index.html
"""
import json, os, re, sys

ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ICI)
from i18n_core import load

NEW = ['intro', 'r1', 'r2l', 'allSeen', 'm1', 'hint', 'yours', 'right', 'near']
FROM_VOF = ['r3', 'm2', 'm3']
FROM_PM = ['miss', 'hit']
N = ' '

S = {
 'fr': ['Quatre éléments, un seul bon ordre. Touche-les dans l’ordre, vite.', 'pour remettre un max de séries dans l’ordre.',
        'si tout est dans l’ordre, +5 si seuls deux éléments sont inversés. Pas de malus.', 'Toutes les séries sont rangées' + N + '!',
        'Pas évident de tout remettre dans l’ordre' + N + '! Regarde le récap.',
        'Touche les éléments dans l’ordre. Touche un numéro pour revenir en arrière.', 'Ton ordre' + N + ': {v}', 'Bon ordre' + N + ': {v}', 'Presque'],
 'en': ['Four items, one right order. Tap them in order, fast.', 'to put as many series in order as you can.',
        'if everything’s in order, +5 if just two are swapped. No penalty.', 'Every series sorted!',
        'Getting everything in order isn’t easy! Check the recap.', 'Tap the items in order. Tap a number to go back.',
        'Your order: {v}', 'Right order: {v}', 'Almost'],
 'es': ['Cuatro elementos, un solo orden correcto. Tócalos en orden, rápido.', 'para ordenar el máximo de series.',
        'si todo está en orden, +5 si solo hay dos invertidos. Sin penalización.', '¡Todas las series ordenadas!',
        '¡No es fácil ordenarlo todo! Mira el resumen.', 'Toca los elementos en orden. Toca un número para volver atrás.',
        'Tu orden: {v}', 'Orden correcto: {v}', 'Casi'],
 'it': ['Quattro elementi, un solo ordine giusto. Toccali in ordine, veloce.', 'per mettere in ordine più serie possibile.',
        'se è tutto in ordine, +5 se solo due sono invertiti. Nessuna penalità.', 'Tutte le serie in ordine!',
        'Non è facile mettere tutto in ordine! Guarda il riepilogo.', 'Tocca gli elementi in ordine. Tocca un numero per tornare indietro.',
        'Il tuo ordine: {v}', 'Ordine giusto: {v}', 'Quasi'],
 'de': ['Vier Elemente, nur eine richtige Reihenfolge. Tipp sie der Reihe nach an, schnell.', 'um so viele Reihen wie möglich zu ordnen.',
        'wenn alles stimmt, +5 wenn nur zwei vertauscht sind. Kein Abzug.', 'Alle Reihen sortiert!',
        'Alles richtig zu ordnen ist gar nicht leicht! Schau dir die Auswertung an.',
        'Tipp die Elemente der Reihe nach an. Tipp auf eine Zahl, um zurückzugehen.',
        'Deine Reihenfolge: {v}', 'Richtige Reihenfolge: {v}', 'Fast'],
 'nl': ['Vier elementen, één juiste volgorde. Tik ze op volgorde aan, snel.', 'om zoveel mogelijk reeksen op volgorde te zetten.',
        'als alles klopt, +5 als er maar twee omgewisseld zijn. Geen strafpunten.', 'Alle reeksen op volgorde!',
        'Alles op volgorde zetten is niet makkelijk! Bekijk het overzicht.', 'Tik de elementen op volgorde aan. Tik op een cijfer om terug te gaan.',
        'Jouw volgorde: {v}', 'Juiste volgorde: {v}', 'Bijna'],
 'pt': ['Quatro elementos, uma só ordem certa. Toca neles por ordem, depressa.', 'para ordenar o máximo de séries.',
        'se estiver tudo por ordem, +5 se só dois estiverem trocados. Sem penalização.', 'Todas as séries ordenadas!',
        'Não é fácil pôr tudo por ordem! Vê o resumo.', 'Toca nos elementos por ordem. Toca num número para voltar atrás.',
        'A tua ordem: {v}', 'Ordem certa: {v}', 'Quase'],
 'pt-br': ['Quatro elementos, uma só ordem certa. Toque neles em ordem, rápido.', 'para ordenar o máximo de séries.',
        'se estiver tudo em ordem, +5 se só dois estiverem trocados. Sem penalidade.', 'Todas as séries ordenadas!',
        'Não é fácil colocar tudo em ordem! Veja o resumo.', 'Toque nos elementos em ordem. Toque em um número para voltar.',
        'Sua ordem: {v}', 'Ordem certa: {v}', 'Quase'],
 'ru': ['Четыре элемента, один правильный порядок. Нажимай по порядку, быстро.', 'чтобы упорядочить как можно больше серий.',
        'если всё по порядку, +5 если перепутаны только два. Без штрафов.', 'Все серии упорядочены!',
        'Расставить всё по порядку непросто! Посмотри итоги.', 'Нажимай на элементы по порядку. Нажми на номер, чтобы вернуться.',
        'Твой порядок: {v}', 'Правильный порядок: {v}', 'Почти'],
 'pl': ['Cztery elementy, jedna dobra kolejność. Dotykaj ich po kolei, szybko.', 'żeby ułożyć jak najwięcej serii.',
        'jeśli wszystko jest w kolejności, +5 jeśli zamienione są tylko dwa. Bez kar.', 'Wszystkie serie ułożone!',
        'Ułożenie wszystkiego nie jest łatwe! Zobacz podsumowanie.', 'Dotykaj elementów po kolei. Dotknij numeru, aby cofnąć.',
        'Twoja kolejność: {v}', 'Dobra kolejność: {v}', 'Prawie'],
 'ro': ['Patru elemente, o singură ordine corectă. Atinge-le în ordine, repede.', 'ca să ordonezi cât mai multe serii.',
        'dacă totul e în ordine, +5 dacă doar două sunt inversate. Fără penalizare.', 'Toate seriile sunt ordonate!',
        'Nu e ușor să pui totul în ordine! Vezi rezumatul.', 'Atinge elementele în ordine. Atinge un număr ca să revii.',
        'Ordinea ta: {v}', 'Ordinea corectă: {v}', 'Aproape'],
 'cs': ['Čtyři prvky, jediné správné pořadí. Klepej na ně popořadě, rychle.', 'na seřazení co nejvíce sérií.',
        'když je vše v pořadí, +5 když jsou prohozené jen dva. Bez trestů.', 'Všechny série seřazené!',
        'Seřadit všechno není snadné! Podívej se na přehled.', 'Klepej na prvky popořadě. Klepnutím na číslo se vrátíš.',
        'Tvoje pořadí: {v}', 'Správné pořadí: {v}', 'Skoro'],
 'sk': ['Štyri prvky, jediné správne poradie. Ťukaj na ne po poradí, rýchlo.', 'na zoradenie čo najviac sérií.',
        'keď je všetko v poradí, +5 keď sú vymenené len dva. Bez trestov.', 'Všetky série zoradené!',
        'Zoradiť všetko nie je ľahké! Pozri sa na prehľad.', 'Ťukaj na prvky po poradí. Ťuknutím na číslo sa vrátiš.',
        'Tvoje poradie: {v}', 'Správne poradie: {v}', 'Skoro'],
 'hu': ['Négy elem, egyetlen jó sorrend. Koppints rájuk sorban, gyorsan.', 'hogy minél több sort rendbe tegyél.',
        'ha minden a helyén van, +5 ha csak kettő van felcserélve. Nincs levonás.', 'Minden sor a helyén!',
        'Nem könnyű mindent sorba rakni! Nézd meg az összesítőt.', 'Koppints az elemekre sorban. Egy számra koppintva visszaléphetsz.',
        'A sorrended: {v}', 'Helyes sorrend: {v}', 'Majdnem'],
 'tr': ['Dört öğe, tek doğru sıra. Sırayla dokun, hızlı.', 'olabildiğince çok seriyi sıraya koymak için.',
        'her şey doğru sıradaysa, +5 sadece ikisi yer değiştirmişse. Ceza yok.', 'Tüm seriler sıralandı!',
        'Her şeyi sıraya koymak kolay değil! Özete bak.', 'Öğelere sırayla dokun. Geri almak için bir numaraya dokun.',
        'Senin sıran: {v}', 'Doğru sıra: {v}', 'Neredeyse'],
 'th': ['สี่อย่าง ลำดับที่ถูกมีแบบเดียว แตะตามลำดับ เร็วเข้า', 'เพื่อเรียงลำดับให้ได้มากชุดที่สุด',
        'ถ้าเรียงถูกหมด +5 ถ้าสลับกันแค่สองอัน ไม่มีหักคะแนน', 'เรียงครบทุกชุดแล้ว!', 'เรียงให้ถูกหมดไม่ง่ายเลย ดูสรุปกัน',
        'แตะตามลำดับ แตะที่ตัวเลขเพื่อย้อนกลับ', 'ลำดับของคุณ: {v}', 'ลำดับที่ถูก: {v}', 'เกือบแล้ว'],
 'zh-hans': ['四个选项，只有一种正确顺序。按顺序点，要快。', '尽可能多地排好顺序。', '全部正确时，只有两个调换时 +5。不扣分。',
        '所有系列都排好了！', '全部排对可不容易！看看总结。', '按顺序点击各项。点数字可撤回。', '你的顺序：{v}', '正确顺序：{v}', '差一点'],
 'zh-hant': ['四個選項，只有一種正確順序。按順序點，要快。', '盡可能多地排好順序。', '全部正確時，只有兩個調換時 +5。不扣分。',
        '所有系列都排好了！', '全部排對可不容易！看看總結。', '按順序點擊各項。點數字可撤回。', '你的順序：{v}', '正確順序：{v}', '差一點'],
 'ms': ['Empat item, satu susunan betul. Ketik ikut urutan, cepat.', 'untuk menyusun seberapa banyak siri.',
        'jika semuanya betul, +5 jika hanya dua tertukar. Tiada penalti.', 'Semua siri sudah disusun!',
        'Bukan mudah menyusun semuanya! Lihat ringkasan.', 'Ketik item ikut urutan. Ketik nombor untuk berundur.',
        'Susunan kamu: {v}', 'Susunan betul: {v}', 'Hampir'],
 'ar': ['أربعة عناصر وترتيب صحيح واحد. اضغط عليها بالترتيب، بسرعة.', 'لترتيب أكبر عدد من السلاسل.',
        'إذا كان كل شيء مرتبًا، و+5 إذا تبادل عنصران فقط. بلا خصم.', 'رتّبت كل السلاسل!',
        'ليس سهلًا ترتيب كل شيء! انظر إلى الملخص.', 'اضغط على العناصر بالترتيب. اضغط على رقم للتراجع.',
        'ترتيبك: {v}', 'الترتيب الصحيح: {v}', 'تقريبًا'],
 'ko': ['네 가지 항목, 정답 순서는 하나. 순서대로 빠르게 누르세요.', '최대한 많은 세트를 순서대로 맞추세요.',
        '모두 맞으면, 두 개만 바뀌었으면 +5. 감점은 없어요.', '모든 세트 정렬 완료!',
        '전부 순서대로 맞추기 쉽지 않죠? 요약을 확인해 보세요.', '항목을 순서대로 누르세요. 숫자를 누르면 되돌릴 수 있어요.',
        '내 순서: {v}', '정답 순서: {v}', '아깝다'],
 'vi': ['Bốn mục, một thứ tự đúng. Chạm theo thứ tự, nhanh lên.', 'để sắp xếp càng nhiều bộ càng tốt.',
        'nếu đúng hết, +5 nếu chỉ hai mục bị đảo. Không bị trừ điểm.', 'Đã sắp xếp hết các bộ!',
        'Sắp xếp đúng hết không dễ đâu! Xem phần tổng kết.', 'Chạm vào các mục theo thứ tự. Chạm vào số để quay lại.',
        'Thứ tự của bạn: {v}', 'Thứ tự đúng: {v}', 'Suýt đúng'],
 'ja': ['4つの項目、正しい順番はひとつ。順番にタップ、素早く。', 'できるだけ多くのセットを並べよう。',
        '全部正しければ、2つだけ入れ替わっていたら+5。減点なし。', '全セット並べ終えた！',
        '全部正しく並べるのは意外と難しい！まとめを確認しよう。', '順番にタップ。番号をタップすると戻せるよ。',
        'あなたの順番：{v}', '正しい順番：{v}', 'おしい'],
}

# Accueil et règle du chrono (partie en 8 séries, chrono de 3 min en filet de sécurité)
INTRO = {
 "fr": "Quatre éléments, un seul bon ordre. Prends le temps de bien les ranger.",
 "en": "Four items, one right order. Take your time to get it right.",
 "es": "Cuatro elementos, un solo orden correcto. Tómate tu tiempo para ordenarlos bien.",
 "it": "Quattro elementi, un solo ordine giusto. Prenditi il tempo di metterli in ordine.",
 "de": "Vier Elemente, nur eine richtige Reihenfolge. Nimm dir Zeit, sie richtig zu ordnen.",
 "nl": "Vier elementen, één juiste volgorde. Neem de tijd om ze goed te zetten.",
 "pt": "Quatro elementos, uma só ordem certa. Tira o tempo que precisares para os ordenar.",
 "pt-br": "Quatro elementos, uma só ordem certa. Não tenha pressa para colocar tudo em ordem.",
 "ru": "Четыре элемента, один правильный порядок. Не торопись, расставь их как надо.",
 "pl": "Cztery elementy, jedna dobra kolejność. Nie spiesz się, ułóż je dobrze.",
 "ro": "Patru elemente, o singură ordine corectă. Ia-ți timp să le ordonezi bine.",
 "cs": "Čtyři prvky, jediné správné pořadí. Nespěchej a seřaď je pořádně.",
 "sk": "Štyri prvky, jediné správne poradie. Neponáhľaj sa a zoraď ich poriadne.",
 "hu": "Négy elem, egyetlen jó sorrend. Szánj rá időt, hogy jól rakd sorba.",
 "tr": "Dört öğe, tek doğru sıra. Acele etme, doğru sırala.",
 "th": "สี่อย่าง ลำดับที่ถูกมีแบบเดียว ค่อย ๆ คิดแล้วเรียงให้ถูก",
 "zh-hans": "四个选项，只有一种正确顺序。慢慢来，排对就好。",
 "zh-hant": "四個選項，只有一種正確順序。慢慢來，排對就好。",
 "ms": "Empat item, satu susunan betul. Ambil masa untuk menyusunnya dengan betul.",
 "ar": "أربعة عناصر وترتيب صحيح واحد. خذ وقتك لترتيبها جيدًا.",
 "ko": "네 가지 항목, 정답 순서는 하나. 천천히 생각해서 맞춰 보세요.",
 "vi": "Bốn mục, một thứ tự đúng. Cứ từ từ mà sắp xếp cho đúng.",
 "ja": "4つの項目、正しい順番はひとつ。じっくり考えて並べよう。"
}
R1 = {
 "fr": "pour ranger toutes les séries. Pas de course : réfléchis.",
 "en": "to sort every series. No rush: think it through.",
 "es": "para ordenar todas las series. Sin prisas: piénsalo bien.",
 "it": "per ordinare tutte le serie. Nessuna fretta: pensaci bene.",
 "de": "für alle Reihen. Keine Eile: denk in Ruhe nach.",
 "nl": "om alle reeksen te ordenen. Geen haast: denk goed na.",
 "pt": "para ordenar todas as séries. Sem pressa: pensa bem.",
 "pt-br": "para ordenar todas as séries. Sem pressa: pense bem.",
 "ru": "на все серии. Не спеши: подумай.",
 "pl": "na ułożenie wszystkich serii. Bez pośpiechu: pomyśl.",
 "ro": "ca să ordonezi toate seriile. Fără grabă: gândește-te bine.",
 "cs": "na seřazení všech sérií. Žádný spěch: promysli to.",
 "sk": "na zoradenie všetkých sérií. Žiadny zhon: premysli si to.",
 "hu": "az összes sorra. Nem kell kapkodni: gondold végig.",
 "tr": "tüm serileri sıralamak için. Acele yok: iyice düşün.",
 "th": "สำหรับเรียงทุกชุด ไม่ต้องรีบ คิดให้ดี",
 "zh-hans": "排好所有系列。不用急，想清楚。",
 "zh-hant": "排好所有系列。不用急，想清楚。",
 "ms": "untuk menyusun semua siri. Tak perlu tergesa-gesa: fikir betul-betul.",
 "ar": "لترتيب كل السلاسل. لا داعي للعجلة: فكّر جيدًا.",
 "ko": "동안 모든 세트를 맞추세요. 서두르지 말고 생각해 보세요.",
 "vi": "để sắp xếp tất cả các bộ. Không cần vội: nghĩ kỹ nhé.",
 "ja": "で全セットを並べよう。急がずじっくり考えて。"
}
for _lg in S:
    S[_lg][0] = INTRO[_lg]; S[_lg][1] = R1[_lg]

def build():
    vof = load(os.path.join(ICI, 'i18n_vof.py'), 'i18n_vof').T
    pm = load(os.path.join(ICI, 'i18n_pm.py'), 'i18n_pm').build()
    T = {}
    for lg, vals in S.items():
        assert len(vals) == len(NEW), (lg, len(vals))
        d = {'game': 'Line Up', 'title': 'Line <span>Up</span>'}
        d.update(dict(zip(NEW, vals)))
        d.update({k: vof[lg][k] for k in FROM_VOF})
        d.update({k: pm[lg][k] for k in FROM_PM})
        T[lg] = d
    assert set(T) == set(vof), set(vof) ^ set(T)
    for lg, d in T.items():
        assert '{v}' in d['yours'] and '{v}' in d['right'], lg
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
