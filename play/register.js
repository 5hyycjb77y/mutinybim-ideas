// Play links for the published MutinyBIM ideas register. Runs after the generated page script.
(()=>{
 const list=document.getElementById('list'),source=document.getElementById('data')
 if(!list||!source||document.getElementById('gameShelf'))return
 const {ideas}=JSON.parse(source.textContent)
 const games=[
  {n:427,k:'whale',name:'The First Rehearsal',verb:'Lift the whale. Light its tail.'},
  {n:292,k:'wheel',name:'The Other Sock',verb:'Take the pedal. Pass the wheel.'},
  {n:413,k:'clock',name:'The Last Lantern',verb:'Help the ferry get home.'}
 ].filter(g=>ideas.some(item=>item.n===g.n))
 if(!games.length)return
 const preview=document.getElementById('offline-games')
 const style=document.createElement('style')
 style.textContent=`
  #gameShelf{margin-top:17px;border-bottom:1px solid var(--rule);padding-bottom:18px}
  #gameShelf summary{line-height:1.3;padding:8px 0;cursor:pointer;font-weight:650;color:var(--blue);font-size:16px;min-height:42px}
  #gameShelf summary span{font:500 13px system-ui;color:var(--mute);margin-left:8px}
  #gameShelf .games{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:18px}
  .playTile{color:inherit;text-decoration:none;display:grid;grid-template-columns:1fr auto;align-items:center;gap:10px}
  .playTile img{width:100%;height:auto;display:block;aspect-ratio:500/235;object-fit:cover;grid-column:1/-1;border-radius:3px}
  .playTile strong{font:700 18px/1.2 'IBM Plex Sans Condensed','Arial Narrow',sans-serif;display:block}
  .playTile small{display:block;font-size:13px;line-height:1.35;color:var(--mute);margin-top:3px}
  .playTile i{display:block;font:600 12px/1.5 ui-monospace,monospace;color:var(--blue);margin:0 0 3px;letter-spacing:.03em}
  .gameGo{display:inline-flex;box-sizing:border-box;align-items:center;justify-content:center;white-space:nowrap;padding:8px 14px;min-height:44px;border-radius:4px;color:white;background:#b21f2d;text-decoration:none;font:650 15px/1.2 system-ui}
  .gameGo::before{content:'▶';font-size:11px;margin-right:6px}
  .playTile:hover .gameGo,.gameGo:hover{background:#842033}
  .playTile:focus-visible,.gameGo:focus-visible{outline:3px solid var(--blue);outline-offset:3px}
  .it.hasGame{display:grid;grid-template-columns:minmax(0,1fr) auto;column-gap:14px}
  .it.hasGame>.gameGo{align-self:center;margin:6px 4px}
  .it.hasGame>.det{grid-column:1/-1}
  html.in-game,html.in-game body{overflow:hidden}
  html.in-game body>header,html.in-game body>main{display:none}
  #player{position:fixed;inset:0;width:100%;height:100%;height:100dvh;border:0;background:#050e20;display:block;z-index:200}
  @media(max-width:820px){
   #gameShelf .games{grid-template-columns:1fr;gap:0}
   #gameShelf .playTile{padding:11px 0;grid-template-columns:clamp(72px,22vw,160px) 1fr auto;gap:11px;border-top:1px solid var(--rule)}
   .playTile img{grid-column:auto;aspect-ratio:1.36}
   .playTile strong{font-size:17px}
   .playTile small{font-size:12px}
   .gameGo{padding:8px 10px;font-size:14px}
   .it.hasGame{column-gap:3px}
   .it.hasGame>button{gap:8px}
   .it.hasGame .rt{flex-wrap:wrap}
  }
  @media(max-width:470px){
   #gameShelf .playTile{gap:8px}
   .playTile small{display:none}
   #gameShelf summary span{margin-left:4px;font-size:11px}
   .it.hasGame>button{grid-template-columns:2.7em minmax(0,1fr)}
   .it.hasGame .meta .chip{white-space:normal;overflow-wrap:anywhere}
   .it.hasGame .ttl{font-size:14px}
   .it.hasGame .st{overflow-wrap:anywhere;white-space:normal}
  }
 `
 document.head.append(style)
 const path=g=>preview?'#play-'+g.n:'./play/'+g.k+'/index.html'
 const shelf=document.createElement('details')
 shelf.id='gameShelf';shelf.open=!!preview||location.hash==='#play'
 const summary=document.createElement('summary')
 summary.innerHTML='Play! <span>'+games.length+' Tideglass games'+(preview?' · Private preview':'')+'</span>'
 const tiles=document.createElement('div');tiles.className='games'
 const base64=preview?JSON.parse(preview.textContent):null
 for(const g of games){
  const tile=document.createElement('a')
  tile.className='playTile';tile.href=path(g)
  const img=document.createElement('img');img.alt='';img.width=500;img.height=235
  img.src=preview?'data:image/jpeg;base64,'+base64[g.n].cover:'./play/'+g.k+'/cover.jpg'
  const label=document.createElement('span')
  label.innerHTML='<i>IDEA-'+g.n+'</i><strong>'+g.name+'</strong><small>'+g.verb+'</small>'
  const play=document.createElement('span');play.className='gameGo';play.textContent='Play!'
  tile.append(img,label,play);tiles.append(tile)
 }
 shelf.append(summary,tiles)
 document.querySelector('main.wrap').prepend(shelf)
 function attach(){
  for(const g of games){
   const row=document.getElementById('idea-'+g.n)
   if(!row||row.querySelector('a.gameGo'))continue
   const launch=document.createElement('a')
   launch.className='gameGo';launch.href=path(g);launch.textContent='Play!'
   launch.setAttribute('aria-label','Play! '+g.name+' · IDEA-'+g.n);launch.title=g.name
   // Sibling of the disclosure button, so Play! never opens the prose.
   row.classList.add('hasGame');row.firstElementChild.after(launch)
  }
 }
 attach();new MutationObserver(attach).observe(list,{childList:true})
 const reveal=()=>{if(location.hash==='#play'){shelf.open=true;shelf.scrollIntoView({block:'start'})}}
 window.addEventListener('hashchange',reveal);reveal()
 if(!preview)return
 let frame,game
 const originalTitle=document.title
 function route(){
  const target=games.find(g=>location.hash==='#play-'+g.n)
  if(frame){frame.remove();frame=null;document.documentElement.classList.remove('in-game');document.title=originalTitle}
  if(!target){
   if(game&&location.hash==='#idea-'+game.n)document.getElementById('idea-'+game.n)?.scrollIntoView({block:'start'})
   game=null;return
  }
  game=target
  const raw=atob(base64[game.n].body)
  const bytes=new Uint8Array(raw.length)
  for(let j=0;j<raw.length;j++)bytes[j]=raw.charCodeAt(j)
  const html=new TextDecoder().decode(bytes)
  frame=document.createElement('iframe');frame.id='player';frame.title=game.name;frame.allow='autoplay'
  frame.addEventListener('load',()=>frame?.focus(),{once:true})
  frame.srcdoc=html
  document.title=game.name+' · MutinyBIM ideas'
  document.documentElement.classList.add('in-game')
  document.body.append(frame)
 }
 window.addEventListener('message',e=>{
  if(frame&&e.source===frame.contentWindow&&e.data==='play-return-'+game.n)location.replace('#idea-'+game.n)
 })
 window.addEventListener('hashchange',route);route()
})()
