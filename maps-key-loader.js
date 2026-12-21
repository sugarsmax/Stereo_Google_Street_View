/**
 * Loads the Maps JavaScript API using a key from gitignored local.config.js.
 * See local.config.example.js. Tracked HTML never contains a real key.
 */
(function (global) {
    function localKey() {
        var k = global.GOOGLE_MAPS_API_KEY;
        return typeof k === 'string' && k && k !== 'YOUR_API_KEY_HERE' ? k : '';
    }

    global.loadMapsApi = function (callback) {
        var key = localKey();
        if (!key) {
            return false;
        }
        var s = document.createElement('script');
        s.src =
            'https://maps.googleapis.com/maps/api/js?key=' +
            encodeURIComponent(key) +
            '&callback=' +
            encodeURIComponent(callback);
        s.async = true;
        s.defer = true;
        document.head.appendChild(s);
        return true;
    };

    global.prefillApiKeyInput = function (inputId) {
        var key = localKey();
        if (!key) {
            return;
        }
        var el = document.getElementById(inputId);
        if (el && (!el.value || el.value === 'YOUR_API_KEY_HERE')) {
            el.value = key;
        }
    };
})(window);