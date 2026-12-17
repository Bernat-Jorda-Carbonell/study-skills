const katex = require('katex'); const fs = require('fs');
const items = JSON.parse(fs.readFileSync(0, 'utf8'));
const out = items.map(([tex, disp]) => { try { return katex.renderToString(tex, {displayMode: disp, throwOnError: false}); } catch (e) { return '<code>' + tex + '</code>'; } });
process.stdout.write(JSON.stringify(out));
