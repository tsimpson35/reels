#!/usr/bin/env python3
"""Build the mobile web prototype (web3.html) from the app prototype (profile-stuff.html).
Web = the 3.0 app, signed out: Open-in-app banner, no tab bar, one-sheet sign-in on any action.
Re-run after every app change so web always matches the app."""
import os
D=os.path.dirname(os.path.abspath(__file__))
s=open(os.path.join(D,'profile-stuff.html')).read()
s=s.replace('<title>JoinLinks · Erica</title>','<title>JoinLinks · Mobile web</title>',1)

LAYER=r'''
<style id="weblayer">
.side>*:not(#webside){display:none!important}#flowpick{display:none!important}
#webside{display:flex;flex-direction:column;gap:12px}
#webside h1{margin:0}#webside .wf{display:flex;flex-wrap:wrap;gap:8px}
#webside .wf button{padding:10px 14px;border-radius:18px;background:rgba(255,255,255,.08);color:inherit;font:600 14px Poppins,system-ui;border:0;cursor:pointer}
#webside .wf button.on{background:#C2542D;color:#fff}
body.webout .nav{display:none!important}
body.webout #view{padding-bottom:24px!important}
#webban{display:flex;align-items:center;gap:10px;padding:10px 14px;background:#1D1917;border-bottom:1px solid rgba(255,255,255,.08);position:relative;z-index:6}
#webban img{width:34px;height:34px;border-radius:9px}
#webban b{font-size:13.5px;display:block;color:#F3EEE9}#webban span{font-size:11.5px;color:#9A908A}
#webban a{margin-left:auto;background:#C2542D;color:#fff;font-weight:600;font-size:13px;padding:7px 14px;border-radius:16px;text-decoration:none}
.wsi h3{font-size:20px;font-weight:700;margin:2px 0 4px;color:#F3EEE9}.wsi p.s{font-size:14px;color:#A99D97;margin:0 0 16px;line-height:1.45}
.wsi .ph{display:flex;align-items:center;gap:10px;height:54px;padding:0 16px;border-radius:18px;background:#2A2523;margin-bottom:12px}
.wsi .ph b{color:#F3EEE9;font-size:16px}.wsi input{flex:1;background:none;border:0;outline:0;color:#F3EEE9;font:500 16px Poppins,system-ui}
.wsi .go{display:flex;align-items:center;justify-content:center;width:100%;height:52px;border-radius:26px;background:#C2542D;color:#fff;font:600 16px Poppins,system-ui;border:0}
.wsi .alt{flex:1;height:48px;border-radius:24px;font:600 14.5px Poppins,system-ui;border:0;display:flex;align-items:center;justify-content:center;gap:7px}.wsi .alts{display:flex;gap:10px;margin-top:10px}.wsi h3,.wsi p.s{text-align:center}.wsi .ph{justify-content:center}
.wsi .or{display:flex;align-items:center;gap:10px;color:#7A6F69;font-size:12.5px;margin:14px 0 4px}.wsi .or:before,.wsi .or:after{content:"";flex:1;height:1px;background:rgba(255,255,255,.1)}
.wsi .code{display:flex;gap:8px;justify-content:center;margin:6px 0 16px}.wsi .code span{width:44px;height:54px;border-radius:14px;background:#2A2523;display:flex;align-items:center;justify-content:center;font:700 22px Poppins;color:#F3EEE9}
.wsi .ck{display:flex;gap:10px;align-items:flex-start;font-size:13px;color:#B5ABA4;line-height:1.45;margin:4px 0 6px;text-align:left;background:none;border:0;padding:0}
.wsi .ck i{flex:0 0 22px;height:22px;border-radius:7px;border:1.5px solid #5A504B;display:flex;align-items:center;justify-content:center;margin-top:1px}
.wsi .ck.on i{background:#C2542D;border-color:#C2542D}.wsi .ck.on i:after{content:"";width:6px;height:11px;border:solid #fff;border-width:0 2.4px 2.4px 0;transform:rotate(45deg) translate(-1px,-1px)}
.wsi .tm{font-size:12px;color:#8A7F78;margin:0 0 14px 32px}.wsi .tm u{color:#E58A63;text-decoration:none}
</style>
<script>
(function(){
const W=window,ev=x=>W.__ev(x);W.WEBIN=false;document.body.classList.add('webout');
setInterval(()=>document.querySelectorAll('.jlsplash').forEach(e=>e.remove()),250);
// side panel
const side=document.querySelector('.side');
const FL=[['tix','Ticketed Link'],['rsvp','RSVP Link'],['comm','Community page'],['post','Shared feed post'],['prof','Someone\'s profile'],['home','Explore Links'],['emails','Guest emails']];
const ws=document.createElement('div');ws.id='webside';
ws.innerHTML=`<a href="https://joinlinks-hub.vercel.app/#/designs" style="display:inline-flex;align-items:center;gap:6px;align-self:flex-start;padding:8px 14px;border-radius:18px;background:rgba(255,255,255,.08);color:inherit;font-weight:600;font-size:14px;text-decoration:none">&larr; Back to Hub</a>
<h1><img src="logo.png" alt="">JoinLinks <span style="font-size:12px;background:#A5391C;color:#fff;padding:3px 8px;border-radius:12px;vertical-align:middle">Mobile web</span></h1>
<p>joinlinks.app on a phone, signed out, like someone tapping a link from IG, a text or a group chat. It is the same 3.0 app. The one sign-in sheet shows up the moment you RSVP, join, save, message, like or pay, then drops you right back into what you tapped.</p>
<div class="lbl">Start from</div><div class="wf" id="wflows">${FL.map(([k,n])=>`<button data-wf="${k}">${n}</button>`).join('')}</div>
<div class="wf"><button id="wreset">Sign out / start over</button><a href="profile-stuff.html" style="padding:10px 14px;border-radius:18px;background:rgba(255,255,255,.08);color:inherit;font:600 14px Poppins;text-decoration:none">Open the app prototype</a></div>
<p style="font-size:13px;opacity:.7">Built from the app prototype, so every app change shows up here too.</p>`;
side&&side.prepend(ws);
function flow(k){if(k==='emails'){location.href='guest-emails.html';return;}
 ev(`closeSheet();stack=[['home']];(function(k){const t=S.events.find(x=>x.tiers&&!x.hostedByMe&&!x.past),r=S.events.find(x=>!x.tiers&&!x.hostedByMe&&!x.past),c=S.comms.find(x=>!x.mine&&!x.joined)||S.comms[0],p=S.posts[0];
  if(k==='tix'&&t)go('event',t.id);else if(k==='rsvp'&&r)go('event',r.id);else if(k==='comm'&&c)go('community',c.id);else if(k==='post'&&p)go('postv',p.id);else if(k==='prof')go('profile','dee');else render();})('${k}')`);
 ws.querySelectorAll('[data-wf]').forEach(b=>b.classList.toggle('on',b.dataset.wf===k));}
ws.addEventListener('click',e=>{const b=e.target.closest('[data-wf]');if(b)flow(b.dataset.wf);if(e.target.id==='wreset'){W.WEBIN=false;document.body.classList.add('webout');flow('tix');}});
// open-in-app banner on every screen while signed out
setInterval(()=>{const v=document.getElementById('view');if(!v)return;const b=document.getElementById('webban');if(W.WEBIN){b&&b.remove();return;}if(b&&b.parentNode===v)return;b&&b.remove();const d=document.createElement('div');d.id='webban';d.innerHTML='<img src="appicon.png" onerror="this.src=\'logo.png\'" alt=""><div><b>JoinLinks</b><span>Open in the app for the full thing</span></div><a href="#" onclick="return false">Open</a>';v.prepend(d);},300);
// gate actions
const GA=new Set(['going','goingall','rsvpopen','rsvppick','join','joinask','creatorjoin','save','vsave','csave','like','cmlike','friend','follow','msgreact','storylike','newmsg','pay','comments','storysend']);
const GG=new Set(['thread','inbox','create','plus','hosting']);
const VERB={going:'RSVP',goingall:'RSVP',rsvpopen:'RSVP',rsvppick:'RSVP',join:'join the community',joinask:'join the community',creatorjoin:'join',save:'save this',vsave:'save this venue',csave:'save this',like:'like this',cmlike:'like this',friend:'add friends',follow:'follow',msgreact:'react',storylike:'like this',newmsg:'message',pay:'get your tickets',comments:'see the replies',storysend:'reply',thread:'get in the chat',inbox:'see your messages',create:'post',plus:'post',hosting:'host',me:'see your profile'};
W.addEventListener('click',e=>{if(W.WEBIN)return;if(e.target.closest&&e.target.closest('#sh .wsi'))return;const t=e.target.closest&&e.target.closest('#screen [data-act],#screen [data-go]');if(!t)return;const a=t.dataset.act,g=t.dataset.go;let why=null;
 if(a&&GA.has(a))why=a;else if(g&&GG.has(g))why=g;else if(g==='profile'&&t.dataset.id==='me')why='me';
 if(!why)return;e.preventDefault();e.stopImmediatePropagation();W.__wp=t;W.__ww=why;step1();},true);
const sh=h=>ev('sheet('+JSON.stringify('<div class="wsi">'+h+'</div>')+')');
const ICA='<svg width="18" height="18" viewBox="0 0 24 24" fill="#fff"><path d="M16.4 12.6c0-2.4 2-3.6 2.1-3.6-1.1-1.7-2.9-1.9-3.5-1.9-1.5-.2-2.9.9-3.7.9-.8 0-1.9-.9-3.2-.8-1.6 0-3.1 1-4 2.4-1.7 3-.4 7.4 1.2 9.8.8 1.2 1.8 2.5 3 2.4 1.2 0 1.7-.8 3.1-.8 1.5 0 1.9.8 3.2.8 1.3 0 2.2-1.2 3-2.4.9-1.4 1.3-2.7 1.3-2.8 0 0-2.5-1-2.5-4zM14 5.4c.7-.8 1.1-1.9 1-3-1 0-2.1.7-2.8 1.5-.6.7-1.2 1.8-1 2.9 1.1.1 2.1-.6 2.8-1.4z"/></svg>';
function step1(){const v=VERB[W.__ww]||'keep going';sh(`<h3 style="text-align:center">What's your number?</h3><p class="s" style="text-align:center">We'll text you a code to ${v}. No password.</p><label class="ph"><b>+1</b><input id="wphone" type="tel" inputmode="tel" autocomplete="tel" placeholder="(555) 123-4567"></label><button class="go" id="wgo1">Continue</button><div class="or">or</div><div class="alts"><button class="alt" id="wapple" style="background:#000;color:#fff;box-shadow:inset 0 0 0 1px rgba(255,255,255,.18)">${ICA}Apple</button><button class="alt" id="wgoog" style="background:#2A2523;color:#F3EEE9;box-shadow:inset 0 0 0 1px rgba(255,255,255,.1)"><svg width="16" height="16" viewBox="0 0 24 24"><path fill="#EA4335" d="M12 10.2v3.9h5.5c-.2 1.3-1.6 3.9-5.5 3.9-3.3 0-6-2.7-6-6.1s2.7-6.1 6-6.1c1.9 0 3.1.8 3.8 1.5l2.6-2.5C16.8 3.3 14.6 2.4 12 2.4 6.7 2.4 2.4 6.7 2.4 12s4.3 9.6 9.6 9.6c5.5 0 9.2-3.9 9.2-9.4 0-.6-.1-1.1-.2-1.6H12z"/></svg>Google</button></div>`);setTimeout(()=>document.getElementById('wphone')?.focus(),80);}
function step2(ph){W.__wph=(ph&&ph.trim())||'(310) 555-0142';sh(`<h3 style="text-align:center">Enter the code</h3><p class="s" style="text-align:center">Sent to ${W.__wph} · <u style="color:#E58A63;text-decoration:none;cursor:pointer" id="wedit">Edit</u></p><div class="code" id="wcode">${'<span></span>'.repeat(6)}</div><p class="s" style="text-align:center;font-size:12.5px;margin:0">It fills in from the text on its own.</p>`);const d='482913';[...d].forEach((n,i)=>setTimeout(()=>{const s=document.querySelectorAll('#wcode span')[i];if(s)s.textContent=n;if(i===5)setTimeout(step3,450);},500+i*110));}
const DONE={join:'Go to the group chat',joinask:'Go to the group chat',thread:'Open the Link chat',going:'RSVP',goingall:'RSVP',rsvpopen:'RSVP',rsvppick:'RSVP',pay:'Get my tickets'};
function step3(){const v=VERB[W.__ww]||'keep going';const btn=DONE[W.__ww]||(v.charAt(0).toUpperCase()+v.slice(1));sh(`<h3 style="text-align:center">Last thing</h3><p class="s" style="text-align:center">Pick a name people see in the chat.</p><div style="font-size:13px;color:#A79C94;margin:0 0 6px 2px">Your name <span style="color:#E58A63">*</span></div><label class="ph"><input id="wname" autocomplete="given-name" placeholder="First name"></label><button class="ck on" id="wck"><i></i><span>Text me updates. Msg rates apply, reply STOP to opt out. <u style="color:#E58A63;text-decoration:none">Terms</u> · <u style="color:#E58A63;text-decoration:none">Privacy</u></span></button><div style="height:14px"></div><button class="go" id="wgo3">${btn}</button>`);setTimeout(()=>document.getElementById('wname')?.focus(),80);}
function notif(t){const sc=document.getElementById('screen');if(!sc)return;let n=document.getElementById('wnotif');if(!n){n=document.createElement('div');n.id='wnotif';n.style.cssText='position:absolute;left:10px;right:10px;top:10px;z-index:400;background:rgba(40,36,34,.96);backdrop-filter:blur(14px);border-radius:20px;padding:12px 14px;font:13px/1.4 Poppins,system-ui;color:#F3EEE9;box-shadow:0 10px 30px rgba(0,0,0,.4);transform:translateY(-140%);transition:transform .45s cubic-bezier(.2,.8,.2,1)';sc.appendChild(n);}n.innerHTML='<div style="display:flex;justify-content:space-between;font-size:11.5px;color:#A99D97;margin-bottom:3px"><b style="color:#F3EEE9">Messages</b><span>now</span></div><b>JoinLinks</b><br>'+t;requestAnimationFrame(()=>n.style.transform='translateY(0)');setTimeout(()=>n.style.transform='translateY(-140%)',5200);}
function finish(){W.__won=document.getElementById('wck')?.classList.contains('on');const n=(document.getElementById('wname')?.value||'').trim()||'Erica';W.WEBIN=true;document.body.classList.remove('webout');document.getElementById('webban')?.remove();
 ev(`closeSheet();S.buyName=${JSON.stringify(n)};S.buyPhone=${JSON.stringify(W.__wph)};S.buyEmail='';render();`);
 const t=W.__wp,w=W.__ww;const on=W.__won;if(on)setTimeout(()=>notif(w==='join'||w==='joinask'?"You're in! The group chat is jumpin, get the app so you can tap in: getjoinlinks.pages.dev":"You're in! We'll text you the address and any changes. Get the app: getjoinlinks.pages.dev"),1600);
 if(w==='pay'){ev(`S.infoOpen=true;render();say('Add your email so your tickets have somewhere to go')`);return;}
 const sel=t?(t.dataset.act?`[data-act="${t.dataset.act}"]`:`[data-go="${t.dataset.go}"]`)+(t.dataset.id?`[data-id="${t.dataset.id}"]`:''):null;setTimeout(()=>{const n=sel&&document.querySelector('#screen '+sel);if(n)n.click();else ev(`say("You're in")`);},160);}
document.addEventListener('click',e=>{const id=e.target.closest&&e.target.closest('button')?.id;if(!id)return;
 if(id==='wgo1'){const ph=document.getElementById('wphone');if(ph&&ph.value.replace(/\D/g,'').length<10){ph.parentNode.style.boxShadow='inset 0 0 0 1.5px #C2542D';ph.focus();return;}step2(ph?.value);} if(id==='wapple'||id==='wgoog'){step3();} if(id==='wgo3'){const f=document.getElementById('wname');if(f&&!f.value.trim()){f.parentNode.style.boxShadow='inset 0 0 0 1.5px #C2542D';f.focus();return;}finish();} if(id==='wck'){e.target.closest('button').classList.toggle('on');}if(e.target.id==='wedit'){step1();}},true);
setTimeout(()=>flow(new URLSearchParams(location.search).get('flow')||'tix'),1200);
})();
</script>
'''
i=s.rfind('</body>')
s=(s[:i]+LAYER+s[i:]) if i>0 else s+LAYER
open(os.path.join(D,'web3.html'),'w').write(s)
print('web3.html built',len(s))
