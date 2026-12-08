"""Textes propres à Plus ou Moins, 23 langues. Les textes communs sont dans assets/sqd-i18n.js.

r3, m2 et m3 reprennent les textes de Vrai ou Fake (déjà traduits, valables ici).
Pour modifier un texte : le changer ici, puis réinjecter dans la démo :
    python3 tools/i18n_pm.py catalogue/plus-ou-moins/index.html
"""
import json, os, re, sys

ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ICI)
from i18n_core import load

NEW = ['game', 'title', 'intro', 'r1', 'allSeen', 'm1', 'miss', 'hit', 'vs']
FROM_VOF = ['r3', 'm2', 'm3']
N = ' '

S = {
 'fr': ['Plus ou Moins', 'Plus ou <span>moins</span>', 'Deux choix, une seule bonne réponse. Touche celui qui en a le plus… ou le moins.',
        'pour enchaîner un max de duels. Lis bien la question.', 'Tous les duels sont faits' + N + '!',
        'Pas si évident, hein' + N + '? Regarde les vrais chiffres.', 'Ce qui t’a piégé', 'Ce que tu as réussi', 'ou'],
 'en': ['More or Less', 'More or <span>less</span>', 'Two choices, one right answer. Tap the one with more… or less.',
        'to take on as many face-offs as you can. Read the question carefully.', 'All face-offs done!',
        'Not so obvious, right? Check the real numbers.', 'What tricked you', 'What you got right', 'or'],
 'es': ['Más o menos', 'Más o <span>menos</span>', 'Dos opciones, una sola respuesta correcta. Toca la que tenga más… o menos.',
        'para encadenar el máximo de duelos. Lee bien la pregunta.', '¡Todos los duelos hechos!',
        'No era tan obvio, ¿eh? Mira las cifras reales.', 'Lo que te pilló', 'Lo que acertaste', 'o'],
 'it': ['Più o meno', 'Più o <span>meno</span>', 'Due scelte, una sola risposta giusta. Tocca quella che ne ha di più… o di meno.',
        'per affrontare più sfide possibile. Leggi bene la domanda.', 'Tutte le sfide fatte!',
        'Non così ovvio, eh? Guarda i numeri veri.', 'Cosa ti ha fregato', 'Cosa hai indovinato', 'o'],
 'de': ['Mehr oder weniger', 'Mehr oder <span>weniger</span>', 'Zwei Optionen, nur eine ist richtig. Tipp auf die, die mehr hat… oder weniger.',
        'um so viele Duelle wie möglich zu schaffen. Lies die Frage genau.', 'Alle Duelle geschafft!',
        'Gar nicht so klar, oder? Schau dir die echten Zahlen an.', 'Was dich reingelegt hat', 'Was du richtig hattest', 'oder'],
 'nl': ['Meer of minder', 'Meer of <span>minder</span>', 'Twee keuzes, één goed antwoord. Tik op degene met meer… of minder.',
        'om zoveel mogelijk duels te spelen. Lees de vraag goed.', 'Alle duels gespeeld!',
        'Niet zo vanzelfsprekend, hè? Bekijk de echte cijfers.', 'Waar je in trapte', 'Wat je goed had', 'of'],
 'pt': ['Mais ou menos', 'Mais ou <span>menos</span>', 'Duas opções, uma só resposta certa. Toca na que tem mais… ou menos.',
        'para fazer o máximo de duelos. Lê bem a pergunta.', 'Todos os duelos feitos!',
        'Não era assim tão óbvio, pois não? Vê os números reais.', 'O que te apanhou', 'O que acertaste', 'ou'],
 'pt-br': ['Mais ou menos', 'Mais ou <span>menos</span>', 'Duas opções, uma só resposta certa. Toque na que tem mais… ou menos.',
        'para fazer o máximo de duelos. Leia bem a pergunta.', 'Todos os duelos feitos!',
        'Não era tão óbvio, né? Veja os números reais.', 'O que te pegou', 'O que você acertou', 'ou'],
 'ru': ['Больше или меньше', 'Больше или <span>меньше</span>', 'Два варианта, правильный один. Выбери, где больше… или меньше.',
        'чтобы пройти как можно больше дуэлей. Читай вопрос внимательно.', 'Все дуэли пройдены!',
        'Не так уж очевидно, правда? Посмотри на настоящие цифры.', 'На чём ты попался', 'Что ты угадал', 'или'],
 'pl': ['Więcej czy mniej', 'Więcej czy <span>mniej</span>', 'Dwie opcje, jedna dobra odpowiedź. Dotknij tej, która ma więcej… albo mniej.',
        'żeby rozegrać jak najwięcej pojedynków. Czytaj uważnie pytanie.', 'Wszystkie pojedynki rozegrane!',
        'Nie takie oczywiste, co? Zobacz prawdziwe liczby.', 'Co cię zmyliło', 'Twoje trafienia', 'czy'],
 'ro': ['Mai mult sau mai puțin', 'Mai mult sau <span>mai puțin</span>', 'Două variante, un singur răspuns corect. Atinge-o pe cea care are mai mult… sau mai puțin.',
        'ca să joci cât mai multe dueluri. Citește bine întrebarea.', 'Toate duelurile gata!',
        'Nu era chiar evident, nu? Vezi cifrele reale.', 'Ce te-a păcălit', 'Ce ai nimerit', 'sau'],
 'cs': ['Více nebo méně', 'Více nebo <span>méně</span>', 'Dvě možnosti, jedna správná odpověď. Klepni na tu, která má víc… nebo míň.',
        'na co nejvíc soubojů. Čti otázku pozorně.', 'Všechny souboje hotové!',
        'Není to tak jasné, co? Podívej se na skutečná čísla.', 'Co tě nachytalo', 'Co ti vyšlo', 'nebo'],
 'sk': ['Viac alebo menej', 'Viac alebo <span>menej</span>', 'Dve možnosti, jedna správna odpoveď. Ťukni na tú, ktorá má viac… alebo menej.',
        'na čo najviac súbojov. Čítaj otázku pozorne.', 'Všetky súboje hotové!',
        'Nie je to také jasné, čo? Pozri sa na skutočné čísla.', 'Čo ťa nachytalo', 'Čo ti vyšlo', 'alebo'],
 'hu': ['Több vagy kevesebb', 'Több vagy <span>kevesebb</span>', 'Két lehetőség, egy jó válasz. Koppints arra, amelyikből több van… vagy kevesebb.',
        'hogy minél több párbajt lejátssz. Figyelmesen olvasd el a kérdést.', 'Minden párbaj kész!',
        'Nem is olyan egyértelmű, ugye? Nézd meg a valódi számokat.', 'Ami becsapott', 'Amit eltaláltál', 'vagy'],
 'tr': ['Çok mu Az mı', 'Çok mu <span>az mı</span>', 'İki seçenek, tek doğru cevap. Daha çok olana dokun… ya da daha az olana.',
        'olabildiğince çok düello yapmak için. Soruyu dikkatli oku.', 'Tüm düellolar bitti!',
        'O kadar da kolay değil, değil mi? Gerçek rakamlara bak.', 'Seni yanıltanlar', 'Bildiklerin', 'veya'],
 'th': ['มากหรือน้อย', 'มากหรือ<span>น้อย</span>', 'สองตัวเลือก คำตอบถูกมีข้อเดียว แตะอันที่มากกว่า… หรือน้อยกว่า',
        'เพื่อดวลให้ได้มากที่สุด อ่านคำถามให้ดี', 'ดวลครบทุกข้อแล้ว!',
        'ไม่ง่ายอย่างที่คิดใช่ไหม ดูตัวเลขจริงกัน', 'ข้อที่พลาด', 'ข้อที่ตอบถูก', 'หรือ'],
 'zh-hans': ['比多少', '比<span>多少</span>', '两个选项，只有一个正确。点更多的那个……或更少的那个。',
        '尽可能多地完成对决。仔细看问题。', '所有对决完成！', '没那么简单吧？看看真实数字。', '你被难住的', '你答对的', '或'],
 'zh-hant': ['比多少', '比<span>多少</span>', '兩個選項，只有一個正確。點更多的那個……或更少的那個。',
        '盡可能多地完成對決。仔細看問題。', '所有對決完成！', '沒那麼簡單吧？看看真實數字。', '你被難住的', '你答對的', '或'],
 'ms': ['Lebih atau Kurang', 'Lebih atau <span>kurang</span>', 'Dua pilihan, satu jawapan betul. Ketik yang lebih banyak… atau lebih sedikit.',
        'untuk menyelesaikan seberapa banyak pertarungan. Baca soalan dengan teliti.', 'Semua pertarungan selesai!',
        'Tak semudah itu, kan? Lihat angka sebenar.', 'Yang memerangkap kamu', 'Yang kamu betul', 'atau'],
 'ar': ['أكثر أم أقل', 'أكثر أم <span>أقل</span>', 'خياران وإجابة صحيحة واحدة. اضغط على الأكثر… أو الأقل.',
        'لخوض أكبر عدد من المواجهات. اقرأ السؤال جيدًا.', 'انتهت كل المواجهات!',
        'ليس بهذه البساطة، أليس كذلك؟ انظر إلى الأرقام الحقيقية.', 'ما أوقعك في الفخ', 'ما أصبت فيه', 'أم'],
 'ko': ['많을까 적을까', '많을까 <span>적을까</span>', '두 가지 중 정답은 하나. 더 많은 쪽을 누르세요… 아니면 더 적은 쪽.',
        '최대한 많은 대결을 해 보세요. 질문을 잘 읽으세요.', '모든 대결 완료!',
        '생각보다 쉽지 않죠? 실제 숫자를 확인해 보세요.', '헷갈렸던 문제', '맞힌 문제', '또는'],
 'vi': ['Nhiều hay Ít', 'Nhiều hay <span>ít</span>', 'Hai lựa chọn, một đáp án đúng. Chạm vào cái nhiều hơn… hoặc ít hơn.',
        'để đấu càng nhiều lượt càng tốt. Đọc kỹ câu hỏi.', 'Đã xong mọi lượt đấu!',
        'Không dễ như tưởng nhỉ? Xem số liệu thật nhé.', 'Câu làm bạn mắc bẫy', 'Câu bạn trả lời đúng', 'hay'],
 'ja': ['多い？少ない？', '多い？<span>少ない？</span>', '選択肢は2つ、正解は1つ。多い方をタップ…または少ない方。',
        'できるだけ多く対決しよう。問題文をよく読んで。', '全対決クリア！',
        '意外と難しいでしょ？本当の数字を見てみよう。', '引っかかった問題', '正解した問題', 'または'],
}

def build():
    vof = load(os.path.join(ICI, 'i18n_vof.py'), 'i18n_vof').T
    T = {}
    for lg, vals in S.items():
        assert len(vals) == len(NEW), lg
        d = dict(zip(NEW, vals))
        d.update({k: vof[lg][k] for k in FROM_VOF})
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
