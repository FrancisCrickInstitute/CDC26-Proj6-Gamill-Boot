var dagcomponentfuncs = window.dashAgGridComponentFunctions = window.dashAgGridComponentFunctions || {};

var TIER_LABELS = {1: "Load-and-go", 2: "Usable, limited", 3: "Raw counts only", 4: "Weak fit", 5: "Not appropriate"};

function isBlank(v) {
    return v === "" || v === null || v === undefined;
}

function emptyCell() {
    return React.createElement("span", {className: "cell-empty"}, "–");
}

function extLink(href, text) {
    return React.createElement("a", {href: href, target: "_blank", rel: "noopener noreferrer"}, text);
}

// Turn "text [label](url) more" into a list of strings and <a> elements.
function mdLinks(s) {
    var out = [], last = 0, m, re = /\[([^\]]+)\]\(([^)\s]+)\)/g, key = 0;
    while ((m = re.exec(s))) {
        if (m.index > last) out.push(s.slice(last, m.index));
        out.push(React.createElement("a", {key: key++, href: m[2], target: "_blank", rel: "noopener noreferrer"}, m[1]));
        last = re.lastIndex;
    }
    if (last < s.length) out.push(s.slice(last));
    return out;
}

// GSE accession as a link-styled button; clicking sends it to Dash to open the background notes.
dagcomponentfuncs.GseButton = function (props) {
    if (isBlank(props.value)) return emptyCell();
    return React.createElement(
        "button",
        {
            className: "gse-button",
            title: "Open background notes",
            onClick: function () { props.setData(props.value); },
        },
        props.value
    );
};

// Source dataset as a coloured lozenge; colours come from cellRendererParams.colours.
dagcomponentfuncs.SourceChip = function (props) {
    if (isBlank(props.value)) return emptyCell();
    var colour = (props.colours || {})[props.value] || "#707173";
    return React.createElement("span", {className: "source-chip", style: {background: colour}}, props.value);
};

// Coloured tier badge.
dagcomponentfuncs.TierBadge = function (props) {
    if (isBlank(props.value)) return emptyCell();
    return React.createElement(
        "span",
        {className: "tier-badge tier-" + props.value, title: TIER_LABELS[props.value] || ""},
        props.value
    );
};

// Warning count as a red lozenge (grey when there are none).
dagcomponentfuncs.WarningBadge = function (props) {
    if (isBlank(props.value)) return emptyCell();
    var n = Number(props.value);
    return React.createElement(
        "span",
        {className: "warning-badge" + (n > 0 ? "" : " warning-badge-none"), title: n + (n === 1 ? " warning" : " warnings")},
        n
    );
};

// Line icons (24x24, stroke-drawn) for the evaluation table.
var ICON_PATHS = {
    // Fork: one path splitting into two choices.
    decisions: ["M12 21v-9", "M12 12 5 5", "M12 12l7-7", "M5 10V5h5", "M19 10V5h-5"],
    // Page with lines of text.
    transcript: ["M6 3h12a2 2 0 0 1 2 2v14a2 2 0 0 1-2 2H6a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2z", "M8 8h8", "M8 12h8", "M8 16h5"],
    // Bar chart.
    results: ["M4 20h16", "M7 16v-4", "M12 16V7", "M17 16v-7"],
    // Box with an arrow coming out: "opens details".
    open: ["M14 4h6v6", "M20 4l-8 8", "M18 14v4a2 2 0 0 1-2 2H6a2 2 0 0 1-2-2V8a2 2 0 0 1 2-2h4"],
};

function icon(name, size) {
    size = size || 18;
    return React.createElement(
        "svg",
        {
            viewBox: "0 0 24 24", width: size, height: size, fill: "none", stroke: "currentColor",
            strokeWidth: 2, strokeLinecap: "round", strokeLinejoin: "round", "aria-hidden": "true",
        },
        (ICON_PATHS[name] || []).map(function (d, i) { return React.createElement("path", {key: i, d: d}); })
    );
}

