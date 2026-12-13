// Dark by default; the light/dark toggle is remembered on this device.
// Loaded in <head> without defer so the page is painted once, in the right theme (no extra e-ink refresh).
(function () {
  var root = document.documentElement;
  try { if (localStorage.getItem("theme") === "light") root.dataset.theme = "light"; } catch (e) {}
  window.toggleTheme = function () {
    var light = root.dataset.theme !== "light";
    if (light) root.dataset.theme = "light"; else delete root.dataset.theme;
    try { localStorage.setItem("theme", light ? "light" : "dark"); } catch (e) {}
  };
})();
