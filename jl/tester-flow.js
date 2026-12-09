/* Tester flow: on open, give one task at a time. When it's done, ask how it went
   (one tap, sent straight to the Tester Notes form), then give the next task. */
(function(){
  var ME=(window.JLme&&window.JLme())||'';
  if(!ME||ME==='Terence'||/[?&]embed=/.test(location.search))return;
  var SLUG=(location.pathname.split('/').pop()||'').replace('.html','');
  var FORM='https://docs.google.com/forms/d/e/1FAIpQLSdJoOckOjqxLZeR1F6zhx-sviSWDYioZ0SVKfzK-s6ruKrOKg/formResponse';
  var T=[
    ['host','Create a Link','creating a Link',1033659792,196946861],
    ['commpost','Post to your community','posting to your community',1255447233,1583105610],
    ['story','Post a story','posting a story',1224003821,1330976591],
    ['rsvp','Find something to do this weekend','finding something this weekend',877984843,1375394267],
    ['join','Find a new community to join','finding a community',1800078188,761716041],
    ['friend','Make a new friend','making a new friend',796215105,1010869367],
    ['venue','Find a venue to book','finding a venue',213017742,254992243],
    ['login','Log out and sign back in','logging out and back in',1237166587,1759641773]
  ];
  var KEY='jlq_'+SLUG,Q={r:{},end:0};
  try{Q=JSON.parse(localStorage.getItem(KEY))||Q}catch(e){}
  Q.r=Q.r||{};
  function save(){try{localStorage.setItem(KEY,JSON.stringify(Q))}catch(e){}}
  function first(){return ME.split(' ')[0]}
  function next(){for(var i=0;i<T.length;i++)if(!Q.r[T[i][0]])return i;return -1}
  function send(pairs){
    try{var fd=new URLSearchParams();fd.append('entry.1826321628',ME);fd.append('entry.831426949',ME);
      pairs.forEach(function(p){if(p[1])fd.append('entry.'+p[0],p[1])});
      fetch(FORM,{method:'POST',mode:'no-cors',body:fd}).catch(function(){});}catch(e){}
  }
  var css=document.createElement('style');
  css.textContent='#jlq{position:absolute;left:12px;right:12px;bottom:96px;z-index:60;background:var(--card,#fff);color:var(--ink,#111);border-radius:22px;padding:16px 16px 14px;box-shadow:0 12px 40px rgba(40,20,10,.22);font-family:Poppins,system-ui,sans-serif;transform:translateY(20px);opacity:0;transition:transform .28s ease,opacity .28s ease}'
   +'#jlq.on{transform:none;opacity:1}#jlq .k{font-size:12px;font-weight:600;color:#A5391C;letter-spacing:.2px}#jlq .t{font-size:17px;font-weight:700;line-height:1.25;margin:3px 0 12px}'
   +'#jlq .row{display:flex;gap:8px}#jlq button{font:inherit;cursor:pointer;border:0}#jlq .c{flex:1;height:42px;border-radius:21px;background:#F4EFEB;color:#111;font-size:14px;font-weight:600}'
   +'#jlq .go{width:100%;height:44px;border-radius:22px;background:#A5391C;color:#fff;font-size:14.5px;font-weight:700}#jlq .help{width:100%;margin-top:8px;height:36px;background:none;color:#A5391C;font-size:13px;font-weight:600}#jlq .x{position:absolute;top:10px;right:12px;background:none;color:#9A908A;font-size:13px;font-weight:600}'
   +'#jlq textarea{width:100%;box-sizing:border-box;min-height:80px;border-radius:14px;border:1px solid #E6DED8;padding:10px 12px;font:inherit;font-size:14px;margin-bottom:10px;background:transparent;color:inherit}'
   +'#jlqp{position:absolute;top:58px;left:50%;transform:translateX(-50%);z-index:59;background:#111;color:#fff;font:600 12px Poppins,system-ui,sans-serif;padding:6px 12px;border-radius:14px;white-space:nowrap;cursor:pointer;border:0;box-shadow:0 4px 14px rgba(0,0,0,.2)}'
   +':root[data-theme="dark"] #jlq .c{background:#2A2421;color:#EEE}';
  document.head.appendChild(css);
  var card,pill,cur=null,timer;
  function host(){return document.getElementById('phone')||document.body}
  function close(){if(card){var c=card;c.classList.remove('on');setTimeout(function(){c.remove()},280);card=null}}
  function show(html){close();card=document.createElement('div');card.id='jlq';card.innerHTML=html;host().appendChild(card);requestAnimationFrame(function(){requestAnimationFrame(function(){card&&card.classList.add('on')})});return card}
  function drawPill(){var i=next();if(pill)pill.remove();pill=null;if(i<0||Q.end)return;
    pill=document.createElement('button');pill.id='jlqp';pill.textContent=(i+1)+' of '+T.length+' · '+T[i][1];pill.onclick=function(){task(i,1)};host().appendChild(pill)}
  function task(i,again){
    if(i<0){return wrap()}
    var c=show('<button class="x" aria-label="Close">Later</button><div class="k">'+(again?'Your task':(i===0?'Thanks for helping, '+first()+' 🙏🏿':'Next up'))+'</div><div class="t">'+T[i][1]+'</div><button class="go">Let\'s go</button><button class="help">Can\'t figure it out? Show me</button>');
    c.querySelector('.go').onclick=close;c.querySelector('.help').onclick=function(){close();try{var k=T[i][0];window.JLgo&&window.JLgo(k);}catch(e){}};c.querySelector('.x').onclick=close;drawPill();
  }
  function ask(k){
    var i=T.findIndex(function(x){return x[0]===k});if(i<0||Q.r[k])return;cur=i;
    var c=show('<div class="k">'+(Object.keys(Q.r).length+1)+' of '+T.length+' done</div><div class="t">How was '+T[i][2]+'?</div><div class="row"><button class="c">Easy</button><button class="c">Okay</button><button class="c">Confusing</button></div>');
    [].forEach.call(c.querySelectorAll('.c'),function(b){b.onclick=function(){
      Q.r[k]=b.textContent;save();send([[T[i][3],b.textContent]]);
      var n=next();if(n<0)wrap();else task(n);}});
  }
  function wrap(){
    if(Q.end){drawPill();return}
    var c=show('<div class="k">All done 🙌🏿</div><div class="t">Anything else? What did you love, hate or find confusing?</div><textarea placeholder="Optional"></textarea><button class="go">Send</button>');
    c.querySelector('.go').onclick=function(){var v=c.querySelector('textarea').value.trim();if(v)send([[978987534,v]]);Q.end=1;save();
      show('<div class="k">Thank you, '+first()+'</div><div class="t">That helps us a ton. Keep playing around as long as you want.</div><button class="go">Close</button>').querySelector('.go').onclick=close;drawPill()};
  }
  window.JLdone=function(k){setTimeout(function(){ask(k)},700)};
  function start(){if(document.querySelector('.jlsplash')){timer=setTimeout(start,400);return}
    setTimeout(function(){var i=next();if(i<0)wrap();else task(i)},500)}
  setTimeout(start,800);
})();
