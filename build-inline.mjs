import {readFileSync,writeFileSync} from 'node:fs';
import {createHash} from 'node:crypto';
const read=p=>readFileSync(new URL(p,import.meta.url),'utf8');
const hash=s=>createHash('sha256').update(s).digest('base64');
const css=read('./src/style.css');
const js=['core','store','icons','app'].map(n=>read(`./src/${n}.js`).replace(/^import .*;\r?\n/gm,'').replace(/^export /gm,'')).join('\n');
if(/<\/script/i.test(js)||/<\/style/i.test(css))throw Error('Unsafe HTML closing tag');
const html=read('./index.template.html').replace("script-src 'self'; style-src 'self';",`script-src 'self' 'sha256-${hash(js)}'; style-src 'self' 'sha256-${hash(css)}';`).replace('<link rel="stylesheet" href="src/style.css">',()=>`<style>${css}</style>`).replace('<script type="module" src="src/app.js"></script>',()=>`<script type="module">${js}</script>`);
writeFileSync(new URL('./index.html',import.meta.url),html);
