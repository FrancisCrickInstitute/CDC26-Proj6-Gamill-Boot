window.dccFunctions = window.dccFunctions || {};

// Slider tooltip transform that hides the value when a handle sits at either end of the track.
// Use as tooltip={"transform": "hideAtEnds.<min>_<max>"}, e.g. "hideAtEnds.1_33".
// An empty tooltip is then hidden by CSS (.dash-slider-tooltip:has(> div:empty)).
window.dccFunctions.hideAtEnds = new Proxy({}, {
    get: function (_, key) {
        var ends = String(key).split("_").map(Number);
        return function (value) {
            return value <= ends[0] || value >= ends[1] ? "" : value;
        };
    },
});
