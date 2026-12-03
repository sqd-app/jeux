/**
 * Collecteur des scores des mini-jeux SquadEasy.
 * Script rattaché au Google Sheet « Registre mini-jeux ».
 *
 * Le jeu envoie son score ici. Le script :
 *  1. retrouve l'opé dans l'onglet « Opés » du registre (code opé → Sheet de programmation du client) ;
 *  2. refuse les opés inconnues, inactives ou hors dates ;
 *  3. écrit une ligne dans l'onglet « Résultats » du Sheet de programmation du client,
 *     sous la dernière ligne remplie en colonne « Code opé », sans toucher à « Points crédités » ;
 *  4. signale les doublons (même email, même opé).
 *
 * Il n'écrit QUE dans les Sheets listés dans le registre.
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
    const doublon = dejaJoue_(sh, op.code, email);
    // On écrit juste sous la dernière ligne remplie en colonne « Code opé » (B),
    // pas en bas de la feuille : les cases « Points crédités » (L) sont pré-remplies.
    const ligne = derniereLigne_(sh) + 1;
    sh.getRange(ligne, 1, 1, 11).setValues([[
      new Date(), op.code, email, propre_(d.prenom), propre_(d.nom), propre_(d.lang),
      nombre_(d.score), nombre_(d.good), nombre_(d.seen), nombre_(d.duration),
      doublon ? 'OUI' : ''
    ]]);
    // Colonne L « Points crédités » : on n'y touche pas (gérée par le CSM).
    sh.getRange(ligne, 13).setValue(propre_(d.detail));
    return json_({ ok: true, duplicate: doublon });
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
  if (op.rejouable) return json_({ ok: true, played: false });
  const sh = SpreadsheetApp.openById(op.sheetId).getSheetByName(RESULTATS);
  const email = String(p.email || '').trim().toLowerCase();
  return json_({ ok: true, played: !!sh && dejaJoue_(sh, op.code, email) });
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
        actif: String(actif).trim().toUpperCase() === 'OUI',
        rejouable: String(rejouable).trim().toUpperCase() === 'OUI'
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

/* Dernière ligne remplie en colonne B « Code opé » (1 = seulement l'en-tête). */
function derniereLigne_(sh) {
  const max = sh.getMaxRows();
  if (max < 2) return 1;
  const v = sh.getRange(2, 2, max - 1, 1).getValues();
  for (let i = v.length - 1; i >= 0; i--) {
    if (String(v[i][0]).trim() !== '') return i + 2;
  }
  return 1;
}

function dejaJoue_(sh, code, email) {
  const n = derniereLigne_(sh);
  if (n < 2) return false;
  const v = sh.getRange(2, 2, n - 1, 2).getValues(); // colonnes Code opé + Email
  return v.some(r => String(r[0]) === code && String(r[1]).toLowerCase() === email);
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
