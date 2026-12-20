/* Shared Zero-Redundancy Data Cache */
(function () {
  const c = { dhatu: null, avyaya: null, grammar: null };
  window.SastrasvamCache = {
    getDhatus() {
      if (!c.dhatu) c.dhatu = fetch("/data/dhatus.json").then((r) => (r.ok ? r.json() : [])).catch(() => []);
      return c.dhatu;
    },
    getAvyayas() {
      if (!c.avyaya) c.avyaya = fetch("/data/avyayas.json").then((r) => (r.ok ? r.json() : [])).catch(() => []);
      return c.avyaya;
    },
    getGrammar() {
      if (!c.grammar) c.grammar = fetch("/data/grammar_modules.json").then((r) => (r.ok ? r.json() : null)).catch(() => null);
      return c.grammar;
    }
  };
})();
