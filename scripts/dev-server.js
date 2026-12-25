'use strict';
// Minimal local dev server: serves public/ and routes /api/* to handlers.
const http=require('http');const fs=require('fs');const path=require('path');
const root=path.join(__dirname,'..','public');
const types={'.html':'text/html','.css':'text/css','.js':'text/javascript','.svg':'image/svg+xml','.txt':'text/plain','.xml':'application/xml'};
const server=http.createServer((req,res)=>{
 const url=new URL(req.url,'http://localhost');
 if(url.pathname.startsWith('/api/')){
   const name=url.pathname.slice(5);
   let handler;try{handler=require(path.join(__dirname,'..','api',name+'.js'));}catch{res.writeHead(404);return res.end('Not found');}
   let data='';req.on('data',c=>data+=c);req.on('end',()=>{
     try{req.body=data?JSON.parse(data):{};}catch{req.body=null;}
     res.status=c=>{res.statusCode=c;return res;};
     res.json=o=>{res.setHeader('Content-Type','application/json');res.end(JSON.stringify(o));};
     handler(req,res);
   });return;
 }
 let file=url.pathname==='/'?'index.html':url.pathname.slice(1);
 if(!path.extname(file))file+='.html';
 const full=path.join(root,file);
 if(!full.startsWith(root)||!fs.existsSync(full)){res.writeHead(404);return res.end('Not found');}
 res.setHeader('Content-Type',types[path.extname(full)]||'application/octet-stream');
 fs.createReadStream(full).pipe(res);
});
server.listen(process.env.PORT||3000,()=>console.log('Traffitonics dev on http://localhost:'+(process.env.PORT||3000)));
