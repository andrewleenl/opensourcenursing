/* cf-wasm-shim.js - put beside the game engine by _tools/update_games.py.
 * Godot asks for <name>.wasm and <game>.pck. The first is over Cloudflare's
 * 25 MiB per-file limit, and Cloudflare does not compress the second, so the
 * site holds <name>.wasm.gz and <game>.pck.gz instead. This serves the unpacked
 * .gz whenever the page fetches one of them. Everything else is left alone. */
(function () {
	'use strict';
	if (typeof window.fetch !== 'function') { return; }
	var realFetch = window.fetch.bind(window);
	window.fetch = function (input, init) {
		var url = (typeof input === 'string') ? input : ((input && input.url) || String(input));
		var abs;
		try { abs = new URL(url, document.baseURI); } catch (e) { return realFetch(input, init); }
		var kind = /\.(wasm|pck)$/.exec(abs.pathname);
		if (!kind) { return realFetch(input, init); }
		abs.pathname += '.gz';
		return realFetch(abs.href, init).then(function (res) {
			if (!res.ok || !res.body) { return res; }
			var reader = res.body.getReader();
			return reader.read().then(function (first) {
				var v = first.value;
				/* gzip files start 1f 8b. If the server already unpacked it, pass it through. */
				var packed = !!v && v.length > 1 && v[0] === 0x1f && v[1] === 0x8b;
				if (packed && typeof DecompressionStream === 'undefined') {
					throw new Error('This browser is too old to load the game. Please update it.');
				}
				var raw = new ReadableStream({
					start: function (c) { if (v) { c.enqueue(v); } if (first.done) { c.close(); } },
					pull: function (c) {
						return reader.read().then(function (r) {
							if (r.done) { c.close(); } else { c.enqueue(r.value); }
						});
					},
					cancel: function (why) { return reader.cancel(why); }
				});
				var body = packed ? raw.pipeThrough(new DecompressionStream('gzip')) : raw;
				return new Response(body, { status: 200, headers: { 'Content-Type': kind[1] === 'wasm' ? 'application/wasm' : 'application/octet-stream' } });
			});
		});
	};
}());
