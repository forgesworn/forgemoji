// Chrome evidence for component reconstructions and optimiser preservation.
import {createHash} from 'node:crypto';
import {chromium} from 'playwright';
import {readFile,writeFile,mkdir} from 'node:fs/promises';
import {fileURLToPath} from 'node:url';
import assert from 'node:assert/strict';
const root=new URL('../',import.meta.url);
const slugs=process.argv.slice(2);
assert(slugs.length && slugs.every(s=>/^[a-z0-9-]+$/.test(s)));
const browser=await chromium.launch({executablePath:'/Applications/Google Chrome.app/Contents/MacOS/Google Chrome',headless:true});
try {
 const page=await browser.newPage({viewport:{width:1200,height:1200},deviceScaleFactor:1});
 for(const slug of slugs){
  const out=new URL(`review/vectors/${slug}-compact/`,root);await mkdir(out,{recursive:true});
  const svg=await readFile(new URL(`svg/${slug}.svg`,root),'utf8');
  const raw=await readFile(new URL('unoptimised.svg',out),'utf8');
  const evidence={browser:'Installed Google Chrome',slug,svgSha256:createHash('sha256').update(svg).digest('hex'),renders:[],errors:[]};
  page.on('pageerror',e=>evidence.errors.push(e.message));
  for(const size of [32,64,192,512,1024]){
   const result=await page.evaluate(async({svg,raw,size})=>{
    const render=async text=>{const im=new Image();im.src='data:image/svg+xml;base64,'+btoa(Array.from(new TextEncoder().encode(text), byte=>String.fromCharCode(byte)).join(''));await im.decode();const c=document.createElement('canvas');c.width=c.height=size;c.getContext('2d').drawImage(im,0,0,size,size);return c.getContext('2d').getImageData(0,0,size,size).data;};
    const a=await render(svg),b=await render(raw);let max=0,visible=0,sum=0;
    for(let i=0;i<a.length;i++){const d=Math.abs(a[i]-b[i]);max=Math.max(max,d);sum+=d;if(i%4===3&&a[i]>32)visible++;}
    return {size,visible,maximumChannelError:max,meanChannelError:sum/a.length};
   },{svg,raw,size});
   assert(result.visible>size*size*.1);assert(result.meanChannelError<1);evidence.renders.push(result);
  }
  for(const bg of ['#fff','#18212b']){
   await page.setContent(`<body style="margin:0;background:${bg}"><img width="512" height="512" src="data:image/svg+xml;base64,${Buffer.from(svg).toString('base64')}"></body>`);
   await page.locator('img').evaluate(async im=>im.decode());
   await page.locator('img').screenshot({path:fileURLToPath(new URL(bg==='#fff'?'chrome-light.png':'chrome-dark.png',out))});
  }
  assert.deepEqual(evidence.errors,[]);await writeFile(new URL('chrome-checks.json',out),JSON.stringify(evidence,null,2)+'\n');console.log(JSON.stringify(evidence));
 }
}finally{await browser.close();}
