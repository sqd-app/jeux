"""Textes propres au Juste Chiffre, 23 langues. Les textes communs sont dans assets/sqd-i18n.js.

Les clés du format séries (serieN, within, perfect…) servent au portage sur la DA de Félix.
r3, m2 et m3 reprennent les textes de Vrai ou Fake ; miss et hit ceux de Plus ou Moins.
Pour modifier un texte : le changer ici, puis réinjecter dans la démo :
    python3 tools/i18n_jc.py catalogue/juste-chiffre/index.html
"""
import json, os, re, sys

ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ICI)
from i18n_core import load

NEW = ['game', 'title', 'intro', 'r1', 'r2j', 'allSeen', 'm1', 'validate', 'pass', 'ph', 'yours', 'right', 'near', 'none']
FROM_VOF = ['r3', 'm2', 'm3']
FROM_PM = ['miss', 'hit']
N = ' '

S = {
 'fr': ['Le Juste Chiffre', 'Le juste <span>chiffre</span>', 'Une question, un chiffre à deviner. Plus tu tombes près, plus tu marques.',
        'pour répondre à un max de questions.', 'si tu tombes tout près, +5 si tu n’es pas loin. Pas de malus.',
        'Toutes les questions sont passées' + N + '!', 'Pas facile d’estimer' + N + '! Regarde les bonnes réponses.',
        'Valider', 'Passer', 'Ton estimation', 'Ta réponse' + N + ': {v}', 'Bonne réponse' + N + ': {v}', 'Pas loin', 'Pas de réponse'],
 'en': ['The Right Number', 'The right <span>number</span>', 'One question, one number to guess. The closer you get, the more you score.',
        'to answer as many questions as you can.', 'if you’re spot on, +5 if you’re close. No penalty.',
        'You’ve done every question!', 'Not easy to estimate! Check the right answers.',
        'Submit', 'Skip', 'Your guess', 'Your answer: {v}', 'Right answer: {v}', 'Close', 'No answer'],
 'es': ['La cifra exacta', 'La cifra <span>exacta</span>', 'Una pregunta, un número que adivinar. Cuanto más cerca, más puntos.',
        'para responder el máximo de preguntas.', 'si das en el clavo, +5 si te acercas. Sin penalización.',
        '¡Has hecho todas las preguntas!', '¡No es fácil estimar! Mira las respuestas correctas.',
        'Validar', 'Pasar', 'Tu estimación', 'Tu respuesta: {v}', 'Respuesta correcta: {v}', 'Cerca', 'Sin respuesta'],
 'it': ['Il numero giusto', 'Il numero <span>giusto</span>', 'Una domanda, un numero da indovinare. Più ti avvicini, più punti fai.',
        'per rispondere a più domande possibile.', 'se fai centro, +5 se ti avvicini. Nessuna penalità.',
        'Hai fatto tutte le domande!', 'Non è facile stimare! Guarda le risposte giuste.',
        'Conferma', 'Salta', 'La tua stima', 'La tua risposta: {v}', 'Risposta giusta: {v}', 'Vicino', 'Nessuna risposta'],
 'de': ['Die richtige Zahl', 'Die richtige <span>Zahl</span>', 'Eine Frage, eine Zahl zum Raten. Je näher du dran bist, desto mehr Punkte.',
        'um so viele Fragen wie möglich zu beantworten.', 'wenn du genau triffst, +5 wenn du nah dran bist. Kein Abzug.',
        'Du hast alle Fragen geschafft!', 'Schätzen ist gar nicht so leicht! Schau dir die richtigen Antworten an.',
        'Bestätigen', 'Weiter', 'Deine Schätzung', 'Deine Antwort: {v}', 'Richtige Antwort: {v}', 'Nah dran', 'Keine Antwort'],
 'nl': ['Het juiste getal', 'Het juiste <span>getal</span>', 'Eén vraag, één getal om te raden. Hoe dichterbij, hoe meer punten.',
        'om zoveel mogelijk vragen te beantwoorden.', 'als je raak gokt, +5 als je dichtbij zit. Geen strafpunten.',
        'Je hebt alle vragen gedaan!', 'Schatten is niet makkelijk! Bekijk de juiste antwoorden.',
        'Bevestigen', 'Overslaan', 'Jouw schatting', 'Jouw antwoord: {v}', 'Juist antwoord: {v}', 'Dichtbij', 'Geen antwoord'],
 'pt': ['O número certo', 'O número <span>certo</span>', 'Uma pergunta, um número para adivinhar. Quanto mais perto, mais pontos.',
        'para responder ao máximo de perguntas.', 'se acertares em cheio, +5 se ficares perto. Sem penalização.',
        'Fizeste todas as perguntas!', 'Não é fácil estimar! Vê as respostas certas.',
        'Validar', 'Passar', 'A tua estimativa', 'A tua resposta: {v}', 'Resposta certa: {v}', 'Perto', 'Sem resposta'],
 'pt-br': ['O número certo', 'O número <span>certo</span>', 'Uma pergunta, um número para adivinhar. Quanto mais perto, mais pontos.',
        'para responder o máximo de perguntas.', 'se acertar em cheio, +5 se ficar perto. Sem penalidade.',
        'Você fez todas as perguntas!', 'Não é fácil estimar! Veja as respostas certas.',
        'Confirmar', 'Pular', 'Seu palpite', 'Sua resposta: {v}', 'Resposta certa: {v}', 'Perto', 'Sem resposta'],
 'ru': ['Точное число', 'Точное <span>число</span>', 'Один вопрос, одно число. Чем ближе, тем больше очков.',
        'чтобы ответить на как можно больше вопросов.', 'если попадёшь точно, +5 если будешь близко. Без штрафов.',
        'Все вопросы пройдены!', 'Оценивать непросто! Посмотри правильные ответы.',
        'Ответить', 'Пропустить', 'Твоя оценка', 'Твой ответ: {v}', 'Правильный ответ: {v}', 'Близко', 'Нет ответа'],
 'pl': ['Właściwa liczba', 'Właściwa <span>liczba</span>', 'Jedno pytanie, jedna liczba do zgadnięcia. Im bliżej, tym więcej punktów.',
        'żeby odpowiedzieć na jak najwięcej pytań.', 'jeśli trafisz w punkt, +5 jeśli będziesz blisko. Bez kar.',
        'Wszystkie pytania za tobą!', 'Szacowanie nie jest łatwe! Zobacz poprawne odpowiedzi.',
        'Zatwierdź', 'Pomiń', 'Twój strzał', 'Twoja odpowiedź: {v}', 'Poprawna odpowiedź: {v}', 'Blisko', 'Brak odpowiedzi'],
 'ro': ['Cifra exactă', 'Cifra <span>exactă</span>', 'O întrebare, un număr de ghicit. Cu cât ești mai aproape, cu atât mai multe puncte.',
        'ca să răspunzi la cât mai multe întrebări.', 'dacă nimerești exact, +5 dacă ești aproape. Fără penalizare.',
        'Ai trecut prin toate întrebările!', 'Nu e ușor de estimat! Vezi răspunsurile corecte.',
        'Confirmă', 'Sari peste', 'Estimarea ta', 'Răspunsul tău: {v}', 'Răspuns corect: {v}', 'Aproape', 'Fără răspuns'],
 'cs': ['Správné číslo', 'Správné <span>číslo</span>', 'Jedna otázka, jedno číslo. Čím blíž, tím víc bodů.',
        'na zodpovězení co nejvíce otázek.', 'když se trefíš přesně, +5 když budeš blízko. Bez trestů.',
        'Všechny otázky hotové!', 'Odhadovat není snadné! Podívej se na správné odpovědi.',
        'Potvrdit', 'Přeskočit', 'Tvůj odhad', 'Tvoje odpověď: {v}', 'Správná odpověď: {v}', 'Blízko', 'Bez odpovědi'],
 'sk': ['Správne číslo', 'Správne <span>číslo</span>', 'Jedna otázka, jedno číslo. Čím bližšie, tým viac bodov.',
        'na zodpovedanie čo najviac otázok.', 'keď sa trafíš presne, +5 keď budeš blízko. Bez trestov.',
        'Všetky otázky hotové!', 'Odhadovať nie je ľahké! Pozri sa na správne odpovede.',
        'Potvrdiť', 'Preskočiť', 'Tvoj odhad', 'Tvoja odpoveď: {v}', 'Správna odpoveď: {v}', 'Blízko', 'Bez odpovede'],
 'hu': ['A pontos szám', 'A pontos <span>szám</span>', 'Egy kérdés, egy szám. Minél közelebb vagy, annál több pont.',
        'hogy minél több kérdésre válaszolj.', 'ha telitalálat, +5 ha közel vagy. Nincs levonás.',
        'Minden kérdésen túl vagy!', 'Nem könnyű megbecsülni! Nézd meg a helyes válaszokat.',
        'Mehet', 'Kihagyom', 'A tipped', 'A válaszod: {v}', 'Helyes válasz: {v}', 'Közel', 'Nincs válasz'],
 'tr': ['Doğru Sayı', 'Doğru <span>sayı</span>', 'Bir soru, tahmin edilecek bir sayı. Ne kadar yaklaşırsan o kadar puan.',
        'olabildiğince çok soruyu yanıtlamak için.', 'tam isabetse, +5 yakınsan. Ceza yok.',
        'Tüm soruları bitirdin!', 'Tahmin etmek kolay değil! Doğru cevaplara bak.',
        'Onayla', 'Geç', 'Tahminin', 'Cevabın: {v}', 'Doğru cevap: {v}', 'Yakın', 'Cevap yok'],
 'th': ['ตัวเลขที่ใช่', 'ตัวเลข<span>ที่ใช่</span>', 'หนึ่งคำถาม หนึ่งตัวเลขให้ทาย ยิ่งใกล้ยิ่งได้คะแนน',
        'เพื่อตอบคำถามให้ได้มากที่สุด', 'ถ้าตอบได้เป๊ะ +5 ถ้าใกล้เคียง ไม่มีหักคะแนน',
        'ตอบครบทุกคำถามแล้ว!', 'ประมาณไม่ง่ายเลย ดูคำตอบที่ถูกกัน',
        'ยืนยัน', 'ข้าม', 'ตัวเลขที่คุณทาย', 'คำตอบของคุณ: {v}', 'คำตอบที่ถูก: {v}', 'ใกล้เคียง', 'ไม่ได้ตอบ'],
 'zh-hans': ['猜数字', '猜<span>数字</span>', '一个问题，猜一个数字。越接近，得分越高。', '尽可能多地回答问题。', '猜得几乎正好，+5 猜得接近。不扣分。',
        '所有问题都答完了！', '估算可不容易！看看正确答案。', '确定', '跳过', '你的估计', '你的答案：{v}', '正确答案：{v}', '接近', '未作答'],
 'zh-hant': ['猜數字', '猜<span>數字</span>', '一個問題，猜一個數字。越接近，得分越高。', '盡可能多地回答問題。', '猜得幾乎正好，+5 猜得接近。不扣分。',
        '所有問題都答完了！', '估算可不容易！看看正確答案。', '確定', '跳過', '你的估計', '你的答案：{v}', '正確答案：{v}', '接近', '未作答'],
 'ms': ['Nombor Tepat', 'Nombor <span>tepat</span>', 'Satu soalan, satu nombor untuk diteka. Lebih dekat, lebih banyak mata.',
        'untuk menjawab seberapa banyak soalan.', 'jika tepat, +5 jika hampir. Tiada penalti.',
        'Semua soalan sudah dijawab!', 'Tak mudah menganggar! Lihat jawapan yang betul.',
        'Hantar', 'Langkau', 'Anggaran kamu', 'Jawapan kamu: {v}', 'Jawapan betul: {v}', 'Hampir', 'Tiada jawapan'],
 'ar': ['الرقم الصحيح', 'الرقم <span>الصحيح</span>', 'سؤال واحد ورقم واحد لتخمينه. كلما اقتربت، زادت نقاطك.',
        'للإجابة على أكبر عدد من الأسئلة.', 'إذا أصبت تمامًا، و+5 إذا اقتربت. بلا خصم.',
        'أنهيت كل الأسئلة!', 'التقدير ليس سهلًا! انظر إلى الإجابات الصحيحة.',
        'تأكيد', 'تخطٍّ', 'تقديرك', 'إجابتك: {v}', 'الإجابة الصحيحة: {v}', 'قريب', 'بلا إجابة'],
 'ko': ['정확한 숫자', '정확한 <span>숫자</span>', '질문 하나, 맞힐 숫자 하나. 가까울수록 점수가 올라가요.',
        '최대한 많은 질문에 답하세요.', '거의 정확하면, 가까우면 +5. 감점은 없어요.',
        '모든 질문을 풀었어요!', '어림잡기 쉽지 않죠? 정답을 확인해 보세요.',
        '확인', '건너뛰기', '추정값', '내 답: {v}', '정답: {v}', '근접', '답 없음'],
 'vi': ['Con số chính xác', 'Con số <span>chính xác</span>', 'Một câu hỏi, một con số để đoán. Càng gần càng nhiều điểm.',
        'để trả lời càng nhiều câu hỏi càng tốt.', 'nếu đoán trúng, +5 nếu đoán gần. Không bị trừ điểm.',
        'Bạn đã làm hết các câu hỏi!', 'Ước lượng không dễ đâu! Xem đáp án đúng nhé.',
        'Xác nhận', 'Bỏ qua', 'Ước đoán của bạn', 'Câu trả lời của bạn: {v}', 'Đáp án đúng: {v}', 'Gần đúng', 'Không trả lời'],
 'ja': ['ピタリ数字', 'ピタリ<span>数字</span>', '質問ひとつ、当てる数字ひとつ。近いほど高得点。', 'できるだけ多くの質問に答えよう。',
        'ほぼピタリなら、近ければ+5。減点なし。', '全問クリア！', '見積もるのは意外と難しい！正解を確認しよう。',
        '決定', 'パス', 'あなたの予想', 'あなたの答え：{v}', '正解：{v}', 'おしい', '未回答'],
}

