"""Textes propres à L'Intrus, 23 langues. Les textes communs sont dans assets/sqd-i18n.js.

r2, r3, m2 et m3 reprennent les textes de Vrai ou Fake ; miss et hit ceux de Plus ou Moins.
Pour modifier un texte : le changer ici, puis réinjecter dans la démo :
    python3 tools/i18n_li.py catalogue/l-intrus/index.html
"""
import json, os, re, sys

ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ICI)
from i18n_core import load

NEW = ['game', 'title', 'intro', 'r1', 'allSeen', 'm1', 'hint', 'ask', 'chose', 'odd', 'others']
FROM_VOF = ['r2', 'r3', 'm2', 'm3']
FROM_PM = ['miss', 'hit']
N = ' '

S = {
 'fr': ['L’Intrus', '<span>L’Intrus</span>', 'Quatre éléments, un seul n’a rien à faire là. Démasque-le, vite.',
        'pour démasquer un max d’intrus.', 'Tous les intrus sont démasqués' + N + '!', 'Ils étaient bien cachés' + N + '! Regarde le récap.',
        'Touche celui qui n’a rien à faire là.', 'Qui est l’intrus' + N + '?', 'Tu as choisi' + N + ': {v}', 'L’intrus' + N + ': {v}', 'Les autres' + N + ': {v}'],
 'en': ['Odd One Out', 'Odd one <span>out</span>', 'Four items, one doesn’t belong. Spot it, fast.',
        'to spot as many odd ones out as you can.', 'Every odd one out spotted!', 'They were well hidden! Check the recap.',
        'Tap the one that doesn’t belong.', 'Which one doesn’t belong?', 'You picked: {v}', 'Odd one out: {v}', 'The others: {v}'],
 'es': ['El intruso', 'El <span>intruso</span>', 'Cuatro elementos, uno no encaja. Encuéntralo, rápido.',
        'para descubrir el máximo de intrusos.', '¡Todos los intrusos descubiertos!', '¡Estaban bien escondidos! Mira el resumen.',
        'Toca el que no encaja.', '¿Cuál es el intruso?', 'Elegiste: {v}', 'El intruso: {v}', 'Los demás: {v}'],
 'it': ['L’intruso', '<span>L’intruso</span>', 'Quattro elementi, uno non c’entra. Trovalo, veloce.',
        'per scovare più intrusi possibile.', 'Tutti gli intrusi scovati!', 'Erano ben nascosti! Guarda il riepilogo.',
        'Tocca quello che non c’entra.', 'Qual è l’intruso?', 'Hai scelto: {v}', 'L’intruso: {v}', 'Gli altri: {v}'],
 'de': ['Was passt nicht?', 'Was passt <span>nicht?</span>', 'Vier Elemente, eins passt nicht. Finde es, schnell.',
        'um so viele Ausreißer wie möglich zu finden.', 'Alle Ausreißer gefunden!', 'Die waren gut versteckt! Schau dir die Auswertung an.',
        'Tipp auf das, was nicht passt.', 'Was passt nicht dazu?', 'Deine Wahl: {v}', 'Passt nicht: {v}', 'Die anderen: {v}'],
 'nl': ['De vreemde eend', 'De vreemde <span>eend</span>', 'Vier elementen, eentje hoort er niet bij. Vind hem, snel.',
        'om zoveel mogelijk vreemde eenden te vinden.', 'Alle vreemde eenden gevonden!', 'Die zaten goed verstopt! Bekijk het overzicht.',
        'Tik op degene die er niet bij hoort.', 'Welke hoort er niet bij?', 'Jouw keuze: {v}', 'De vreemde eend: {v}', 'De andere: {v}'],
 'pt': ['O intruso', 'O <span>intruso</span>', 'Quatro elementos, um não pertence ao grupo. Descobre-o, depressa.',
        'para descobrir o máximo de intrusos.', 'Todos os intrusos descobertos!', 'Estavam bem escondidos! Vê o resumo.',
        'Toca no que não pertence ao grupo.', 'Qual é o intruso?', 'Escolheste: {v}', 'O intruso: {v}', 'Os outros: {v}'],
 'pt-br': ['O intruso', 'O <span>intruso</span>', 'Quatro elementos, um não pertence ao grupo. Descubra qual, rápido.',
        'para descobrir o máximo de intrusos.', 'Todos os intrusos descobertos!', 'Estavam bem escondidos! Veja o resumo.',
        'Toque no que não pertence ao grupo.', 'Qual é o intruso?', 'Você escolheu: {v}', 'O intruso: {v}', 'Os outros: {v}'],
 'ru': ['Найди лишнее', 'Найди <span>лишнее</span>', 'Четыре элемента, один лишний. Найди его, быстро.',
        'чтобы найти как можно больше лишнего.', 'Всё лишнее найдено!', 'Хорошо спрятались! Посмотри итоги.',
        'Нажми на лишнее.', 'Что здесь лишнее?', 'Твой выбор: {v}', 'Лишнее: {v}', 'Остальные: {v}'],
 'pl': ['Znajdź intruza', 'Znajdź <span>intruza</span>', 'Cztery elementy, jeden nie pasuje. Znajdź go, szybko.',
        'żeby znaleźć jak najwięcej intruzów.', 'Wszyscy intruzi znalezieni!', 'Dobrze się ukryli! Zobacz podsumowanie.',
        'Dotknij tego, który nie pasuje.', 'Który nie pasuje?', 'Twój wybór: {v}', 'Intruz: {v}', 'Pozostałe: {v}'],
 'ro': ['Găsește intrusul', 'Găsește <span>intrusul</span>', 'Patru elemente, unul nu se potrivește. Găsește-l, repede.',
        'ca să găsești cât mai mulți intruși.', 'Toți intrușii au fost găsiți!', 'Erau bine ascunși! Vezi rezumatul.',
        'Atinge-l pe cel care nu se potrivește.', 'Care e intrusul?', 'Ai ales: {v}', 'Intrusul: {v}', 'Celelalte: {v}'],
 'cs': ['Co sem nepatří?', 'Co sem <span>nepatří?</span>', 'Čtyři prvky, jeden sem nepatří. Najdi ho, rychle.',
        'na nalezení co nejvíce vetřelců.', 'Všichni vetřelci nalezeni!', 'Byli dobře schovaní! Podívej se na přehled.',
        'Klepni na ten, který sem nepatří.', 'Co sem nepatří?', 'Tvoje volba: {v}', 'Nepatří sem: {v}', 'Ostatní: {v}'],
 'sk': ['Čo sem nepatrí?', 'Čo sem <span>nepatrí?</span>', 'Štyri prvky, jeden sem nepatrí. Nájdi ho, rýchlo.',
        'na nájdenie čo najviac votrelcov.', 'Všetci votrelci nájdení!', 'Boli dobre schovaní! Pozri sa na prehľad.',
        'Ťukni na ten, ktorý sem nepatrí.', 'Čo sem nepatrí?', 'Tvoja voľba: {v}', 'Nepatrí sem: {v}', 'Ostatné: {v}'],
 'hu': ['Kakukktojás', '<span>Kakukktojás</span>', 'Négy elem, egy kilóg a sorból. Találd meg, gyorsan.',
        'hogy minél több kakukktojást megtalálj.', 'Minden kakukktojás megvan!', 'Jól elbújtak! Nézd meg az összesítőt.',
        'Koppints arra, amelyik kilóg a sorból.', 'Melyik a kakukktojás?', 'A választásod: {v}', 'A kakukktojás: {v}', 'A többiek: {v}'],
 'tr': ['Farklı olanı bul', 'Farklı olanı <span>bul</span>', 'Dört öğe, biri diğerlerine uymuyor. Onu bul, hızlı.',
        'olabildiğince çok farklı olanı bulmak için.', 'Tüm farklı olanlar bulundu!', 'İyi saklanmışlardı! Özete bak.',
        'Uymayana dokun.', 'Hangisi farklı?', 'Seçimin: {v}', 'Farklı olan: {v}', 'Diğerleri: {v}'],
 'th': ['หาตัวที่ไม่เข้าพวก', 'หาตัวที่<span>ไม่เข้าพวก</span>', 'สี่อย่าง มีหนึ่งที่ไม่เข้าพวก หาให้เจอ เร็วเข้า',
        'เพื่อหาตัวที่ไม่เข้าพวกให้ได้มากที่สุด', 'เจอครบทุกตัวแล้ว!', 'ซ่อนตัวเก่งมาก ดูสรุปกัน',
        'แตะอันที่ไม่เข้าพวก', 'อันไหนไม่เข้าพวก?', 'คุณเลือก: {v}', 'ตัวที่ไม่เข้าพวก: {v}', 'ที่เหลือ: {v}'],
 'zh-hans': ['找出异类', '找出<span>异类</span>', '四个选项，有一个不属于这里。快把它找出来。',
        '尽可能多地找出异类。', '所有异类都找到了！', '它们藏得真好！看看总结。',
        '点击不属于这一组的那个。', '哪个是异类？', '你选了：{v}', '异类：{v}', '其他：{v}'],
 'zh-hant': ['找出異類', '找出<span>異類</span>', '四個選項，有一個不屬於這裡。快把它找出來。',
        '盡可能多地找出異類。', '所有異類都找到了！', '它們藏得真好！看看總結。',
        '點擊不屬於這一組的那個。', '哪個是異類？', '你選了：{v}', '異類：{v}', '其他：{v}'],
 'ms': ['Cari yang Ganjil', 'Cari yang <span>Ganjil</span>', 'Empat item, satu tidak sepadan. Cari ia, cepat.',
        'untuk mencari seberapa banyak yang ganjil.', 'Semua yang ganjil sudah dijumpai!', 'Pandai mereka bersembunyi! Lihat ringkasan.',
        'Ketik yang tidak sepadan.', 'Yang mana ganjil?', 'Pilihan kamu: {v}', 'Yang ganjil: {v}', 'Yang lain: {v}'],
 'ar': ['ابحث عن الدخيل', 'ابحث عن <span>الدخيل</span>', 'أربعة عناصر، واحد منها لا ينتمي إليها. اعثر عليه بسرعة.',
        'للعثور على أكبر عدد من الدخلاء.', 'عثرت على كل الدخلاء!', 'كانوا مختبئين جيدًا! انظر إلى الملخص.',
        'اضغط على العنصر الذي لا ينتمي.', 'أيّها الدخيل؟', 'اخترت: {v}', 'الدخيل: {v}', 'الباقي: {v}'],
 'ko': ['다른 하나 찾기', '다른 하나 <span>찾기</span>', '네 가지 중 하나만 어울리지 않아요. 빨리 찾아보세요.',
        '최대한 많이 찾아내세요.', '모두 찾아냈어요!', '꽤 잘 숨어 있었죠? 요약을 확인해 보세요.',
        '어울리지 않는 하나를 누르세요.', '어울리지 않는 것은?', '내 선택: {v}', '정답: {v}', '나머지: {v}'],
 'vi': ['Tìm kẻ lạc loài', 'Tìm kẻ <span>lạc loài</span>', 'Bốn mục, có một mục không cùng nhóm. Tìm ra nó, nhanh lên.',
        'để tìm ra càng nhiều kẻ lạc loài càng tốt.', 'Đã tìm ra hết kẻ lạc loài!', 'Chúng trốn kỹ thật! Xem phần tổng kết.',
        'Chạm vào mục không cùng nhóm.', 'Đâu là kẻ lạc loài?', 'Bạn chọn: {v}', 'Kẻ lạc loài: {v}', 'Còn lại: {v}'],
 'ja': ['仲間はずれを探せ', '<span>仲間はずれ</span>を探せ', '4つのうち、1つだけ仲間はずれ。素早く見つけよう。',
        'できるだけ多くの仲間はずれを見つけよう。', '仲間はずれを全部見つけた！', 'うまく隠れていたね！まとめを確認しよう。',
        '仲間はずれをタップ。', '仲間はずれはどれ？', 'あなたの選択：{v}', '仲間はずれ：{v}', 'ほか：{v}'],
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
        for k in ('chose', 'odd', 'others'): assert '{v}' in d[k], (lg, k)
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
