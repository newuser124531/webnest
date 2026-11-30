// Fixed packaged frame script. No network access, file contents or cookies.
(function () {
    "use strict";
    var URLClass = typeof URL === "function" ? URL : null;
    if (!URLClass) {
        try {
            Components.utils.importGlobalProperties(["URL"]);
            if (typeof URL === "function") URLClass = URL;
        } catch (e) { /* Leave ordinary navigation to the native URL guard. */ }
    }
    function send(topic, data) {
        try { sendAsyncMessage(topic, data); return true; }
        catch (e) { return false; }
    }
    function host(url) { return url.hostname.toLowerCase().replace(/^www\./, ""); }
    addEventListener("click", function (event) {
        if (!event.isTrusted || event.button !== 0 || event.defaultPrevented) return;
        var el = event.target;
        if (el && el.nodeType !== 1) el = el.parentElement;
        if (!el || typeof el.closest !== "function") return;
        var link = el.closest("a[href],area[href]");
        if (!URLClass || !link || !link.ownerDocument || link.hasAttribute("download")) return;
        var doc = link.ownerDocument;
        if (!doc.defaultView || doc.defaultView !== doc.defaultView.top) return;
        try {
            var from = new URLClass(doc.URL), to = new URLClass(link.href, doc.URL);
            if (from.protocol !== "https:" || !/^https?:$/.test(to.protocol) || to.username || to.password || to.href.length > 8192) return;
            if (to.protocol === "https:" && !to.port && host(from) === host(to)) return;
            // Do not swallow a click if the native bridge throws. The native
            // navigation guard still checks the resulting top-level URL.
            if (send("webnest:externalLink", {url: to.href})) {
                event.preventDefault();
                event.stopImmediatePropagation();
            }
        } catch (e) { /* Native URL-change guard remains available. */ }
    }, true);
})();
