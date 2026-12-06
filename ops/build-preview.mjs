// Build an isolated, encrypted Pages preview. Production dist/ stays portable.
import { createCipheriv, createHash, randomBytes } from 'node:crypto';
import { readFile, mkdir, writeFile, readdir } from 'node:fs/promises';
import { resolve, join } from 'node:path';
const [source, target] = process.argv.slice(2);
const secret = process.env.ATLAS_PREVIEW_PASSWORD;
if (!source || !target || !/^[a-f0-9]{64}$/.test(secret || '')) throw Error('Expected source, fresh target and a 256-bit preview password');
const key = createHash('sha256').update(secret).digest();
const fingerprint = createHash('sha256').update(key).digest('hex');
const input = resolve(source);
const output = resolve(target);
await mkdir(output); // Refuse to mix encrypted and previously uploaded assets.
const rules = await readFile(join(input, '_headers'), 'utf8');
const policy = rules.match(/^\s*Content-Security-Policy: (.+)$/m)[1];
const paths = ['/index.html','/404.html', ...(await readdir(join(input,'media'))).map(n=>'/media/'+n)];
const files = {};
for (const path of paths) {
  const name = randomBytes(16).toString('hex')+'.bin';
  const iv = randomBytes(12);
  const cipher = createCipheriv('aes-256-gcm',key,iv);
  const ciphertext = Buffer.concat([iv,cipher.update(await readFile(join(input,path))),cipher.final(),cipher.getAuthTag()]);
  await writeFile(join(output,name),ciphertext);
  files[path] = name;
}
const worker = await readFile(new URL('./preview-worker.mjs',import.meta.url),'utf8');
await writeFile(join(output,'_worker.js'),'const config = '+JSON.stringify({fingerprint,files,policy})+';\n'+worker);
await writeFile(join(output,'_routes.json'),JSON.stringify({version:1,include:['/*'],exclude:[]}));
