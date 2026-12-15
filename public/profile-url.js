"use strict";
// Profiladresse bereinigen (A-021 neu): keine Suchmaschine, nur Eingabehilfe. Der Server prüft die Adresse erneut.
(function (root) {
  var MSG = {
    leer: "Bitte die Adresse deines LinkedIn-Profils einfügen.",
    kurzlink: "Das ist ein Kurzlink. Öffne ihn im Browser und kopiere die Adresse aus der Adresszeile. Sie beginnt mit linkedin.com/in/.",
    firma: "Das ist eine Firmenseite. Gebraucht wird dein persönliches Profil. Die Adresse beginnt mit linkedin.com/in/.",
    "eigenes-profil-offen": "Das ist noch keine feste Adresse. Öffne dein Profil, bis oben in der Adresszeile dein Name steht, und kopiere sie dann.",
    "kein-profil": "Das sieht nicht nach einer LinkedIn-Profiladresse aus. Sie beginnt mit linkedin.com/in/."
  };
  var SLUG = /^[A-Za-z0-9\-_%]{2,100}$/;
  var PROFILE = /(?:^|[\s"'(<])(?:https?:\/\/)?(?:[a-z]{2,3}\.|www\.)?linkedin\.com\/in\/([^\s\/?#"'<>)]+)/i;

  function fail(reason) { return { ok: false, reason: reason, message: MSG[reason] }; }

  function normalize(input) {
    var text = typeof input === "string" ? input.trim() : "";
    if (!text) return fail("leer");
    if (/(?:^|[\s"'(<])(?:https?:\/\/)?lnkd\.in\//i.test(text)) return fail("kurzlink");
    var m = text.match(PROFILE);
    if (!m) return fail(/(?:^|[\s"'(<])(?:https?:\/\/)?(?:[a-z]{2,3}\.|www\.)?linkedin\.com\/company\//i.test(text) ? "firma" : "kein-profil");
    var slug = m[1].replace(/[^\x00-\x7f]/g, function (c) { return encodeURIComponent(c); });
    if (slug.toLowerCase() === "me") return fail("eigenes-profil-offen");
    if (!SLUG.test(slug)) return fail("kein-profil");
    return { ok: true, url: "https://www.linkedin.com/in/" + slug + "/" };
  }

  var api = { normalize: normalize };
  if (typeof module !== "undefined" && module.exports) module.exports = api;
  else root.ProfileUrl = api;
})(typeof self !== "undefined" ? self : this);
