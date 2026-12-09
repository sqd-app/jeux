"""Textes propres à Coup d’œil, 23 langues. Les textes communs sont dans assets/sqd-i18n.js.

r2, r3, m2 et m3 reprennent les textes de Vrai ou Fake ; miss et hit ceux de Plus ou Moins.
{v} = valeur.
Pour modifier un texte : le changer ici, puis réinjecter dans la démo :
    python3 tools/i18n_co.py catalogue/coup-d-oeil/index.html
"""
import json, os, re, sys

ICI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ICI)
from i18n_core import load

NEW = ['game', 'title', 'intro', 'r1', 'allSeen', 'm1', 'look', 'good', 'yours']
FROM_VOF = ['r2', 'r3', 'm2', 'm3']
FROM_PM = ['miss', 'hit']
N = ' '

S = {
 'fr': ['Coup d’œil', 'Coup <span>d’œil</span>', 'Une image s’affiche quelques secondes, puis disparaît. Une question tombe. T’as bien regardé' + N + '?', 'pour répondre. Le chrono s’arrête pendant que tu regardes.', 'Plus d’images, t’as tout vu' + N + '!', 'Les détails, c’est traître' + N + '! Regarde le récap.', 'Regarde bien…', 'Bonne réponse' + N + ': {v}', 'Tu as répondu' + N + ': {v}'],
 'en': ['Quick Look', 'Quick <span>Look</span>', 'A picture shows for a few seconds, then vanishes. Then comes a question. Were you watching?', 'to answer. The clock stops while you look.', 'No more pictures, you’ve seen it all!', 'Details are sneaky! Check the recap.', 'Look closely…', 'Right answer: {v}', 'You answered: {v}'],
 'es': ['Golpe de vista', 'Golpe de <span>vista</span>', 'Una imagen aparece unos segundos y desaparece. Luego llega una pregunta. ¿Estabas atento?', 'para responder. El tiempo se detiene mientras miras.', '¡No quedan más imágenes, lo has visto todo!', '¡Los detalles engañan! Mira el resumen.', 'Mira bien…', 'Respuesta correcta: {v}', 'Respondiste: {v}'],
 'it': ['Colpo d’occhio', 'Colpo <span>d’occhio</span>', 'Un’immagine appare per qualche secondo, poi sparisce. Arriva una domanda. Hai guardato bene?', 'per rispondere. Il tempo si ferma mentre guardi.', 'Immagini finite, hai visto tutto!', 'I dettagli ingannano! Guarda il riepilogo.', 'Guarda bene…', 'Risposta giusta: {v}', 'Hai risposto: {v}'],
 'de': ['Auf einen Blick', 'Auf einen <span>Blick</span>', 'Ein Bild erscheint ein paar Sekunden und verschwindet. Dann kommt eine Frage. Hast du genau hingeschaut?', 'zum Antworten. Die Zeit stoppt, während du schaust.', 'Keine Bilder mehr, du hast alles gesehen!', 'Details sind tückisch! Schau dir die Auswertung an.', 'Schau genau hin…', 'Richtige Antwort: {v}', 'Deine Antwort: {v}'],
 'nl': ['In één oogopslag', 'In één <span>oogopslag</span>', 'Een afbeelding verschijnt een paar seconden en verdwijnt. Dan volgt een vraag. Heb je goed gekeken?', 'om te antwoorden. De tijd stopt terwijl je kijkt.', 'Geen afbeeldingen meer, je hebt alles gezien!', 'Details zijn verraderlijk! Bekijk het overzicht.', 'Kijk goed…', 'Juiste antwoord: {v}', 'Jouw antwoord: {v}'],
 'pt': ['Num relance', 'Num <span>relance</span>', 'Uma imagem aparece alguns segundos e desaparece. Depois vem uma pergunta. Estiveste atento?', 'para responder. O tempo para enquanto olhas.', 'Não há mais imagens, viste tudo!', 'Os detalhes enganam! Vê o resumo.', 'Olha bem…', 'Resposta certa: {v}', 'Respondeste: {v}'],
 'pt-br': ['Olhada rápida', 'Olhada <span>rápida</span>', 'Uma imagem aparece por alguns segundos e some. Depois vem uma pergunta. Você prestou atenção?', 'para responder. O tempo para enquanto você olha.', 'Acabaram as imagens, você viu tudo!', 'Os detalhes enganam! Veja o resumo.', 'Olhe bem…', 'Resposta certa: {v}', 'Você respondeu: {v}'],
 'ru': ['Один взгляд', 'Один <span>взгляд</span>', 'Картинка появляется на несколько секунд и исчезает. Потом вопрос. Ты внимательно смотрел?', 'на ответы. Время стоит, пока ты смотришь.', 'Картинки закончились, ты всё увидел!', 'Детали коварны! Посмотри итоги.', 'Смотри внимательно…', 'Правильный ответ: {v}', 'Твой ответ: {v}'],
 'pl': ['Rzut oka', 'Rzut <span>oka</span>', 'Obrazek pojawia się na kilka sekund i znika. Potem pada pytanie. Patrzyłeś uważnie?', 'na odpowiedzi. Czas stoi, kiedy patrzysz.', 'Koniec obrazków, wszystko widziałeś!', 'Szczegóły są podstępne! Zobacz podsumowanie.', 'Patrz uważnie…', 'Dobra odpowiedź: {v}', 'Twoja odpowiedź: {v}'],
 'ro': ['Dintr-o privire', 'Dintr-o <span>privire</span>', 'O imagine apare câteva secunde, apoi dispare. Urmează o întrebare. Ai fost atent?', 'ca să răspunzi. Timpul se oprește cât te uiți.', 'Gata imaginile, ai văzut tot!', 'Detaliile sunt înșelătoare! Vezi rezumatul.', 'Uită-te bine…', 'Răspuns corect: {v}', 'Ai răspuns: {v}'],
 'cs': ['Jeden pohled', 'Jeden <span>pohled</span>', 'Obrázek se na pár vteřin ukáže a zmizí. Pak přijde otázka. Díval ses pořádně?', 'na odpovědi. Čas se zastaví, když se díváš.', 'Obrázky došly, viděl jsi všechno!', 'Detaily jsou zrádné! Podívej se na přehled.', 'Dívej se pořádně…', 'Správná odpověď: {v}', 'Tvoje odpověď: {v}'],
 'sk': ['Jeden pohľad', 'Jeden <span>pohľad</span>', 'Obrázok sa na pár sekúnd ukáže a zmizne. Potom príde otázka. Pozeral si dobre?', 'na odpovede. Čas sa zastaví, keď sa pozeráš.', 'Obrázky sa minuli, videl si všetko!', 'Detaily sú zradné! Pozri sa na prehľad.', 'Pozeraj dobre…', 'Správna odpoveď: {v}', 'Tvoja odpoveď: {v}'],
 'hu': ['Egy pillantás', 'Egy <span>pillantás</span>', 'Egy kép pár másodpercre megjelenik, majd eltűnik. Jön egy kérdés. Jól figyeltél?', 'a válaszokra. Az idő megáll, amíg nézed a képet.', 'Elfogytak a képek, mindent láttál!', 'A részletek csalókák! Nézd meg az összesítőt.', 'Figyelj jól…', 'Helyes válasz: {v}', 'A válaszod: {v}'],
 'tr': ['Bir bakış', 'Bir <span>bakış</span>', 'Bir resim birkaç saniye görünür, sonra kaybolur. Ardından bir soru gelir. İyi baktın mı?', 'cevaplamak için. Sen bakarken süre durur.', 'Resimler bitti, her şeyi gördün!', 'Detaylar sinsidir! Özete bak.', 'İyi bak…', 'Doğru cevap: {v}', 'Senin cevabın: {v}'],
 'th': ['แวบเดียว', 'แวบ<span>เดียว</span>', 'ภาพจะขึ้นมาไม่กี่วินาทีแล้วหายไป จากนั้นมีคำถาม ดูดีแล้วหรือยัง?', 'สำหรับตอบ เวลาจะหยุดตอนที่ดูภาพ', 'ภาพหมดแล้ว ดูครบทุกภาพ!', 'รายละเอียดหลอกตาได้ ดูสรุปกัน', 'ดูดี ๆ นะ…', 'คำตอบที่ถูก: {v}', 'คุณตอบ: {v}'],
 'zh-hans': ['一眼记忆', '一眼<span>记忆</span>', '图片会显示几秒钟然后消失，接着出现一个问题。你看仔细了吗？', '用于答题。看图时计时暂停。', '图片看完了，你全都见过了！', '细节最会骗人！看看总结。', '看仔细……', '正确答案：{v}', '你的答案：{v}'],
 'zh-hant': ['一眼記憶', '一眼<span>記憶</span>', '圖片會顯示幾秒鐘然後消失，接著出現一個問題。你看仔細了嗎？', '用於答題。看圖時計時暫停。', '圖片看完了，你全都見過了！', '細節最會騙人！看看總結。', '看仔細……', '正確答案：{v}', '你的答案：{v}'],
 'ms': ['Sekilas Pandang', 'Sekilas <span>Pandang</span>', 'Gambar muncul beberapa saat, kemudian hilang. Lepas itu soalan. Kamu tengok betul-betul?', 'untuk menjawab. Masa berhenti semasa kamu melihat.', 'Gambar sudah habis, kamu dah tengok semua!', 'Butiran memang licik! Lihat ringkasan.', 'Tengok betul-betul…', 'Jawapan betul: {v}', 'Jawapan kamu: {v}'],
 'ar': ['نظرة سريعة', 'نظرة <span>سريعة</span>', 'تظهر صورة لبضع ثوانٍ ثم تختفي. ثم يأتي سؤال. هل كنت منتبهًا؟', 'للإجابة. يتوقف الوقت أثناء مشاهدة الصورة.', 'انتهت الصور، شاهدت كل شيء!', 'التفاصيل خادعة! انظر إلى الملخص.', 'انظر جيدًا…', 'الإجابة الصحيحة: {v}', 'إجابتك: {v}'],
 'ko': ['한눈에 보기', '한눈에 <span>보기</span>', '그림이 몇 초 동안 나왔다가 사라져요. 그다음 질문이 나와요. 잘 봤나요?', '동안 답하세요. 그림을 보는 동안에는 시간이 멈춰요.', '그림을 모두 봤어요!', '디테일은 은근히 까다롭죠? 요약을 확인해 보세요.', '잘 보세요…', '정답: {v}', '내 답: {v}'],
 'vi': ['Liếc mắt', 'Liếc <span>mắt</span>', 'Một bức hình hiện ra vài giây rồi biến mất. Sau đó là câu hỏi. Bạn đã nhìn kỹ chưa?', 'để trả lời. Thời gian dừng lại khi bạn xem hình.', 'Hết hình rồi, bạn đã xem hết!', 'Chi tiết dễ đánh lừa lắm! Xem phần tổng kết.', 'Nhìn kỹ nhé…', 'Đáp án đúng: {v}', 'Bạn trả lời: {v}'],
 'ja': ['ひと目チェック', 'ひと目<span>チェック</span>', '画像が数秒だけ表示されて消えます。そのあと質問。ちゃんと見てた？', 'で答えよう。画像を見ている間はタイマーが止まるよ。', '画像は全部見たよ！', '細かいところは手強い！まとめを確認しよう。', 'よく見て…', '正解：{v}', 'あなたの答え：{v}'],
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
        for k in ('good', 'yours'): assert '{v}' in d[k], (lg, k)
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
