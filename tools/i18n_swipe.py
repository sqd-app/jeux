"""Textes propres à Swipe Express, 23 langues. Les textes communs sont dans assets/sqd-i18n.js.

r3, allSeen, m2 et m3 reprennent les textes de Vrai ou Fake (déjà traduits, valables ici).
Pour modifier un texte : le changer ici, puis réinjecter dans la démo :
    python3 tools/i18n_swipe.py catalogue/swipe-express/index.html
"""
import json, os, re, sys

ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ICI)
from i18n_core import load

NEW = ['intro', 'r1', 'hint', 'm1', 'miss', 'hit', 'answer']
FROM_VOF = ['r3', 'allSeen', 'm2', 'm3']

S = {
 'fr': ['Une carte arrive, tu la balances du bon côté. Le plus vite possible.',
        'pour trier un max de cartes. Elles s’enchaînent, sans pause.',
        'Glisse la carte à gauche ou à droite, ou touche un bouton.',
        'Quelques cartes t’ont échappé. Regarde lesquelles.', 'Mal triées', 'Bien triées', 'C’était : {c}'],
 'en': ['A card comes in, you swipe it to the right side. As fast as you can.',
        'to sort as many cards as you can. They keep coming, no breaks.',
        'Swipe the card left or right, or tap a button.',
        'A few cards got past you. Check which ones.', 'Sorted wrong', 'Sorted right', 'It was: {c}'],
 'es': ['Llega una carta y la deslizas al lado correcto. Lo más rápido posible.',
        'para clasificar el máximo de cartas. No paran de llegar.',
        'Desliza la carta a la izquierda o a la derecha, o toca un botón.',
        'Algunas cartas se te escaparon. Mira cuáles.', 'Mal clasificadas', 'Bien clasificadas', 'Era: {c}'],
 'it': ['Arriva una carta, la scorri dal lato giusto. Il più veloce possibile.',
        'per smistare più carte possibile. Arrivano senza sosta.',
        'Scorri la carta a sinistra o a destra, oppure tocca un pulsante.',
        'Qualche carta ti è sfuggita. Guarda quali.', 'Smistate male', 'Smistate bene', 'Era: {c}'],
 'de': ['Eine Karte kommt, du wischst sie auf die richtige Seite. So schnell wie möglich.',
        'um so viele Karten wie möglich zu sortieren. Sie kommen ohne Pause.',
        'Wisch die Karte nach links oder rechts oder tipp auf einen Button.',
        'Ein paar Karten sind dir entwischt. Schau, welche.', 'Falsch sortiert', 'Richtig sortiert', 'Richtig war: {c}'],
 'nl': ['Er komt een kaart, jij swipet hem naar de goede kant. Zo snel mogelijk.',
        'om zoveel mogelijk kaarten te sorteren. Ze blijven komen, zonder pauze.',
        'Swipe de kaart naar links of rechts, of tik op een knop.',
        'Een paar kaarten zijn je ontglipt. Kijk welke.', 'Fout gesorteerd', 'Goed gesorteerd', 'Het was: {c}'],
 'pt': ['Chega uma carta, deslizas para o lado certo. O mais rápido possível.',
        'para separar o máximo de cartas. Não param de chegar.',
        'Desliza a carta para a esquerda ou para a direita, ou toca num botão.',
        'Algumas cartas escaparam-te. Vê quais.', 'Mal separadas', 'Bem separadas', 'Era: {c}'],
 'pt-br': ['Chega uma carta, você desliza para o lado certo. O mais rápido possível.',
        'para separar o máximo de cartas. Elas não param de chegar.',
        'Deslize a carta para a esquerda ou para a direita, ou toque em um botão.',
        'Algumas cartas escaparam. Veja quais.', 'Mal separadas', 'Bem separadas', 'Era: {c}'],
 'ru': ['Появляется карточка, смахни её в нужную сторону. Как можно быстрее.',
        'чтобы разобрать как можно больше карточек. Они идут без остановки.',
        'Смахни карточку влево или вправо или нажми на кнопку.',
        'Несколько карточек ускользнули. Посмотри какие.', 'Ошибки', 'Верно', 'Правильно: {c}'],
 'pl': ['Pojawia się karta, przesuń ją na właściwą stronę. Jak najszybciej.',
        'żeby posortować jak najwięcej kart. Lecą bez przerwy.',
        'Przesuń kartę w lewo lub w prawo albo dotknij przycisku.',
        'Kilka kart ci umknęło. Zobacz które.', 'Źle posortowane', 'Dobrze posortowane', 'Poprawnie: {c}'],
 'ro': ['Vine o carte, o glisezi în partea bună. Cât mai repede.',
        'ca să sortezi cât mai multe cărți. Vin fără pauză.',
        'Glisează cartea la stânga sau la dreapta sau atinge un buton.',
        'Câteva cărți ți-au scăpat. Vezi care.', 'Sortate greșit', 'Sortate corect', 'Era: {c}'],
 'cs': ['Přijde karta a ty ji přetáhneš na správnou stranu. Co nejrychleji.',
        'na roztřídění co nejvíce karet. Chodí bez přestávky.',
        'Přetáhni kartu doleva nebo doprava, nebo klepni na tlačítko.',
        'Pár karet ti uteklo. Podívej se které.', 'Špatně zařazené', 'Správně zařazené', 'Správně: {c}'],
 'sk': ['Príde karta a ty ju potiahneš na správnu stranu. Čo najrýchlejšie.',
        'na roztriedenie čo najviac kariet. Chodia bez prestávky.',
        'Potiahni kartu doľava alebo doprava, alebo ťukni na tlačidlo.',
        'Pár kariet ti ušlo. Pozri sa ktoré.', 'Zle zaradené', 'Správne zaradené', 'Správne: {c}'],
 'hu': ['Jön egy kártya, húzd a jó oldalra. Amilyen gyorsan csak tudod.',
        'hogy minél több kártyát szétválogass. Szünet nélkül jönnek.',
        'Húzd a kártyát balra vagy jobbra, vagy koppints egy gombra.',
        'Néhány kártya kicsúszott a kezedből. Nézd meg, melyek.', 'Rosszul válogatva', 'Jól válogatva', 'Helyesen: {c}'],
 'tr': ['Bir kart gelir, onu doğru tarafa kaydırırsın. Olabildiğince hızlı.',
        'olabildiğince çok kart ayırmak için. Ara vermeden gelirler.',
        'Kartı sola ya da sağa kaydır veya bir düğmeye dokun.',
        'Birkaç kart elinden kaçtı. Hangileri olduğuna bak.', 'Yanlış ayrılanlar', 'Doğru ayrılanlar', 'Doğrusu: {c}'],
 'th': ['การ์ดมาแล้ว ปัดไปฝั่งที่ถูกต้อง ให้เร็วที่สุด',
        'เพื่อคัดแยกการ์ดให้ได้มากที่สุด การ์ดมาต่อเนื่องไม่มีพัก',
        'ปัดการ์ดไปซ้ายหรือขวา หรือแตะปุ่ม',
        'มีการ์ดบางใบหลุดมือไป ลองดูว่าใบไหน', 'คัดแยกผิด', 'คัดแยกถูก', 'คำตอบ: {c}'],
 'zh-hans': ['卡片来了，把它滑到正确的一边。越快越好。', '尽可能多地分类卡片。卡片会不停出现。',
        '向左或向右滑动卡片，或点击按钮。', '有几张卡片溜走了。看看是哪几张。', '分错了', '分对了', '正确答案：{c}'],
 'zh-hant': ['卡片來了，把它滑到正確的一邊。越快越好。', '盡可能多地分類卡片。卡片會不停出現。',
        '向左或向右滑動卡片，或點擊按鈕。', '有幾張卡片溜走了。看看是哪幾張。', '分錯了', '分對了', '正確答案：{c}'],
 'ms': ['Satu kad muncul, leret ke sebelah yang betul. Secepat mungkin.',
        'untuk mengasingkan seberapa banyak kad. Kad datang tanpa henti.',
        'Leret kad ke kiri atau ke kanan, atau ketik butang.',
        'Beberapa kad terlepas. Lihat yang mana.', 'Salah asing', 'Betul asing', 'Jawapan: {c}'],
 'ar': ['تظهر بطاقة، اسحبها إلى الجهة الصحيحة. بأسرع ما يمكن.', 'لفرز أكبر عدد من البطاقات. تتوالى دون توقف.',
        'اسحب البطاقة يسارًا أو يمينًا، أو اضغط على زر.', 'فاتتك بعض البطاقات. انظر أيّها.',
        'فرز خاطئ', 'فرز صحيح', 'الإجابة: {c}'],
 'ko': ['카드가 나오면 맞는 쪽으로 밀어요. 최대한 빠르게.', '최대한 많은 카드를 분류하세요. 쉬지 않고 계속 나와요.',
        '카드를 왼쪽이나 오른쪽으로 밀거나 버튼을 누르세요.', '몇 장을 놓쳤어요. 어떤 카드인지 확인해 보세요.',
        '잘못 분류', '올바른 분류', '정답: {c}'],
 'vi': ['Một thẻ xuất hiện, bạn vuốt nó sang đúng bên. Càng nhanh càng tốt.',
        'để phân loại càng nhiều thẻ càng tốt. Thẻ đến liên tục, không nghỉ.',
        'Vuốt thẻ sang trái hoặc phải, hoặc chạm vào nút.',
        'Vài thẻ đã lọt qua. Xem đó là thẻ nào.', 'Phân loại sai', 'Phân loại đúng', 'Đáp án: {c}'],
 'ja': ['カードが来たら、正しい側にスワイプ。できるだけ速く。', 'できるだけ多くのカードを仕分けよう。休みなく次々に来るよ。',
        'カードを左か右にスワイプするか、ボタンをタップ。', '何枚か取りこぼしたね。どれか確認しよう。',
        '仕分けミス', '正しく仕分け', '正解：{c}'],
}

# Ajustements quand le texte de Vrai ou Fake parle d'affirmations plutôt que de cartes
OVERRIDE = {'ar': {'allSeen': 'فرزت كل البطاقات!'}}

def build():
    vof = load(os.path.join(ICI, 'i18n_vof.py'), 'i18n_vof').T
    T = {}
    for lg, vals in S.items():
        assert len(vals) == len(NEW), lg
        d = {'game': 'Swipe Express', 'title': 'Swipe <span>Express</span>'}
        d.update(dict(zip(NEW, vals)))
        d.update({k: vof[lg][k] for k in FROM_VOF})
        d.update(OVERRIDE.get(lg, {}))
        T[lg] = d
    assert set(T) == set(vof), set(vof) ^ set(T)
    for lg, d in T.items():
        for k, v in d.items():
            if '—' in v or '–' in v: sys.exit(f'tiret long : {lg} {k}')
        assert '{c}' in d['answer'], lg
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
