import {readFileSync,writeFileSync} from 'node:fs';
import {createHash} from 'node:crypto';
const read=p=>readFileSync(new URL(p,import.meta.url),'utf8');
const hash=s=>createHash('sha256').update(s).digest('base64');
const css=read('./src/style.css');
const js=['core','store','icons','family-core','update-manager','app'].map(n=>read(`./src/${n}.js`).replace(/^import .*;\r?\n/gm,'').replace(/^export /gm,'')).join('\n');
if(/<\/script/i.test(js)||/<\/style/i.test(css))throw Error('Unsafe HTML closing tag');
const html=read('./index.template.html').replace("script-src 'self'; style-src 'self';",`script-src 'self' 'sha256-${hash(js)}'; style-src 'self' 'sha256-${hash(css)}';`).replace('<link rel="stylesheet" href="src/style.css">',()=>`<style>${css}</style>`).replace('<script type="module" src="src/app.js"></script>',()=>`<script type="module">${js}</script>`);
writeFileSync(new URL('./index.html',import.meta.url),html);

writeFileSync(new URL('./app.js',import.meta.url),js);
const files=['index.html','app.js','sw.js','manifest.webmanifest','icon-192.png','icon-512.png'];
const version=js.match(/const APP_VERSION='([^']+)'/)[1];
if(js.match(/const VERSION='([^']+)'/)?.[1]!==version||html.match(/name="kitchenlog-build" content="([^"]+)"/)?.[1]!==version||read('./sw.js').match(/const VERSION='([^']+)'/)?.[1]!==version||JSON.parse(read('./package.json')).version!==version)throw Error('Release versions differ');
writeFileSync(new URL('./release.json',import.meta.url),JSON.stringify({version,files:Object.fromEntries(files.map(f=>[f,createHash('sha256').update(readFileSync(new URL(f,import.meta.url))).digest('hex')]))},null,2)+'\n');
