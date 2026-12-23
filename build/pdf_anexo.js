// Imprime em PDF o HTML gerado por build_anexo.py: node build/pdf_anexo.js entrada.html saida.pdf
const {chromium}=require('playwright'),path=require('path');
(async()=>{const b=await chromium.launch(),p=await b.newPage();await p.goto('file://'+path.resolve(process.argv[2]));
await p.pdf({path:process.argv[3],format:'A4',printBackground:true,margin:{top:'9mm',bottom:'11mm',left:'12mm',right:'12mm'},displayHeaderFooter:true,headerTemplate:'<span></span>',footerTemplate:'<div style="width:100%;padding:0 12mm;font:8px Liberation Sans;color:#666;display:flex;justify-content:space-between"><span>Anexo – Questões no TEC · ANPD, Cargo 3 · 3ª versão, de 23/12/2026</span><span><span class="pageNumber"></span>/<span class="totalPages"></span></span></div>'});await b.close()})();