// Icon button; params: icon, label, disabled (button has no action yet) and
// enabledField (row field that must be true for this row's button to work).
// Clicking sends the icon name to Dash as cellRendererData.value.
dagcomponentfuncs.IconButton = function (props) {
    var attrs = {type: "button", className: "icon-button", title: props.label, "aria-label": props.label};
    if (props.disabled || (props.enabledField && !props.data[props.enabledField])) {
        attrs.disabled = true;
        attrs.title = props.label + " (not available yet)";
    } else {
        attrs.onClick = function () { props.setData(props.icon); };
    }
    return React.createElement("button", attrs, icon(props.icon));
};

// Small grey note under a badge, e.g. "3 warnings".
function warnNote(n) {
    if (!n) return null;
    return React.createElement("div", {className: "badge-note"}, n + (n === 1 ? " warning" : " warnings"));
}

// PASS / FAIL / WARN lozenge; params: empty (text when there is no verdict), countField (row field with a warning count),
// view (if set, the cell is a button and clicking sends this name to Dash as cellRendererData.value).
dagcomponentfuncs.VerdictBadge = function (props) {
    var v = props.value;
    var cls = {PASS: "pass", FAIL: "fail", WARN: "warn"}[v] || "none";
    var badge = React.createElement("span", {key: "b", className: "verdict-badge verdict-" + cls}, isBlank(v) ? (props.empty || "–") : v);
    var children = [
        // A clickable badge gets a small "open" icon beside it.
        props.view
            ? React.createElement("span", {key: "r", className: "badge-row"}, badge, React.createElement("span", {className: "open-icon"}, icon("open", 13)))
            : badge,
        props.countField ? React.createElement(React.Fragment, {key: "n"}, warnNote(Number(props.data[props.countField]) || 0)) : null,
    ];
    if (!props.view) return React.createElement("div", {className: "badge-cell"}, children);
    return React.createElement(
        "button",
        {
            type: "button",
            className: "badge-cell badge-button",
            title: "Show details",
            onClick: function () { props.setData(props.view); },
        },
        children
    );
};

// Estimated cost (USD) with the "open" icon; clicking opens the cost breakdown (cellRendererData.value = "cost").
dagcomponentfuncs.CostButton = function (props) {
    if (isBlank(props.value)) return emptyCell();
    return React.createElement(
        "button",
        {
            type: "button",
            className: "badge-button cost-button",
            title: "Show cost breakdown",
            onClick: function () { props.setData("cost"); },
        },
        React.createElement(
            "span",
            {className: "badge-row"},
            React.createElement("span", {className: "cost-value"}, "~$" + Number(props.value).toFixed(2)),
            React.createElement("span", {className: "open-icon"}, icon("open", 13))
        )
    );
};

// Outcome lozenge; the colour comes from the row's outcome_class, the expected verdict is shown under it.
dagcomponentfuncs.OutcomeBadge = function (props) {
    return React.createElement(
        "div",
        {className: "badge-cell"},
        React.createElement("span", {className: "verdict-badge verdict-" + (props.data.outcome_class || "none")}, props.value || "–"),
        React.createElement("div", {className: "badge-note"}, "expect " + (props.data.Expect || "?"))
    );
};

dagcomponentfuncs.DoiLink = function (props) {
    if (isBlank(props.value)) return emptyCell();
    return extLink("https://doi.org/" + props.value, props.value);
};

dagcomponentfuncs.PmidLink = function (props) {
    if (isBlank(props.value)) return emptyCell();
    return extLink("https://pubmed.ncbi.nlm.nih.gov/" + encodeURIComponent(props.value) + "/", props.value);
};

// "a; b; c" with markdown links -> bulleted list.
dagcomponentfuncs.MdLinkList = function (props) {
    if (isBlank(props.value)) return emptyCell();
    var items = String(props.value).split(/;\s*/).filter(Boolean);
    return React.createElement(
        "ul",
        {className: "cell-links"},
        items.map(function (item, i) { return React.createElement("li", {key: i}, mdLinks(item)); })
    );
};

dagcomponentfuncs.Errata = function (props) {
    if (isBlank(props.value)) return emptyCell();
    return React.createElement("span", {className: "cell-errata"}, mdLinks(String(props.value)));
};
