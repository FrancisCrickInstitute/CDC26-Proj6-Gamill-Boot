// Value formatters for dash-ag-grid ({"function": "fmtTokens(params.value)"}).
// The grid keeps the raw numbers, so sorting stays numeric.
var dagfuncs = window.dashAgGridFunctions = window.dashAgGridFunctions || {};

function blank(v) {
    return v === null || v === undefined || v === "";
}

// 6433932 -> "6.43M", 1500 -> "1.5k".
dagfuncs.fmtTokens = function (n) {
    if (blank(n)) return "—";
    if (n >= 1e6) return (n / 1e6).toFixed(2) + "M";
    if (n >= 1e3) return (n / 1e3).toFixed(1) + "k";
    return String(Math.round(n));
};

// Seconds -> "1h 06m", "4m 05s" or "12s".
dagfuncs.fmtDuration = function (secs) {
    if (blank(secs)) return "—";
    var total = Math.round(secs), h = Math.floor(total / 3600), m = Math.floor((total % 3600) / 60), s = total % 60;
    var pad = function (x) { return (x < 10 ? "0" : "") + x; };
    if (h) return h + "h " + pad(m) + "m";
    if (m) return m + "m " + pad(s) + "s";
    return s + "s";
};

dagfuncs.fmtCost = function (v) {
    return blank(v) ? "—" : "$" + Number(v).toFixed(3);
};

dagfuncs.fmtDash = function (v) {
    return blank(v) ? "—" : String(v);
};

// "2026-11-12 18:16 UTC" -> "2026-11-12 18:16" (the header already says UTC).
dagfuncs.fmtNoUtc = function (v) {
    return blank(v) ? "—" : String(v).replace(/\s*UTC$/, "");
};

// ---------- Column sizing for the evaluation runs grid ----------
// Size each column to its content (except context.fixedCols), then scale all columns together so
// the table is exactly the grid's width: wider than content when there is room, narrower (text and
// headers wrap) when there is not, so there is never a horizontal scroll. Each column's colDef
// minWidth is respected. Used as grid event listeners (first data, new data, resize).

dagfuncs.fitThenFill = function (params) {
    var api = params.api;
    if (!api.getDisplayedRowCount()) return; // no rows yet: sized when they arrive
    if (params.clientWidth === 0) return;    // hidden (another tab): sized when shown
    var fixed = (api.getGridOption("context") || {}).fixedCols || [];
    var ids = api.getColumns().map(function (c) { return c.getColId(); });
    api.autoSizeColumns(ids.filter(function (id) { return fixed.indexOf(id) < 0; }));
    api.sizeColumnsToFit();
};

dagfuncs.refillWidth = dagfuncs.fitThenFill;
