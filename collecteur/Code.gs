/**
 * Collecteur des scores des mini-jeux SquadEasy.
 * Script rattaché au Google Sheet « Registre mini-jeux ».
 *
 * Le jeu envoie son score ici. Le script :
 *  1. retrouve l'opé dans l'onglet « Opés » du registre (code opé → Sheet de programmation du client) ;
 *  2. refuse les opés inconnues, inactives ou hors dates ;
 *  3. écrit une ligne dans l'onglet « Résultats » du Sheet de programmation du client,
 *     juste sous la dernière ligne remplie (les cases « Points crédités » ne comptent pas) ;
 *  4. une seule partie par email et par opé : si l'email a déjà joué, rien n'est écrit.
 *
 * Il n'écrit QUE dans les Sheets listés dans le registre.
 * Il ne touche jamais à la colonne L « Points crédités » (cochée par le CSM).
 */
 
const REGISTRE = 'Opés';
const RESULTATS = 'Résultats';
 
function doPost(e) {
  const lock = LockService.getScriptLock();
  try {
    const d = JSON.parse(e.postData.contents);
    const op = trouverOpe_(d.op);
    if (!op) return json_({ ok: false, err: 'op' });
    if (!ouverte_(op)) return json_({ ok: false, err: 'closed' });
 
    const email = String(d.email || '').trim().toLowerCase();
    if (!/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(email)) return json_({ ok: false, err: 'email' });
 
    lock.waitLock(25000);
    const sh = SpreadsheetApp.openById(op.sheetId).getSheetByName(RESULTATS);
    if (!sh) return json_({ ok: false, err: 'sheet' });
    const etat = lireResultats_(sh, op.code, email);
    if (etat.dejaJoue) return json_({ ok: true, duplicate: true, recorded: false });
    const r = etat.ligneLibre;
    if (r > sh.getMaxRows()) sh.insertRowsAfter(sh.getMaxRows(), r - sh.getMaxRows());
    // Colonnes A à J (Date → Durée). K « Déjà joué » et L « Points crédités » : on n'y touche pas.
    sh.getRange(r, 1, 1, 10).setValues([[
      new Date(), op.code, email, propre_(d.prenom), propre_(d.nom), propre_(d.lang),
      nombre_(d.score), nombre_(d.good), nombre_(d.seen), nombre_(d.duration)
    ]]);
    sh.getRange(r, 13).setValue(propre_(d.detail)); // M « Détail »
    return json_({ ok: true, duplicate: false, recorded: true });
  } catch (err) {
    return json_({ ok: false, err: String(err) });
  } finally {
    try { lock.releaseLock(); } catch (_) {}
  }
}
 
/** Vérification avant de jouer : ?check=1&op=CODE&email=... */
function doGet(e) {
  const p = e.parameter || {};
  if (p.check !== '1') return json_({ ok: true, service: 'mini-jeux SquadEasy' });
  const op = trouverOpe_(p.op);
  if (!op) return json_({ ok: false, err: 'op' });
  if (!ouverte_(op)) return json_({ ok: false, err: 'closed' });
  const sh = SpreadsheetApp.openById(op.sheetId).getSheetByName(RESULTATS);
  const email = String(p.email || '').trim().toLowerCase();
  return json_({ ok: true, played: !!sh && lireResultats_(sh, op.code, email).dejaJoue });
}
 
/* ---------- outils ---------- */
 
function trouverOpe_(code) {
  code = String(code || '').trim();
  if (!code) return null;
  const rows = SpreadsheetApp.getActive().getSheetByName(REGISTRE).getDataRange().getValues();
  for (let r = 1; r < rows.length; r++) {
    const [c, client, jeu, sheetUrl, debut, fin, actif, rejouable] = rows[r];
    if (String(c).trim() === code) {
      const id = (String(sheetUrl).match(/[-\w]{25,}/) || [])[0];
      if (!id) return null;
      return {
        code: code, sheetId: id, debut: debut, fin: fin,
        actif: String(actif).trim().toUpperCase() === 'OUI'
        // colonne « Rejouable » ignorée : une seule partie par email et par opé, toujours
      };
    }
  }
  return null;
}
 
function ouverte_(op) {
  if (!op.actif) return false;
  const tz = Session.getScriptTimeZone();
  const today = Utilities.formatDate(new Date(), tz, 'yyyy-MM-dd');
  const j = v => v instanceof Date ? Utilities.formatDate(v, tz, 'yyyy-MM-dd') : String(v || '').trim();
  if (j(op.debut) && today < j(op.debut)) return false;
  if (j(op.fin) && today > j(op.fin)) return false;
  return true;
}
 
/**
 * Lit les colonnes B (Code opé) et C (Email) de Résultats.
 * Renvoie si l'email a déjà joué cette opé, et la première ligne libre
 * (juste sous la dernière ligne qui a un code opé, quelle que soit la colonne L).
 */
function lireResultats_(sh, code, email) {
  const n = sh.getLastRow();
  let dernier = 1, dejaJoue = false;
  if (n >= 2) {
    const v = sh.getRange(2, 2, n - 1, 2).getValues();
    for (let i = 0; i < v.length; i++) {
      if (String(v[i][0]).trim() === '') continue;
      dernier = i + 2;
      if (String(v[i][0]) === code && String(v[i][1]).trim().toLowerCase() === email) dejaJoue = true;
    }
  }
  return { dejaJoue: dejaJoue, ligneLibre: dernier + 1 };
}
 
/* Empêche les formules (=, +, -, @) d'être interprétées dans le Sheet */
function propre_(v) {
  let s = String(v == null ? '' : v).slice(0, 500).trim();
  if (/^[=+\-@]/.test(s)) s = "'" + s;
  return s;
}
function nombre_(v) { const n = Number(v); return isFinite(n) ? n : ''; }
function json_(o) {
  return ContentService.createTextOutput(JSON.stringify(o)).setMimeType(ContentService.MimeType.JSON);
}
 
