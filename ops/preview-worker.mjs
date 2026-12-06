// config is injected by build-preview.mjs; the decryption key is never deployed.
const base = {'Cache-Control':'private, no-store','X-Robots-Tag':'noindex, nofollow','X-Content-Type-Options':'nosniff','Referrer-Policy':'no-referrer'};
export default {async fetch(request,env) {
  const deny = () => new Response(null,{status:401,headers:{...base,'WWW-Authenticate':'Basic realm="Atlas preview"'}});
  const header = request.headers.get('Authorization') || '';
  if (!header.startsWith('Basic ')) return deny();
  let credential;
  try {credential=atob(header.slice(6));} catch {return deny();}
  if (!/^atlas:[a-f0-9]{64}$/.test(credential)) return deny();
  const rawKey = await crypto.subtle.digest('SHA-256',new TextEncoder().encode(credential.slice(6)));
  const fingerprint = Array.from(new Uint8Array(await crypto.subtle.digest('SHA-256',rawKey)),v=>v.toString(16).padStart(2,'0')).join('');
  if (fingerprint !== config.fingerprint) return deny();
  if (!['GET','HEAD'].includes(request.method)) return new Response(null,{status:405,headers:base});
  const url = new URL(request.url);
  const path = url.pathname === '/' ? '/index.html' : url.pathname;
  const found = Object.hasOwn(config.files,path);
  const file = found ? path : '/404.html';
  url.pathname = '/'+config.files[file]; url.search = '';
  const asset = await env.ASSETS.fetch(new Request(url));
  if (!asset.ok) return new Response(null,{status:503,headers:base});
  const bytes = new Uint8Array(await asset.arrayBuffer());
  const key = await crypto.subtle.importKey('raw',rawKey,'AES-GCM',false,['decrypt']);
  const plain = await crypto.subtle.decrypt({name:'AES-GCM',iv:bytes.slice(0,12)},key,bytes.slice(12));
  return new Response(request.method==='HEAD'?null:plain,{status:found?200:404,headers:{...base,'Content-Type':file.endsWith('.html')?'text/html; charset=utf-8':'image/webp','Content-Security-Policy':config.policy}});
}};
