"""Textes propres à Bubble Rush, 23 langues. Les textes communs sont dans assets/sqd-i18n.js.

r3, m2 et m3 reprennent les textes de Vrai ou Fake ; miss et hit ceux de Plus ou Moins.
Pour modifier un texte : le changer ici, puis réinjecter dans la démo :
    python3 tools/i18n_bubble.py catalogue/bubble-rush/index.html
"""
import json, os, re, sys

ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ICI)
from i18n_core import load

NEW = ['intro', 'r1', 'r2b', 'rPen', 'm1', 'trap', 'gone', 'goodLab', 'goal']
FROM_VOF = ['r3', 'm2', 'm3']
FROM_PM = ['miss', 'hit']
N = ' '

S = {
 'fr': ['Des bulles montent. Attrape les bonnes, laisse filer les pièges. Vite.', 'pour attraper un max de bonnes bulles.',
        'par bonne bulle attrapée.', 'si tu touches un piège. Ça coûte du temps, pas des points.',
        'Quelques bulles t’ont eu. Regarde lesquelles.', 'C’était un piège', 'Bon réflexe qui t’a échappé', 'Bon réflexe',
        'Attrape les bonnes bulles' + N + '!'],
 'en': ['Bubbles float up. Catch the good ones, let the traps go. Fast.', 'to catch as many good bubbles as you can.',
        'per good bubble caught.', 'if you tap a trap. It costs time, not points.',
        'A few bubbles got you. Check which ones.', 'It was a trap', 'A good one that got away', 'Good move', 'Catch the good bubbles!'],
 'es': ['Suben burbujas. Atrapa las buenas, deja pasar las trampas. Rápido.', 'para atrapar el máximo de burbujas buenas.',
        'por burbuja buena atrapada.', 'si tocas una trampa. Cuesta tiempo, no puntos.',
        'Algunas burbujas te engañaron. Mira cuáles.', 'Era una trampa', 'Una buena que se te escapó', 'Buen reflejo',
        '¡Atrapa las burbujas buenas!'],
 'it': ['Salgono bolle. Prendi quelle giuste, lascia andare le trappole. Veloce.', 'per prendere più bolle giuste possibile.',
        'per ogni bolla giusta presa.', 'se tocchi una trappola. Costa tempo, non punti.',
        'Qualche bolla ti ha fregato. Guarda quali.', 'Era una trappola', 'Una giusta che ti è sfuggita', 'Buona abitudine',
        'Prendi le bolle giuste!'],
 'de': ['Blasen steigen auf. Fang die richtigen, lass die Fallen ziehen. Schnell.', 'um so viele richtige Blasen wie möglich zu fangen.',
        'pro gefangener richtiger Blase.', 'wenn du eine Falle antippst. Kostet Zeit, keine Punkte.',
        'Ein paar Blasen haben dich erwischt. Schau, welche.', 'Das war eine Falle', 'Eine richtige, die dir entwischt ist',
        'Gute Gewohnheit', 'Fang die richtigen Blasen!'],
 'nl': ['Er stijgen bellen op. Vang de goede, laat de valkuilen gaan. Snel.', 'om zoveel mogelijk goede bellen te vangen.',
        'per gevangen goede bel.', 'als je een valkuil aantikt. Kost tijd, geen punten.',
        'Een paar bellen hadden je te pakken. Kijk welke.', 'Dat was een valkuil', 'Een goede die ontsnapte', 'Goede gewoonte',
        'Vang de goede bellen!'],
 'pt': ['Sobem bolhas. Apanha as boas, deixa passar as armadilhas. Depressa.', 'para apanhar o máximo de bolhas boas.',
        'por cada bolha boa apanhada.', 'se tocares numa armadilha. Custa tempo, não pontos.',
        'Algumas bolhas apanharam-te. Vê quais.', 'Era uma armadilha', 'Uma boa que te escapou', 'Bom hábito', 'Apanha as bolhas boas!'],
 'pt-br': ['Bolhas sobem. Pegue as boas, deixe as armadilhas passarem. Rápido.', 'para pegar o máximo de bolhas boas.',
        'por bolha boa pega.', 'se tocar numa armadilha. Custa tempo, não pontos.',
        'Algumas bolhas te pegaram. Veja quais.', 'Era uma armadilha', 'Uma boa que escapou', 'Bom hábito', 'Pegue as bolhas boas!'],
 'ru': ['Поднимаются пузыри. Лови правильные, пропускай ловушки. Быстро.', 'чтобы поймать как можно больше правильных пузырей.',
        'за каждый правильный пузырь.', 'если нажмёшь на ловушку. Это стоит времени, а не очков.',
        'Несколько пузырей тебя провели. Посмотри какие.', 'Это была ловушка', 'Правильный, но упущенный', 'Полезная привычка',
        'Лови правильные пузыри!'],
 'pl': ['Bąbelki lecą w górę. Łap dobre, przepuszczaj pułapki. Szybko.', 'żeby złapać jak najwięcej dobrych bąbelków.',
        'za każdy złapany dobry bąbelek.', 'jeśli dotkniesz pułapki. Kosztuje czas, nie punkty.',
        'Kilka bąbelków cię zmyliło. Zobacz które.', 'To była pułapka', 'Dobry, który ci uciekł', 'Dobry nawyk', 'Łap dobre bąbelki!'],
 'ro': ['Urcă bule. Prinde-le pe cele bune, lasă capcanele să treacă. Repede.', 'ca să prinzi cât mai multe bule bune.',
        'pentru fiecare bulă bună prinsă.', 'dacă atingi o capcană. Costă timp, nu puncte.',
        'Câteva bule te-au păcălit. Vezi care.', 'Era o capcană', 'Una bună care ți-a scăpat', 'Obicei bun', 'Prinde bulele bune!'],
 'cs': ['Stoupají bubliny. Chytej ty správné, pasti nech plout. Rychle.', 'na chycení co nejvíce správných bublin.',
        'za každou chycenou správnou bublinu.', 'když klepneš na past. Stojí to čas, ne body.',
        'Pár bublin tě nachytalo. Podívej se které.', 'Byla to past', 'Správná, která ti utekla', 'Dobrý zvyk', 'Chytej správné bubliny!'],
 'sk': ['Stúpajú bubliny. Chytaj tie správne, pasce nechaj tak. Rýchlo.', 'na chytenie čo najviac správnych bublín.',
        'za každú chytenú správnu bublinu.', 'keď ťukneš na pascu. Stojí to čas, nie body.',
        'Pár bublín ťa nachytalo. Pozri sa ktoré.', 'Bola to pasca', 'Správna, ktorá ti ušla', 'Dobrý zvyk', 'Chytaj správne bubliny!'],
 'hu': ['Buborékok szállnak fel. Kapd el a jókat, a csapdákat engedd el. Gyorsan.', 'hogy minél több jó buborékot elkapj.',
        'minden elkapott jó buborékért.', 'ha csapdára koppintasz. Időbe kerül, nem pontba.',
        'Néhány buborék becsapott. Nézd meg, melyek.', 'Csapda volt', 'Egy jó, ami elszállt', 'Jó szokás', 'Kapd el a jó buborékokat!'],
 'tr': ['Baloncuklar yükseliyor. İyileri yakala, tuzakları bırak. Hızlı.', 'olabildiğince çok iyi baloncuk yakalamak için.',
        'yakalanan her iyi baloncuk için.', 'bir tuzağa dokunursan. Puan değil, zaman kaybettirir.',
        'Birkaç baloncuk seni yanılttı. Hangileri olduğuna bak.', 'Bu bir tuzaktı', 'Kaçırdığın iyi bir baloncuk', 'İyi alışkanlık',
        'İyi baloncukları yakala!'],
 'th': ['ฟองลอยขึ้นมา จับฟองที่ดี ปล่อยกับดักไป เร็วเข้า', 'เพื่อจับฟองดีให้ได้มากที่สุด', 'ต่อฟองดีหนึ่งลูกที่จับได้',
        'ถ้าแตะกับดัก เสียเวลา ไม่เสียคะแนน', 'มีฟองบางลูกหลอกคุณได้ ลองดูว่าลูกไหน', 'อันนี้คือกับดัก', 'ฟองดีที่หลุดไป', 'นิสัยที่ดี',
        'จับฟองที่ดี!'],
 'zh-hans': ['泡泡往上飘。抓住好的，放过陷阱。要快。', '尽可能多地抓住好泡泡。', '每抓住一个好泡泡。', '点到陷阱时。扣时间，不扣分。',
        '有几个泡泡骗到了你。看看是哪几个。', '这是个陷阱', '溜走的好泡泡', '好习惯', '抓住好泡泡！'],
 'zh-hant': ['泡泡往上飄。抓住好的，放過陷阱。要快。', '盡可能多地抓住好泡泡。', '每抓住一個好泡泡。', '點到陷阱時。扣時間，不扣分。',
        '有幾個泡泡騙到了你。看看是哪幾個。', '這是個陷阱', '溜走的好泡泡', '好習慣', '抓住好泡泡！'],
 'ms': ['Gelembung naik. Tangkap yang baik, biarkan perangkap berlalu. Cepat.', 'untuk menangkap seberapa banyak gelembung yang baik.',
        'bagi setiap gelembung baik yang ditangkap.', 'jika kamu ketik perangkap. Rugi masa, bukan mata.',
        'Beberapa gelembung memerangkap kamu. Lihat yang mana.', 'Itu perangkap', 'Yang baik tetapi terlepas', 'Tabiat baik',
        'Tangkap gelembung yang baik!'],
 'ar': ['تصعد الفقاعات. التقط الجيدة واترك الفخاخ تمر. بسرعة.', 'لالتقاط أكبر عدد من الفقاعات الجيدة.', 'لكل فقاعة جيدة تلتقطها.',
        'إذا لمست فخًا. تخسر وقتًا لا نقاطًا.', 'خدعتك بعض الفقاعات. انظر أيّها.', 'كان فخًا', 'فقاعة جيدة أفلتت منك', 'عادة جيدة',
        'التقط الفقاعات الجيدة!'],
 'ko': ['거품이 올라와요. 좋은 건 잡고 함정은 보내세요. 빠르게.', '좋은 거품을 최대한 많이 잡으세요.', '좋은 거품 하나를 잡을 때마다.',
        '함정을 누르면 점수가 아니라 시간이 줄어요.', '몇몇 거품에 속았네요. 어떤 건지 확인해 보세요.', '함정이었어요', '놓친 좋은 거품',
        '좋은 습관', '좋은 거품을 잡으세요!'],
 'vi': ['Bong bóng bay lên. Bắt cái tốt, để bẫy bay qua. Nhanh lên.', 'để bắt càng nhiều bong bóng tốt càng hay.',
        'cho mỗi bong bóng tốt bắt được.', 'nếu chạm vào bẫy. Mất thời gian, không mất điểm.',
        'Vài bong bóng đã lừa bạn. Xem đó là cái nào.', 'Đó là một cái bẫy', 'Một cái tốt đã bay mất', 'Thói quen tốt', 'Bắt bong bóng tốt!'],
 'ja': ['泡が浮かんでくる。いい泡はキャッチ、ワナは見送ろう。素早く。', 'いい泡をできるだけ多くキャッチしよう。', 'いい泡1つキャッチごとに。',
        'ワナに触れたら。減るのはポイントじゃなく時間。', 'いくつかの泡にだまされたね。どれか確認しよう。', 'ワナだった', '逃したいい泡',
        'いい習慣', 'いい泡をキャッチ！'],
}

def build():
    vof = load(os.path.join(ICI, 'i18n_vof.py'), 'i18n_vof').T
    pm = load(os.path.join(ICI, 'i18n_pm.py'), 'i18n_pm').build()
    T = {}
    for lg, vals in S.items():
        assert len(vals) == len(NEW), lg
        d = {'game': 'Bubble Rush', 'title': 'Bubble <span>Rush</span>'}
        d.update(dict(zip(NEW, vals)))
        d.update({k: vof[lg][k] for k in FROM_VOF})
        d.update({k: pm[lg][k] for k in FROM_PM})
        T[lg] = d
    assert set(T) == set(vof), set(vof) ^ set(T)
    for lg, d in T.items():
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
