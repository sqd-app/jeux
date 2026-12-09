"""Textes propres à Match Up, 23 langues. Les textes communs sont dans assets/sqd-i18n.js.

r3, m2 et m3 reprennent les textes de Vrai ou Fake ; miss et hit ceux de Plus ou Moins.
Pour modifier un texte : le changer ici, puis réinjecter dans la démo :
    python3 tools/i18n_mu.py catalogue/match-up/index.html
"""
import json, os, re, sys

ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ICI)
from i18n_core import load

NEW = ['game', 'title', 'intro', 'r1', 'r2m', 'allSeen', 'm1', 'hint']
FROM_VOF = ['r3', 'm2', 'm3']
FROM_PM = ['miss', 'hit']
N = ' '
G = 'Match Up'
T = 'Match <span>Up</span>'

S = {
 'fr': [G, T, 'Des cartes retournées, des paires cachées. Retrouve-les, vite.', 'pour retrouver un max de paires.', 'par paire trouvée. Pas de malus si tu te trompes.', 'Toutes les paires sont trouvées' + N + '!', 'Pas simple de tout retenir' + N + '! Regarde le récap.', 'Retourne deux cartes. Si elles vont ensemble, elles restent.'],
 'en': [G, T, 'Face-down cards, hidden pairs. Find them, fast.', 'to find as many pairs as you can.', 'per pair found. No penalty for mistakes.', 'Every pair found!', 'Hard to remember it all! Check the recap.', 'Flip two cards. If they go together, they stay.'],
 'es': [G, T, 'Cartas boca abajo, parejas escondidas. Encuéntralas, rápido.', 'para encontrar el máximo de parejas.', 'por pareja encontrada. Sin penalización si fallas.', '¡Todas las parejas encontradas!', '¡No es fácil acordarse de todo! Mira el resumen.', 'Da la vuelta a dos cartas. Si van juntas, se quedan.'],
 'it': [G, T, 'Carte coperte, coppie nascoste. Trovale, veloce.', 'per trovare più coppie possibile.', 'per coppia trovata. Nessuna penalità se sbagli.', 'Tutte le coppie trovate!', 'Difficile ricordare tutto! Guarda il riepilogo.', 'Gira due carte. Se vanno insieme, restano scoperte.'],
 'de': [G, T, 'Verdeckte Karten, versteckte Paare. Finde sie, schnell.', 'um so viele Paare wie möglich zu finden.', 'pro gefundenem Paar. Kein Abzug bei Fehlern.', 'Alle Paare gefunden!', 'Gar nicht leicht, sich alles zu merken! Schau dir die Auswertung an.', 'Dreh zwei Karten um. Passen sie zusammen, bleiben sie offen.'],
 'nl': [G, T, 'Omgedraaide kaarten, verborgen paren. Vind ze, snel.', 'om zoveel mogelijk paren te vinden.', 'per gevonden paar. Geen strafpunten bij fouten.', 'Alle paren gevonden!', 'Lastig om alles te onthouden! Bekijk het overzicht.', 'Draai twee kaarten om. Horen ze bij elkaar, dan blijven ze liggen.'],
 'pt': [G, T, 'Cartas viradas, pares escondidos. Encontra-os, depressa.', 'para encontrar o máximo de pares.', 'por par encontrado. Sem penalização se errares.', 'Todos os pares encontrados!', 'Não é fácil decorar tudo! Vê o resumo.', 'Vira duas cartas. Se formarem par, ficam viradas.'],
 'pt-br': [G, T, 'Cartas viradas, pares escondidos. Encontre todos, rápido.', 'para encontrar o máximo de pares.', 'por par encontrado. Sem penalidade se errar.', 'Todos os pares encontrados!', 'Não é fácil lembrar de tudo! Veja o resumo.', 'Vire duas cartas. Se formarem par, ficam abertas.'],
 'ru': [G, T, 'Карты рубашкой вверх, спрятанные пары. Найди их, быстро.', 'чтобы найти как можно больше пар.', 'за каждую найденную пару. Без штрафов за ошибки.', 'Все пары найдены!', 'Всё запомнить непросто! Посмотри итоги.', 'Переверни две карты. Если они пара, они остаются открытыми.'],
 'pl': [G, T, 'Odwrócone karty, ukryte pary. Znajdź je, szybko.', 'żeby znaleźć jak najwięcej par.', 'za każdą znalezioną parę. Bez kar za pomyłki.', 'Wszystkie pary znalezione!', 'Trudno wszystko zapamiętać! Zobacz podsumowanie.', 'Odwróć dwie karty. Jeśli pasują, zostają odkryte.'],
 'ro': [G, T, 'Cărți întoarse, perechi ascunse. Găsește-le, repede.', 'ca să găsești cât mai multe perechi.', 'pentru fiecare pereche găsită. Fără penalizare dacă greșești.', 'Toate perechile găsite!', 'Nu e ușor să ții minte tot! Vezi rezumatul.', 'Întoarce două cărți. Dacă se potrivesc, rămân la vedere.'],
 'cs': [G, T, 'Otočené karty, skryté páry. Najdi je, rychle.', 'na nalezení co nejvíce párů.', 'za každý nalezený pár. Bez trestů za chyby.', 'Všechny páry nalezeny!', 'Zapamatovat si všechno není snadné! Podívej se na přehled.', 'Otoč dvě karty. Když k sobě patří, zůstanou otočené.'],
 'sk': [G, T, 'Otočené karty, skryté páry. Nájdi ich, rýchlo.', 'na nájdenie čo najviac párov.', 'za každý nájdený pár. Bez trestov za chyby.', 'Všetky páry nájdené!', 'Zapamätať si všetko nie je ľahké! Pozri sa na prehľad.', 'Otoč dve karty. Keď k sebe patria, zostanú otočené.'],
 'hu': [G, T, 'Lefordított kártyák, rejtett párok. Találd meg őket, gyorsan.', 'hogy minél több párt megtalálj.', 'minden megtalált párért. Nincs levonás, ha tévedsz.', 'Minden pár megvan!', 'Nem könnyű mindent megjegyezni! Nézd meg az összesítőt.', 'Fordíts fel két kártyát. Ha összetartoznak, felfordítva maradnak.'],
 'tr': [G, T, 'Ters kartlar, gizli eşler. Hepsini bul, hızlı.', 'olabildiğince çok eş bulmak için.', 'bulunan her eş için. Yanılırsan ceza yok.', 'Tüm eşler bulundu!', 'Hepsini aklında tutmak kolay değil! Özete bak.', 'İki kart çevir. Eşleşirlerse açık kalırlar.'],
 'th': [G, T, 'ไพ่คว่ำ คู่ที่ซ่อนอยู่ หาให้เจอ เร็วเข้า', 'เพื่อหาคู่ให้ได้มากที่สุด', 'ต่อคู่ที่หาเจอ ผิดก็ไม่หักคะแนน', 'เจอครบทุกคู่แล้ว!', 'จำให้หมดไม่ง่ายเลย ดูสรุปกัน', 'เปิดไพ่สองใบ ถ้าเป็นคู่กัน ไพ่จะเปิดค้างไว้'],
 'zh-hans': [G, T, '卡片背面朝上，里面藏着成对的卡。快把它们找出来。', '尽可能多地找出配对。', '每找到一对。翻错不扣分。', '所有配对都找到了！', '全部记住可不容易！看看总结。', '翻开两张卡。如果是一对，它们会保持翻开。'],
 'zh-hant': [G, T, '卡片背面朝上，裡面藏著成對的卡。快把它們找出來。', '盡可能多地找出配對。', '每找到一對。翻錯不扣分。', '所有配對都找到了！', '全部記住可不容易！看看總結。', '翻開兩張卡。如果是一對，它們會保持翻開。'],
 'ms': [G, T, 'Kad tertutup, pasangan tersembunyi. Cari semuanya, cepat.', 'untuk mencari seberapa banyak pasangan.', 'bagi setiap pasangan ditemui. Salah tidak dipotong markah.', 'Semua pasangan ditemui!', 'Susah nak ingat semua! Lihat ringkasan.', 'Buka dua kad. Jika berpasangan, kad kekal terbuka.'],
 'ar': [G, T, 'بطاقات مقلوبة وأزواج مخفية. اعثر عليها بسرعة.', 'للعثور على أكبر عدد من الأزواج.', 'لكل زوج تعثر عليه. بلا خصم إذا أخطأت.', 'عثرت على كل الأزواج!', 'ليس سهلًا تذكّر كل شيء! انظر إلى الملخص.', 'اقلب بطاقتين. إذا كانتا زوجًا، تبقيان مكشوفتين.'],
 'ko': [G, T, '뒤집힌 카드 속에 짝이 숨어 있어요. 빨리 찾아보세요.', '최대한 많은 짝을 찾아보세요.', '짝을 찾을 때마다. 틀려도 감점은 없어요.', '모든 짝을 찾았어요!', '전부 기억하기 쉽지 않죠? 요약을 확인해 보세요.', '카드 두 장을 뒤집으세요. 짝이 맞으면 그대로 남아요.'],
 'vi': [G, T, 'Những lá bài úp, những cặp bị giấu. Tìm ra chúng, nhanh lên.', 'để tìm được càng nhiều cặp càng tốt.', 'cho mỗi cặp tìm được. Sai không bị trừ điểm.', 'Đã tìm ra hết các cặp!', 'Nhớ hết đâu có dễ! Xem phần tổng kết.', 'Lật hai lá bài. Nếu là một cặp, chúng sẽ được giữ mở.'],
 'ja': [G, T, '裏返しのカードに隠れたペア。素早く見つけよう。', 'できるだけ多くのペアを見つけよう。', 'ペア1組ごとに。間違えても減点なし。', 'ペアを全部見つけた！', '全部覚えるのは大変！まとめを確認しよう。', 'カードを2枚めくろう。ペアならそのまま残るよ。'],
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
        T[lg] = d
    assert set(T) == set(vof), set(vof) ^ set(T)
    for lg, d in T.items():
        assert '<span>' in d['title'], lg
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
