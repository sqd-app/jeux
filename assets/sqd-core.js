/* Socle commun des mini-jeux SquadEasy.
   Gère tout ce qui est identique d'un jeu à l'autre : langue du téléphone (23 langues, anglais sinon),
   couleurs client, dates d'ouverture, accueil et règles, formulaire, une seule partie qui compte par email,
   chrono, score, récap de fin, mode fun et envoi du score au collecteur.

   Une page de jeu contient : un bloc <script id="cfg"> (config de l'opé), un bloc <script id="i18n">
   (textes propres au jeu, 23 langues), un en-tête .top, une section #s-play (la zone de jeu), puis
   charge sqd-i18n.js et sqd-core.js et appelle SQD.boot({...}).

   SQD.boot({
     slug: 'swipe-express',          // envoyé au collecteur avec le score
     start(G) {...},                 // lance une partie (G.fun = true en mode fun)
     keys(e, G) {...},               // optionnel : clavier pendant la partie
     rules: [...],                   // optionnel : les 3 lignes de règles (badge + clé de texte)
     homeExtra(t) {...}              // optionnel : HTML ajouté sous les règles de l'accueil (ex. un exemple), refait à chaque langue
     storeKey: 'vof'                 // optionnel : préfixe de la mémoire « déjà joué » du téléphone (défaut : slug)
   })
*/
(function(){
'use strict';
const $=id=>document.getElementById(id);
const LOCALE={'pt-br':'pt-BR','zh-hans':'zh-Hans','zh-hant':'zh-Hant'};
const shuffle=a=>{for(let j=a.length-1;j>0;j--){const r=Math.floor(Math.random()*(j+1));[a[j],a[r]]=[a[r],a[j]]}return a};

function boot(spec){
  const C=JSON.parse($('cfg').textContent);
  const GT=JSON.parse(($('i18n')||{}).textContent||'{}');
  const BASE=window.SQD_I18N||{};
  const PPG=Number(C.pointsPerGood)||10;
  const DUR=Math.max(30,Math.min(300,Number(C.duration)||spec.duration||60));

  /* langue : celle du téléphone si elle est traduite, sinon anglais */
  function detect(){
    const list=(navigator.languages&&navigator.languages.length)?navigator.languages:[navigator.language||'en'];
    for(const raw of list){
      const tag=String(raw||'').toLowerCase(),p=tag.split(/[-_]/)[0];
      if(p==='zh')return /hant|-tw|-hk|-mo|_tw|_hk|_mo/.test(tag)?'zh-hant':'zh-hans';
      if(p==='pt')return /-br|_br/.test(tag)?'pt-br':'pt';
      if(BASE[p])return p;
    }
    return 'en';
  }
  const L=detect();
  /* en arabe, les nombres et « +10 pts » sont isolés pour rester lisibles de gauche à droite */
  const iso=s=>L==='ar'?s.replace(/[+]?\d+(?:\s?\/\s?\d+)?(?:\s?pts)?/g,m=>'⁦'+m+'⁩'):s;
  const t=(k,v)=>{
    let s=(GT[L]&&GT[L][k])??(BASE[L]&&BASE[L][k])??(GT.en&&GT.en[k])??(BASE.en&&BASE.en[k])??k;
    if(v)for(const x in v)s=s.split('{'+x+'}').join(v[x]);
    return v?iso(s):s;
  };
  /* contenu : langue du joueur si le contenu est traduit, sinon anglais (puis français en dernier recours) */
  const CL=[L,L==='pt-br'?'pt':L==='pt'?'pt-br':'','en','fr'].filter(Boolean);
  const pick=o=>{if(o==null)return'';if(typeof o==='string')return o;for(const k of CL)if(o[k]!=null&&o[k]!=='')return o[k];for(const k in o)return o[k];return''};
  /* un élément de contenu porte un tableau par langue : {"fr":["texte","explication"],"en":[...]} */
  const txt=(it,i)=>{for(const k of CL)if(Array.isArray(it[k])&&it[k][0])return it[k][i]||'';for(const k in it)if(Array.isArray(it[k]))return it[k][i]||'';return''};

  /* couleurs client : texte noir ou blanc selon la luminosité */
  function ink(hex){const m=/^#?([0-9a-f]{6})$/i.exec(hex||'');if(!m)return'#000';const n=parseInt(m[1],16),r=(n>>16)/255,g=(n>>8&255)/255,b=(n&255)/255;const f=c=>c<=.03928?c/12.92:((c+.055)/1.055)**2.4;return(.2126*f(r)+.7152*f(g)+.0722*f(b))>.35?'#000':'#fff'}
  const root=document.documentElement.style;
  if(C.colors){if(C.colors.primary){root.setProperty('--c1',C.colors.primary);root.setProperty('--t1',ink(C.colors.primary))}if(C.colors.secondary){root.setProperty('--c2',C.colors.secondary);root.setProperty('--t2',ink(C.colors.secondary))}}

  /* écrans communs, montés autour de la zone de jeu #s-play */
  const play=$('s-play'),wrap=play.parentNode;
  const rules=spec.rules||[{b:()=>DUR+' s',k:'r1'},{b:()=>'+'+PPG,k:'r2'},{b:()=>'1',k:'r3'}];
  play.insertAdjacentHTML('beforebegin',
    '<div class="funbar" data-t="funTag"></div>'+
    '<section id="s-home" hidden><div class="hero"><h1 id="homeTitle"></h1><p id="homeIntro" dir="auto"></p></div>'+
    '<ul class="rules">'+rules.map((r,i)=>'<li><b id="rule'+i+'" dir="ltr"></b><span data-t="'+r.k+'"></span></li>').join('')+'</ul>'+
    (spec.homeExtra?'<div id="homeExtra"></div>':'')+
    '<form id="form" novalidate><div class="err" id="formErr" hidden></div>'+
    '<label for="email" data-t="email"></label><input id="email" type="email" autocomplete="email" inputmode="email" maxlength="120" required>'+
    '<div class="duo2"><div><label for="fn" data-t="first"></label><input id="fn" autocomplete="given-name" maxlength="60" required></div>'+
    '<div><label for="ln" data-t="last"></label><input id="ln" autocomplete="family-name" maxlength="60" required></div></div>'+
    '<p class="note" data-t="privacy"></p><button class="btn go" id="goBtn" type="submit" data-t="go"></button></form></section>');
  if(spec.hud!==false)play.insertAdjacentHTML('afterbegin',
    '<div class="hud"><div><small data-t="timer"></small><span class="n" id="time"></span></div>'+
    '<div class="mid" id="count" dir="ltr"></div><div class="end"><small data-t="score"></small><span class="n" id="pts">0</span></div></div>'+
    '<div class="bar" id="bar"><i id="barFill"></i></div>');
  play.insertAdjacentHTML('afterend',
    '<section id="s-end" hidden><div class="score"><div id="endTitle" style="font-weight:700"></div>'+
    '<div class="big" id="final" dir="ltr"></div><p id="sum"></p><p id="mood"></p><span class="team" id="team"></span></div>'+
    '<p class="save" id="save" hidden></p><div id="recap"></div><button class="btn alt" id="againBtn" data-t="again"></button></section>'+
    '<section id="s-msg" hidden><div class="msg"><h1 id="msgTitle"></h1><p id="msgTxt"></p></div>'+
    '<button class="btn go" id="funBtn" data-t="funGo" style="margin-top:22px" hidden></button></section>');
  const SECT=['home','play','end','msg'];
  function show(k){for(const s of SECT)$('s-'+s).hidden=s!==k;window.scrollTo(0,0)}

  function paint(){
    const h=document.documentElement;h.lang=LOCALE[L]||L;h.dir=L==='ar'?'rtl':'ltr';document.title=t('game');
    for(const el of document.querySelectorAll('[data-t]'))el.textContent=t(el.dataset.t);
    $('homeTitle').innerHTML=t('title');
    $('homeIntro').textContent=pick(C.theme)||t('intro');
    rules.forEach((r,i)=>{$('rule'+i).textContent=typeof r.b==='function'?r.b():r.b});
    if(spec.homeExtra)$('homeExtra').innerHTML=spec.homeExtra(t);
  }
  const fmtDate=d=>{try{return new Date(d+'T00:00:00').toLocaleDateString(LOCALE[L]||L,{day:'numeric',month:'long',year:'numeric'})}catch(e){return d}};
  function msg(title,body,fun){$('msgTitle').textContent=title;$('msgTxt').textContent=body;$('funBtn').hidden=!fun;show('msg')}
  const closedMsg=()=>msg(t('closed'),C.closes?t('closedTxt',{d:fmtDate(C.closes)}):t('closedNo'));
  function today(){const d=new Date();return d.getFullYear()+'-'+String(d.getMonth()+1).padStart(2,'0')+'-'+String(d.getDate()).padStart(2,'0')}
  function gate(){
    if(C.opens&&today()<C.opens){msg(t('soon'),t('soonTxt',{d:fmtDate(C.opens)}));return false}
    if(C.closes&&today()>C.closes){closedMsg();return false}
    return true;
  }

  /* une seule partie qui compte par email : mémoire du téléphone + vérification par le collecteur */
  const P={email:'',fn:'',ln:''};
  const key=()=>'sqd-'+(spec.storeKey||spec.slug)+':'+C.op+':'+P.email;
  const store={get(k){try{return localStorage.getItem(k)}catch(e){return null}},set(k,v){try{localStorage.setItem(k,v)}catch(e){}}};
  const already=()=>msg(t('already'),t('alreadyTxt'),true);
  $('form').addEventListener('submit',async e=>{
    e.preventDefault();
    const em=$('email').value.trim().toLowerCase(),fn=$('fn').value.trim(),ln=$('ln').value.trim();
    const err=$('formErr');err.hidden=true;
    if(!/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(em)){err.textContent=t('errEmail');err.hidden=false;$('email').focus();return}
    if(!fn||!ln){err.textContent=t('errName');err.hidden=false;(fn?$('ln'):$('fn')).focus();return}
    P.email=em;P.fn=fn;P.ln=ln;
    if(C.endpoint){
      if(store.get(key())){already();return}
      const b=$('goBtn');b.disabled=true;b.textContent=t('checking');
      try{
        const ctl=new AbortController();const to=setTimeout(()=>ctl.abort(),6000);
        const r=await fetch(C.endpoint+'?check=1&op='+encodeURIComponent(C.op)+'&email='+encodeURIComponent(em),{signal:ctl.signal});
        clearTimeout(to);const j=await r.json();
        if(j&&j.played){store.set(key(),'1');already();return}
        if(j&&j.err==='closed'){closedMsg();return}
      }catch(x){/* réseau lent : on laisse jouer, le collecteur ignore un éventuel doublon */}
      finally{b.disabled=false;b.textContent=t('go')}
    }
    run(false);
  });

  /* chrono : ne s'arrête que si le jeu le met en pause */
  const LEN=DUR*1000;
  let left=LEN,last=0,running=false,raf=0,onEnd=null;
  function draw(){
    if(!$('time'))return;
    $('time').textContent=Math.ceil(left/1000);
    $('barFill').style.transform='scaleX('+(left/LEN)+')';
    $('bar').classList.toggle('low',left<10000);
  }
  function tick(){
    cancelAnimationFrame(raf);
    raf=requestAnimationFrame(now=>{
      if(!running)return;
      left-=now-last;last=now;
      if(left<=0){left=0;running=false;draw();if(onEnd)onEnd();return}
      draw();tick();
    });
  }
  const timer={
    start(cb){onEnd=cb;left=LEN;running=true;last=performance.now();draw();tick()},
    pause(){running=false;cancelAnimationFrame(raf)},
    resume(){if(left>0&&!running&&!G.ended){running=true;last=performance.now();tick()}},
    stop(){running=false;cancelAnimationFrame(raf)},
    /* pénalité de temps (ex. piège touché) : retire des millisecondes au chrono, jamais de points */
    penalty(ms){if(!running)return;left=Math.max(0,left-ms);draw();if(left<=0){running=false;if(onEnd)onEnd()}},
    get left(){return left},
    get length(){return LEN}
  };

  /* partie en cours */
  let t0=0;
  const G={C,L,t,txt,pick,shuffle,$,timer,PPG,DUR,fun:false,ended:false,score:0,good:0,seen:0,log:[],
    count(i,n){if($('count'))$('count').textContent=i+' / '+n},
    /* une réussite : +10 (ou le barème de l'opé), animation, et une ligne dans le détail envoyé au collecteur */
    hit(entry,pts){
      const p=pts==null?PPG:pts;
      G.good++;G.seen++;if(entry!=null)G.log.push(entry+'+');
      if(!G.fun){G.score+=p;$('pts').textContent=G.score;if(p>0)plus(p)}else $('pts').textContent=G.good;
    },
    miss(entry){G.seen++;if(entry!=null)G.log.push(entry+'-')},
    finish
  };
  function plus(p){
    const b=$('pts').getBoundingClientRect(),s=document.createElement('span');
    s.className='plus';s.dir='ltr';s.textContent='+'+p;s.style.left=(b.left+window.scrollX-8)+'px';s.style.top=(b.top+window.scrollY+34)+'px';
    document.body.append(s);setTimeout(()=>s.remove(),520);
  }
  function run(fun){
    G.fun=fun;G.ended=false;G.score=0;G.good=0;G.seen=0;G.log=[];t0=Date.now();
    document.body.classList.toggle('fun',fun);
    if($('pts'))$('pts').textContent='0';
    left=LEN;draw();show('play');
    spec.start(G);
  }

  /* récap de fin : des groupes [{cls:'ko'|'ok', title, items:[{q, sub, win, chip, pts, label, cls}]}] */
  function li(r){
    const el=document.createElement('li'),h=document.createElement('div'),b=document.createElement('b'),chip=document.createElement('span');
    h.className='h';b.textContent=r.q;b.dir='auto';
    chip.className='res '+(r.win?'ok':'ko');chip.textContent=r.chip||((r.win?'✓ ':'✗ ')+(r.win?t('ok'):t('ko')));
    /* jeux à points variables : on affiche les points gagnés devant l'étiquette (« +5 · Pas loin ») */
    if(r.pts!=null&&!G.fun){chip.textContent='';const b=document.createElement('bdi');b.dir='ltr';b.textContent=r.pts>0?'+'+r.pts:'0';chip.append(b,' · '+(r.label||(r.win?t('ok'):t('ko'))))}
    if(r.cls)chip.classList.add(r.cls);
    h.append(b,chip);el.append(h);
    if(r.sub){const p=document.createElement('p');p.dir='auto';if(r.subHtml)p.innerHTML=r.sub;else p.textContent=r.sub;el.append(p)}
    return el;
  }
  function finish(why,groups,extra){
    if(G.ended)return;
    G.ended=true;timer.stop();
    document.querySelectorAll('.plus').forEach(e=>e.remove());
    $('endTitle').textContent=G.fun?t('funEnd'):why==='all'?t('allSeen'):why==='time'?t('timeUp'):t(why);
    $('final').textContent=G.fun?G.good+' / '+G.seen:t('pts',{s:G.score});
    $('sum').textContent=t('sum',{g:G.good,n:G.seen});$('sum').hidden=G.fun;
    const r=G.seen?G.good/G.seen:0;
    $('mood').textContent=G.fun?t('funNote'):!G.seen?t('m0'):r>=.85?t('m3'):r>=.6?t('m2'):t('m1');
    $('team').textContent=t('team',{s:G.score});$('team').hidden=G.fun||!G.score;
    const box=$('recap');box.replaceChildren();
    for(const g of groups||[]){
      if(!g.items.length)continue;
      const d=document.createElement('div'),h=document.createElement('h2'),ul=document.createElement('ul');
      d.className='recap '+(g.cls||'');h.textContent=g.title;ul.append(...g.items.map(li));d.append(h,ul);box.append(d);
    }
    show('end');
    if(G.fun)$('save').hidden=true;else send(extra||{});
  }

  /* envoi du score (partie qui compte uniquement) */
  async function send(extra){
    const s=$('save');s.hidden=false;
    if(!C.endpoint){s.textContent=t('demo');return}
    s.textContent=t('saving');
    const body=Object.assign({op:C.op,game:spec.slug,email:P.email,prenom:P.fn,nom:P.ln,lang:L,score:G.score,good:G.good,seen:G.seen,
      duration:Math.round((Date.now()-t0)/1000),detail:G.log.join(' ')},extra);
    try{
      const r=await fetch(C.endpoint,{method:'POST',headers:{'Content-Type':'text/plain;charset=utf-8'},body:JSON.stringify(body)});
      const j=await r.json();
      if(!j.ok){if(j.err==='closed'){s.textContent=C.closes?t('closedTxt',{d:fmtDate(C.closes)}):t('closedNo');return}throw new Error(j.err||'ko')}
      store.set(key(),'1');
      s.textContent=j.duplicate?t('dup'):t('saved');
    }catch(x){
      s.textContent=t('saveFail');
      const b=document.createElement('button');b.textContent=t('retry');b.addEventListener('click',()=>send(extra));s.append(b);
    }
  }

  $('againBtn').addEventListener('click',()=>run(true));
  $('funBtn').addEventListener('click',()=>run(true));
  if(spec.keys)document.addEventListener('keydown',e=>{if(!$('s-play').hidden&&!G.ended)spec.keys(e,G)});
  paint();
  if(gate())show('home');
  return G;
}
window.SQD={boot,shuffle};
})();