TOL = {
 "fr": "+{p} à {a} près · +{q} à {b} près",
 "en": "+{p} within {a} · +{q} within {b}",
 "es": "+{p} con un margen de {a} · +{q} con {b}",
 "it": "+{p} entro {a} · +{q} entro {b}",
 "de": "+{p} bei höchstens {a} · +{q} bei {b}",
 "nl": "+{p} binnen {a} · +{q} binnen {b}",
 "pt": "+{p} com margem de {a} · +{q} com {b}",
 "pt-br": "+{p} com margem de {a} · +{q} com {b}",
 "ru": "+{p} при точности {a} · +{q} при {b}",
 "pl": "+{p} przy {a} · +{q} przy {b}",
 "ro": "+{p} la {a} · +{q} la {b}",
 "cs": "+{p} do {a} · +{q} do {b}",
 "sk": "+{p} do {a} · +{q} do {b}",
 "hu": "+{p} {a} eltérésig · +{q} {b} eltérésig",
 "tr": "+{p}: {a} içinde · +{q}: {b} içinde",
 "th": "+{p} ถ้าคลาดไม่เกิน {a} · +{q} ถ้าไม่เกิน {b}",
 "zh-hans": "误差 {a} 内 +{p} · {b} 内 +{q}",
 "zh-hant": "誤差 {a} 內 +{p} · {b} 內 +{q}",
 "ms": "+{p} dalam {a} · +{q} dalam {b}",
 "ar": "+{p} بفارق {a} · +{q} بفارق {b}",
 "ko": "{a} 이내 +{p} · {b} 이내 +{q}",
 "vi": "+{p} nếu lệch tối đa {a} · +{q} nếu lệch tối đa {b}",
 "ja": "{a}以内で+{p} · {b}以内で+{q}"
}

