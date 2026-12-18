/* ETA Atlas — "travel without an ETA" rescue picker (slot 35, 18 Dec 2026).
   Pure logic exported for node tests; browser wiring guarded. Runs locally. */
(function () {
  "use strict";
  function verdict(sys, stage) {
    if (!sys) return null;
    if (!sys.live) {
      return {
        headline: "Nothing to apply for — " + sys.name + " is not in operation.",
        steps: [
          "Travel as you do today; no application exists and no fee is payable.",
          "Anyone charging you for " + sys.name + " today is not official — test their site in our scam checker.",
          "Watch the official address (" + sys.official_label + ") and our dated change log for the real start date."
        ]
      };
    }
    var apply = "Apply now only on the official address: " + sys.official +
      " (official fee " + sys.fee + "). Official processing guidance: " + sys.processing + ".";
    if (stage === "not-applied") return {
      headline: "Apply today — without approval the airline must refuse boarding.",
      steps: [apply,
        "Travel on the same passport you apply with; the approval is linked to that number.",
        "If your flight leaves before the full official processing window, rebook rather than gamble at check-in — a pending application does not board you."]
    };
    if (stage === "airport") return {
      headline: "Check-in cannot override the system. Your job now is the next flight, not this one.",
      steps: [apply,
        "Ask the airline about rebooking once approved; denied boarding for missing documents is normally the passenger's cost, so fare rules decide.",
        "Do not pay any 'express' site at the airport — it cannot decide faster than the government, it only adds its fee."]
    };
    if (stage === "transit") return {
      headline: "It depends on border control, not on how short the connection is.",
      steps: [
        "Staying airside (bags checked through, no passport desk) usually needs no authorisation — the UK works this way today.",
        "Collecting bags, separate tickets, changing airports, a domestic onward leg or leaving the airport means you cross border control and need the authorisation before you fly.",
        apply]
    };
    return { /* refused / pending */
      headline: "Pending does not board you; refused means the visa route.",
      steps: [
        "If still pending, wait for the decision and move your flight if it will not land in time — do not submit a duplicate unless the official site tells you to.",
        "If refused, you need the regular visa for that country" + (sys.visa_url ? " (start at " + sys.visa_url + ")" : "") + ", which takes weeks. Do not book non-refundable travel first.",
        "A refusal by one system does not cancel authorisations you hold for other countries — each system is separate."]
    };
  }
  function checklist(sys, stage) {
    var v = verdict(sys, stage);
    if (!v) return "";
    return "ETA Atlas rescue checklist — " + sys.name + " (" + sys.dest + ")\n" +
      v.headline + "\n" + v.steps.map(function (s, i) { return (i + 1) + ". " + s; }).join("\n") +
      "\nGeneral information only, not immigration advice. Confirm on the official site.";
  }
  if (typeof module !== "undefined" && module.exports) {
    module.exports = { verdict: verdict, checklist: checklist };
  }
  if (typeof document === "undefined") return;
  var data = window.WITHOUT_ETA_DATA || [];
  var selSys = document.getElementById("wo-system");
  var selStage = document.getElementById("wo-stage");
  var out = document.getElementById("wo-result");
  var btn = document.getElementById("wo-copy");
  var copied = document.getElementById("wo-copied");
  if (!selSys || !selStage || !out) return;
  function current() {
    for (var i = 0; i < data.length; i++) if (data[i].slug === selSys.value) return data[i];
    return data[0];
  }
  function render() {
    var v = verdict(current(), selStage.value);
    out.innerHTML = "";
    var h = document.createElement("p");
    h.innerHTML = "<strong></strong>";
    h.firstChild.textContent = v.headline;
    out.appendChild(h);
    var ol = document.createElement("ol");
    v.steps.forEach(function (s) {
      var li = document.createElement("li");
      li.textContent = s;
      ol.appendChild(li);
    });
    out.appendChild(ol);
    if (copied) copied.textContent = "";
  }
  selSys.addEventListener("change", render);
  selStage.addEventListener("change", render);
  if (btn) btn.addEventListener("click", function () {
    var text = checklist(current(), selStage.value);
    function done() { if (copied) copied.textContent = "Copied — exactly the steps shown above."; }
    if (navigator.clipboard && navigator.clipboard.writeText) {
      navigator.clipboard.writeText(text).then(done, done);
    } else { done(); }
  });
  render();
})();
