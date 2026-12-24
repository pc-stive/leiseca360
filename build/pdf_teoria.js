// Gera pdf/<disciplina>-<tópico>.pdf a partir da própria tela da Teoria do mentor (sem marcações).
// Rodar depois de build_teoria.py, na raiz do projeto: node build/pdf_teoria.js [GR PD ...]
const {chromium}=require('playwright'),http=require('http'),fs=require('fs'),path=require('path');
const root=path.resolve(__dirname,'..'),mime={'.html':'text/html','.js':'text/javascript','.json':'application/json','.svg':'image/svg+xml','.png':'image/png'};
const srv=http.createServer((q,r)=>{const f=path.join(root,decodeURIComponent(q.url.split('?')[0]).replace(/\/$/,'/index.html'));if(!f.startsWith(root)||!fs.existsSync(f)){r.writeHead(404);r.end();return}r.writeHead(200,{'content-type':mime[path.extname(f)]||'application/octet-stream'});fs.createReadStream(f).pipe(r)});
srv.listen(0,async()=>{
 const T=JSON.parse(fs.readFileSync(path.join(root,'teoria.json'))),b=await chromium.launch();
 fs.mkdirSync(path.join(root,'pdf'),{recursive:true});
 try{
  const p=await b.newPage({colorScheme:'light'});await p.goto('http://localhost:'+srv.address().port+'/#edital');await p.waitForSelector('[data-eteo]',{state:'attached'});
  for(const d of Object.keys(T).filter(k=>k!=='fontes'&&(!process.argv[2]||process.argv.slice(2).includes(k))))for(const n of Object.keys(T[d])){
   await p.evaluate(([d,n])=>document.querySelector('[data-eteo="'+d+'|'+n+'"]').click(),[d,n]);
   const f=`pdf/${d.toLowerCase()}-${n}.pdf`;
   await p.pdf({path:path.join(root,f),format:'A4',printBackground:true,margin:{top:'16mm',bottom:'18mm',left:'16mm',right:'16mm'},displayHeaderFooter:true,headerTemplate:'<span></span>',footerTemplate:'<div style="width:100%;padding:0 16mm;font:8px sans-serif;color:#666;display:flex;justify-content:space-between"><span>LeiSeca360 · Teoria do mentor</span><span><span class="pageNumber"></span>/<span class="totalPages"></span></span></div>'});
   console.log(f,fs.statSync(path.join(root,f)).size);
   await p.click('[data-te=x]');
  }
 }finally{await b.close();srv.close()}
});