# Format séries (proposition de Félix, 10/12/2026) : textes prêts pour le portage sur sa DA.
# serieN = « Série 2 / 5 » ; within = « à 2 ans près » ({n} = chiffre + unité de la marge) ;
# pctN = « 10 % » ; endGood = « 12 / 20 dans le mille ». exactW et closeW = encouragements tirés tour à tour.
SKEYS = ['serieN', 'within', 'pctN', 'nSeries', 'precision', 'perfect', 'sPerfect', 'sOk', 'sNear', 'sKo', 'endGood', 'exactW', 'closeW']
SER = {
 'fr': ['Série {n} / {t}', 'à {n} près', '{n}' + N + '%', '{n} séries', 'Points selon ta précision', 'parfait',
        'Parfait' + N + '!', 'Tout près' + N + '!', 'Pas loin' + N + '!', 'Raté' + N + '!', '{n} / {t} dans le mille',
        ['Exactement' + N + '!', 'Le chiffre exact' + N + '!', 'Dans le mille' + N + '!', 'Impeccable' + N + '!'],
        ['C’était presque ça' + N + '!', 'À un cheveu' + N + '!', 'Presque' + N + '!']],
 'en': ['Round {n} / {t}', 'within {n}', '{n}%', '{n} rounds', 'Points for precision', 'exact',
        'Perfect!', 'So close!', 'Not far!', 'Missed!', '{n} / {t} spot on',
        ['Exactly!', 'The exact number!', 'Bang on!', 'Flawless!'], ['Almost had it!', 'By a whisker!', 'Nearly!']],
 'es': ['Serie {n} / {t}', 'con un margen de {n}', '{n} %', '{n} series', 'Puntos según tu precisión', 'exacto',
        '¡Perfecto!', '¡Muy cerca!', '¡No muy lejos!', '¡Fallaste!', '{n} / {t} en el blanco',
        ['¡Exacto!', '¡La cifra exacta!', '¡En el blanco!', '¡Impecable!'], ['¡Casi!', '¡Por un pelo!', '¡Rozando!']],
 'it': ['Serie {n} / {t}', 'entro {n}', '{n}%', '{n} serie', 'Punti in base alla precisione', 'esatto',
        'Perfetto!', 'Vicinissimo!', 'Non lontano!', 'Mancato!', '{n} / {t} centrati',
        ['Esatto!', 'Il numero esatto!', 'Centro!', 'Impeccabile!'], ['Quasi!', 'Per un pelo!', 'Ci sei quasi!']],
 'de': ['Runde {n} / {t}', 'auf {n} genau', '{n} %', '{n} Runden', 'Punkte je nach Genauigkeit', 'exakt',
        'Perfekt!', 'Ganz nah dran!', 'Nicht weit weg!', 'Daneben!', '{n} / {t} Volltreffer',
        ['Genau!', 'Die exakte Zahl!', 'Volltreffer!', 'Makellos!'], ['Fast!', 'Um Haaresbreite!', 'Knapp daneben!']],
 'nl': ['Ronde {n} / {t}', 'tot op {n} nauwkeurig', '{n}%', '{n} rondes', 'Punten naar precisie', 'exact',
        'Perfect!', 'Heel dichtbij!', 'Niet ver!', 'Mis!', '{n} / {t} in de roos',
        ['Precies!', 'Het exacte getal!', 'In de roos!', 'Foutloos!'], ['Bijna!', 'Op een haar na!', 'Net niet!']],
 'pt': ['Série {n} / {t}', 'com margem de {n}', '{n} %', '{n} séries', 'Pontos conforme a tua precisão', 'exato',
        'Perfeito!', 'Mesmo perto!', 'Não muito longe!', 'Falhaste!', '{n} / {t} em cheio',
        ['Exatamente!', 'O número exato!', 'Em cheio!', 'Impecável!'], ['Quase!', 'Por um triz!', 'Foi por pouco!']],
 'pt-br': ['Série {n} / {t}', 'com margem de {n}', '{n}%', '{n} séries', 'Pontos conforme a sua precisão', 'exato',
        'Perfeito!', 'Bem perto!', 'Não muito longe!', 'Errou!', '{n} / {t} na mosca',
        ['Exatamente!', 'O número exato!', 'Na mosca!', 'Impecável!'], ['Quase!', 'Por um triz!', 'Foi por pouco!']],
 'ru': ['Серия {n} / {t}', 'с точностью до {n}', '{n} %', 'Серий: {n}', 'Очки за точность', 'точно',
        'Идеально!', 'Совсем близко!', 'Недалеко!', 'Мимо!', '{n} / {t} в точку',
        ['Точно!', 'Точное число!', 'В яблочко!', 'Безупречно!'], ['Почти!', 'На волосок!', 'Совсем чуть-чуть!']],
 'pl': ['Seria {n} / {t}', 'z dokładnością do {n}', '{n}%', 'Serie: {n}', 'Punkty za precyzję', 'dokładnie',
        'Idealnie!', 'Bardzo blisko!', 'Niedaleko!', 'Pudło!', '{n} / {t} w dziesiątkę',
        ['Dokładnie!', 'Dokładna liczba!', 'W dziesiątkę!', 'Bezbłędnie!'], ['Prawie!', 'O włos!', 'Niewiele brakowało!']],
 'ro': ['Seria {n} / {t}', 'cu o marjă de {n}', '{n}%', '{n} serii', 'Puncte după precizie', 'exact',
        'Perfect!', 'Foarte aproape!', 'Nu departe!', 'Ratat!', '{n} / {t} la fix',
        ['Exact!', 'Numărul exact!', 'Drept la țintă!', 'Impecabil!'], ['Aproape!', 'La un fir de păr!', 'Cât pe ce!']],
 'cs': ['Série {n} / {t}', 's přesností na {n}', '{n} %', 'Sérií: {n}', 'Body podle přesnosti', 'přesně',
        'Perfektní!', 'Velmi blízko!', 'Nedaleko!', 'Vedle!', '{n} / {t} přesných zásahů',
        ['Přesně!', 'Přesné číslo!', 'Přímý zásah!', 'Bezchybně!'], ['Skoro!', 'O chlup!', 'Málem!']],
 'sk': ['Séria {n} / {t}', 's presnosťou na {n}', '{n} %', 'Sérií: {n}', 'Body podľa presnosti', 'presne',
        'Perfektné!', 'Veľmi blízko!', 'Neďaleko!', 'Vedľa!', '{n} / {t} presných zásahov',
        ['Presne!', 'Presné číslo!', 'Priamy zásah!', 'Bezchybne!'], ['Skoro!', 'O chlp!', 'Takmer!']],
 'hu': ['Sorozat: {n} / {t}', '{n} pontossággal', '{n}%', '{n} sorozat', 'Pontok a pontosság szerint', 'pontos',
        'Tökéletes!', 'Nagyon közel!', 'Nem messze!', 'Mellé!', '{n} / {t} telitalálat',
        ['Pontosan!', 'A pontos szám!', 'Telitalálat!', 'Hibátlan!'], ['Majdnem!', 'Hajszálnyira!', 'Kevés híján!']],
 'tr': ['Seri {n} / {t}', '{n} farkla', '%{n}', '{n} seri', 'Puan hassasiyete göre', 'tam',
        'Mükemmel!', 'Çok yakın!', 'Uzak değil!', 'Iska!', '{n} / {t} tam isabet',
        ['Tam olarak!', 'Tam sayı!', 'Tam isabet!', 'Kusursuz!'], ['Neredeyse!', 'Kıl payı!', 'Az kalsın!']],
 'th': ['ชุดที่ {n} / {t}', 'คลาดไม่เกิน {n}', '{n}%', '{n} ชุด', 'คะแนนตามความแม่นยำ', 'ตรงเป๊ะ',
        'ตรงเป๊ะ!', 'ใกล้มาก!', 'ไม่ไกล!', 'พลาด!', 'แม่น {n} / {t}',
        ['ถูกต้องเป๊ะ!', 'ตัวเลขตรงเป๊ะ!', 'เข้าเป้า!', 'ไร้ที่ติ!'], ['เกือบแล้ว!', 'เฉียดฉิว!', 'อีกนิดเดียว!']],
 'zh-hans': ['第 {n} / {t} 组', '误差 {n} 以内', '{n}%', '{n} 组', '越准分越高', '精准',
        '完美！', '非常接近！', '不远了！', '没猜中！', '命中 {n} / {t}',
        ['完全正确！', '分毫不差！', '正中靶心！', '无可挑剔！'], ['差一点！', '只差一丝！', '就差一点点！']],
 'zh-hant': ['第 {n} / {t} 組', '誤差 {n} 以內', '{n}%', '{n} 組', '越準分越高', '精準',
        '完美！', '非常接近！', '不遠了！', '沒猜中！', '命中 {n} / {t}',
        ['完全正確！', '分毫不差！', '正中紅心！', '無可挑剔！'], ['差一點！', '只差一絲！', '就差一點點！']],
 'ms': ['Siri {n} / {t}', 'dalam lingkungan {n}', '{n}%', '{n} siri', 'Mata ikut ketepatan', 'tepat',
        'Sempurna!', 'Dekat sangat!', 'Tak jauh!', 'Terlepas!', '{n} / {t} tepat',
        ['Tepat sekali!', 'Nombor yang tepat!', 'Kena sasaran!', 'Tiada cela!'], ['Hampir!', 'Nyaris!', 'Sikit lagi!']],
 'ar': ['السلسلة {n} / {t}', 'بفارق {n}', '{n}%', '{n} سلاسل', 'النقاط حسب دقتك', 'تمامًا',
        'ممتاز!', 'قريب جدًا!', 'لست بعيدًا!', 'أخطأت!', '{n} / {t} إصابة دقيقة',
        ['بالضبط!', 'الرقم الصحيح تمامًا!', 'في الصميم!', 'لا غبار عليه!'], ['تقريبًا!', 'بفارق شعرة!', 'كدت تصيب!']],
 'ko': ['{n} / {t} 세트', '오차 {n} 이내', '{n}%', '{n}세트', '정확할수록 고득점', '정확',
        '완벽해요!', '아주 가까워요!', '멀지 않아요!', '아쉬워요!', '{n} / {t} 적중',
        ['정확해요!', '딱 맞췄어요!', '명중!', '흠잡을 데 없어요!'], ['거의 다 왔어요!', '간발의 차!', '조금만 더!']],
 'vi': ['Loạt {n} / {t}', 'lệch tối đa {n}', '{n}%', '{n} loạt', 'Điểm theo độ chính xác', 'chính xác',
        'Hoàn hảo!', 'Rất gần!', 'Không xa!', 'Trượt rồi!', '{n} / {t} trúng đích',
        ['Chính xác!', 'Đúng con số!', 'Trúng phóc!', 'Không chê vào đâu!'], ['Suýt nữa!', 'Chỉ cách một chút!', 'Gần lắm rồi!']],
 'ja': ['シリーズ {n} / {t}', '誤差{n}以内', '{n}%', '{n}シリーズ', '精度に応じてポイント', 'ピタリ',
        'パーフェクト！', 'すごく近い！', '惜しい！', 'はずれ！', '{n} / {t} 的中',
        ['ぴったり！', '正確な数字！', 'ど真ん中！', '完璧！'], ['あと少し！', '紙一重！', 'もうちょっと！']],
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
        d['tol'] = TOL[lg]  # marges affichées sous la question ; {a} et {b} = « ±2 km »
        assert len(SER[lg]) == len(SKEYS), (lg, 'SER')
        d.update(zip(SKEYS, SER[lg]))  # format séries, pour le portage
        T[lg] = d
    assert set(T) == set(vof), set(vof) ^ set(T)
    for lg, d in T.items():
        assert '<span>' in d['title'] and '{v}' in d['yours'] and '{v}' in d['right'], lg
        assert '{n}' in d['within'] and '{n}' in d['pctN'] and '{t}' in d['serieN'] and '{t}' in d['endGood'], lg
        assert len(d['exactW']) == 4 and len(d['closeW']) == 3, lg
        for k, v in d.items():
            for x in (v if isinstance(v, list) else [v]):
                if '—' in x or '–' in x: sys.exit(f'tiret long : {lg} {k}')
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
