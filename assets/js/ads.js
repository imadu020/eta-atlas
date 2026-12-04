/* ETA Atlas — ad loader. Adsterra wired 4 Dec 2026 (site 6251349).
   page-top = 728x90 banner · page-bottom = 300x250 banner + Native banner
   (below content). Empty slots remove themselves — nothing shows. */
window.ADS_CONFIG = {
  slots: {
    "page-top": "<script>atOptions={'key':'81e09f659a64fb7dacfd7c4f088cc9ff','format':'iframe','height':90,'width':728,'params':{}};</script><script data-cfasync=\"false\" src=\"https://bauval.org/22/81e09f659a64fb7dacfd7c4f088cc9ff/invoke.js\"></script>",
    "page-bottom": "<script>atOptions={'key':'5a4fe3b940e517f189c158bbe8fe09be','format':'iframe','height':250,'width':300,'params':{}};</script><script data-cfasync=\"false\" src=\"https://bauval.org/22/5a4fe3b940e517f189c158bbe8fe09be/invoke.js\"></script><script async fetchpriority=\"high\" data-cfasync=\"false\" src=\"https://bauval.org/21/403a2761c35f060b113af4b6af01aba9/invoke.js\"></script><div id=\"container-403a2761c35f060b113af4b6af01aba9\"></div>"
  }
};
(function () {
  var cfg = window.ADS_CONFIG || { slots: {} };
  function fill(slot) {
    var code = cfg.slots[slot.getAttribute("data-slot")];
    if (!code) return false;
    var label = document.createElement("div");
    label.className = "ad-label";
    label.textContent = "Advertisement";
    slot.appendChild(label);
    var box = document.createElement("div");
    box.innerHTML = code;
    slot.appendChild(box);
    /* Adsterra codes are script tags — re-run them so they execute */
    box.querySelectorAll("script").forEach(function (old) {
      var s = document.createElement("script");
      for (var i = 0; i < old.attributes.length; i++) {
        s.setAttribute(old.attributes[i].name, old.attributes[i].value);
      }
      s.textContent = old.textContent;
      old.replaceWith(s);
    });
    slot.classList.add("filled");
    return true;
  }
  function run() {
    document.querySelectorAll(".ad-slot[data-slot]").forEach(function (slot) {
      if (!fill(slot)) {
        /* No code yet: remove the empty slot so no blank box ever shows */
        setTimeout(function () { slot.remove(); }, 4500);
      }
    });
  }
  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", run);
  } else { run(); }
})();
