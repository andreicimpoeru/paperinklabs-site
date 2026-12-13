// Light/dark: follows the device until the reader picks one; the pick is remembered on this device.
// Loaded in <head> without defer so the page is painted once, in the right theme (no extra e-ink refresh).
(function () {
  var root = document.documentElement;
  try { var saved = localStorage.getItem("theme"); if (saved === "light" || saved === "dark") root.dataset.theme = saved; } catch (e) {}
  window.toggleTheme = function () {
    var dark = root.dataset.theme ? root.dataset.theme === "dark"
      : window.matchMedia("(prefers-color-scheme: dark)").matches;
    root.dataset.theme = dark ? "light" : "dark";
    try { localStorage.setItem("theme", root.dataset.theme); } catch (e) {}
  };
})();
