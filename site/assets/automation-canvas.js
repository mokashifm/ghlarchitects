(function(){
  var host=document.getElementById('automation-canvas');
  if(!host||host.shadowRoot) return;
  var root=host.attachShadow({mode:'open'});
  root.innerHTML=`<style>
/* Layout: one wide workflow-builder canvas that plays a sequence of automations. Camera starts on the trigger, then zooms out to reveal each full tree. */
:host{display:block;width:100%;
  --page:#F3F3FE; --ink:#0A1551; --muted:#6C73A8;
  --canvas:#F7F7FD; --dot:#D9DCF0; --card:#ffffff; --edge:#E3E5F5; --line:#B9BEDD;
  --bar:#ffffff; --accent:#0075E3; --accent-soft:#E6F2FF; --shadow:0 1px 2px rgba(20,30,50,.07);
  --ic-trigger:#e3f6ea; --fg-trigger:#1f9d55;
  --ic-action:#e6edfd; --fg-action:#2f5bea;
  --ic-if:#efe8fd; --fg-if:#7a4ce0;
  --ic-wait:#fdf0dc; --fg-wait:#c27a0e;
  --ic-msg:#e0f5f1; --fg-msg:#12957f;
  --run:#4cc88a; --run-soft:#d3f5e2; --run-ring:#9fe3bc;
  --font:"Figtree",system-ui,-apple-system,"Segoe UI",Roboto,sans-serif;
}

*{box-sizing:border-box}
:host{color:var(--ink);font-family:var(--font)}
[hidden]{display:none!important}
.wrap{max-width:1120px;margin:0 auto;display:flex;flex-direction:column;gap:14px}
.intro{display:flex;justify-content:space-between;align-items:flex-end;gap:16px;flex-wrap:wrap}
.intro h1{margin:0;font-size:clamp(20px,3.2vw,28px);font-weight:600;letter-spacing:-.01em;text-wrap:balance;max-width:26ch;line-height:1.2}
.intro p{margin:6px 0 0;color:var(--muted);font-size:13.5px;max-width:52ch;line-height:1.5}
button{font-family:var(--font)}
button.replay{font-weight:500;font-size:13px;color:var(--accent);background:var(--accent-soft);border:1px solid transparent;border-radius:8px;padding:8px 14px;cursor:pointer}
button.replay:hover{border-color:var(--accent)}
.chips{display:flex;gap:8px;flex-wrap:wrap;justify-content:center}
button.chip{font-weight:600;font-size:13.5px;color:var(--muted);background:var(--card);border:1px solid var(--edge);border-radius:999px;padding:6px 12px;cursor:pointer}
button.chip:hover{border-color:var(--accent);color:var(--ink)}
button.chip.on{background:var(--accent-soft);color:var(--accent);border-color:transparent}
button:focus-visible{outline:2px solid var(--accent);outline-offset:2px}

.builder{border:1px solid var(--edge);border-radius:12px;overflow:hidden;background:var(--bar);box-shadow:0 8px 30px rgba(20,30,50,.08)}
.top{display:flex;align-items:center;gap:12px;padding:10px 14px;border-bottom:1px solid var(--edge);font-size:13px;min-width:0}
.top .back{display:flex;align-items:center;gap:8px;font-weight:500;white-space:nowrap}
.top .title{flex:1;text-align:center;font-size:14px;font-weight:500;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;min-width:0}
.top .saved{background:var(--accent);color:#fff;opacity:.55;border-radius:8px;padding:7px 14px;font-weight:500;font-size:13px}
.tabs{display:flex;align-items:center;gap:22px;padding:0 14px;border-bottom:1px solid var(--edge);font-size:13px;color:var(--muted);min-width:0}
.tabs .tab{padding:11px 0;white-space:nowrap}
.tabs .tab.on{color:var(--accent);border-bottom:2px solid var(--accent);font-weight:500}
.tabs .sp{flex:1}
.tabs .test{white-space:nowrap;background:var(--accent-soft);color:var(--accent);border-radius:8px;padding:6px 12px;font-weight:500}
.tabs .pub{display:flex;align-items:center;gap:8px;color:var(--ink)}
.sw{width:34px;height:20px;border-radius:20px;background:var(--accent);position:relative}
.sw::after{content:"";position:absolute;right:3px;top:3px;width:14px;height:14px;border-radius:50%;background:#fff}

.viewport{position:relative;aspect-ratio:16/10;max-height:680px;min-height:420px;width:100%;background-color:var(--canvas);
  background-image:radial-gradient(var(--dot) 1px,transparent 1px);background-size:20px 20px;overflow:hidden}
.stage{position:absolute;inset:0;transition:opacity .5s}
.stage.fade{opacity:0}
.world{position:absolute;left:0;top:0;transform-origin:0 0}
svg.edges{position:absolute;left:0;top:0;overflow:visible;pointer-events:none}
svg.edges path{fill:none;stroke:var(--line);stroke-width:1.6;stroke-linejoin:round;stroke-dasharray:1;stroke-dashoffset:1;transition:stroke-dashoffset .45s ease}
svg.edges path.show{stroke-dashoffset:0}
.pulse{fill:var(--run);stroke:#fff;stroke-width:1.5;filter:drop-shadow(0 0 4px var(--run))}
svg.edges path.ran{stroke:var(--run);stroke-width:2}

.node{position:absolute;height:54px;display:flex;align-items:center;gap:10px;padding:0 12px;background:var(--card);
  border:1px solid var(--edge);border-radius:8px;box-shadow:var(--shadow);opacity:0;transform:translateY(8px) scale(.96);
  transition:opacity .35s ease,transform .35s ease,border-color .25s,box-shadow .25s}
.node.show{opacity:1;transform:none}
.node.active{border-color:var(--run-ring);box-shadow:0 0 0 2px var(--run-ring),0 0 0 5px var(--run-soft),var(--shadow)}
.node.t-trigger.active::after{content:"Entered";position:absolute;left:8px;top:-10px;font-size:9.5px;font-weight:500;color:var(--accent);background:var(--accent-soft);border:1px solid var(--accent);border-radius:5px;padding:1px 6px;line-height:1.3}
.node .ic{flex:none;width:32px;height:32px;border-radius:8px;display:grid;place-items:center}
.node .ic svg{width:18px;height:18px;stroke:currentColor;fill:none;stroke-width:1.9;stroke-linecap:round;stroke-linejoin:round}
.node .tx{min-width:0;line-height:1.2}
.node .k{font-size:10.5px;letter-spacing:.06em;text-transform:uppercase;color:var(--muted);font-weight:500}
.node .n{font-size:13.5px;font-weight:500;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.node.pill{border-radius:20px;justify-content:center;padding:0 12px;height:32px}
.node.pill .n{font-size:12.5px;color:var(--muted)}
.node.branch{border-color:var(--fg-if)}
.node.branch .n{color:var(--fg-if)}
.t-trigger .ic{background:var(--ic-trigger);color:var(--fg-trigger)}
.t-action .ic,.t-tag .ic,.t-user .ic{background:var(--ic-action);color:var(--fg-action)}
.t-if .ic{background:var(--ic-if);color:var(--fg-if)}
.t-wait .ic{background:var(--ic-wait);color:var(--fg-wait)}
.t-ai .ic{background:#FCE7F3;color:#E5329E}.t-call .ic{background:#FFEBDD;color:#FF6100}
.t-sms .ic,.t-email .ic{background:var(--ic-msg);color:var(--fg-msg)}
.plus{position:absolute;width:18px;height:18px;border-radius:50%;background:var(--card);border:1px solid var(--line);
  display:grid;place-items:center;font-size:13px;line-height:1;color:var(--muted);opacity:0;transition:opacity .3s}
.plus.show{opacity:1}

.zoom{position:absolute;left:14px;bottom:14px;display:flex;flex-direction:column;background:var(--card);border:1px solid var(--edge);
  border-radius:8px;box-shadow:var(--shadow);font-size:12px;color:var(--muted);overflow:hidden;z-index:2}
.zoom div{width:40px;height:34px;display:grid;place-items:center}
.zoom div+div{border-top:1px solid var(--edge)}
.zoom .pc{color:var(--ink);font-weight:500;font-variant-numeric:tabular-nums}
.mini{position:absolute;right:14px;bottom:14px;background:var(--card);border:1px solid var(--edge);border-radius:8px;box-shadow:var(--shadow);padding:6px;z-index:2}
.mini canvas{display:block;width:132px;height:84px}

.builder.narrow .tabs .hide-s{display:none}
.builder.narrow .tabs{gap:16px}
@media (max-width:640px){
  .tabs .hide-s{display:none}
  .tabs{gap:16px}
  .top .back span{display:none}
  .zoom{left:8px;bottom:8px}.mini{right:8px;bottom:8px}
  .mini canvas{width:96px;height:62px}
  .viewport{aspect-ratio:4/5}
}
.note{color:var(--muted);font-size:12.5px;margin:0}
@media (prefers-reduced-motion:reduce){.node,.plus,svg.edges path,.stage{transition:none}}
</style><div class="wrap">
  <div class="chips" id="chips" role="tablist" aria-label="Automations"></div>

  <div class="builder" id="builder" aria-label="Animated automation workflow">
    <div class="top">
      <div class="back"><svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M19 12H5M12 19l-7-7 7-7"/></svg><span>Workflows list</span></div>
      <div class="title"><span id="wtitle"></span> &#9998;</div>
      <div class="saved">Saved</div>
    </div>
    <div class="tabs">
      <div class="tab on">Builder</div><div class="tab">Settings</div>
      <div class="tab hide-s">Enrollment history</div><div class="tab hide-s">Execution logs</div>
      <div class="sp"></div>
      <div class="test hide-s">Test workflow</div>
      <div class="pub"><span>Draft</span><span class="sw"></span><span>Publish</span></div>
    </div>
    <div class="viewport" id="vp">
      <div class="stage" id="stage"><div class="world" id="world"><svg class="edges" id="edges"></svg></div></div>
      <div class="zoom"><div>+</div><div class="pc" id="pc">100%</div><div>&minus;</div><div><svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><path d="M4 9V4h5M20 9V4h-5M4 15v5h5M20 15v5h-5"/></svg></div></div>
      <div class="mini"><canvas id="mm" width="264" height="168"></canvas></div>
    </div>
  </div>
</div>

`;

(function(){
  var NW=184, NH=54, STEP=92, PAD=40, GAPX=26, PH=32, POFF=11;
  var ICONS={
    trigger:'<path d="M13 2L4 14h7l-1 8 9-12h-7z"/>',
    action:'<path d="M12 5v14M5 12h14"/>',
    tag:'<path d="M20 12l-8 8-9-9V3h8z"/><circle cx="7.5" cy="7.5" r="1"/>',
    user:'<circle cx="12" cy="8" r="4"/><path d="M4 21c0-4 4-6 8-6s8 2 8 6"/>',
    if:'<path d="M6 3v6a4 4 0 004 4h4a4 4 0 014 4v4M6 3H3m3 0h3"/>',
    wait:'<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
    sms:'<path d="M21 12a8 8 0 01-11.5 7.2L3 21l1.8-5.5A8 8 0 1121 12z"/>',
    email:'<rect x="3" y="5" width="18" height="14" rx="2"/><path d="M3 7l9 6 9-6"/>',
    ai:'<path d="M12 3l1.8 4.7L18.5 9.5l-4.7 1.8L12 16l-1.8-4.7L5.5 9.5l4.7-1.8z"/><path d="M19 15l.8 2.2L22 18l-2.2.8L19 21l-.8-2.2L16 18l2.2-.8z"/>',
    call:'<path d="M22 16.9v3a2 2 0 01-2.2 2 19.8 19.8 0 01-8.6-3.1 19.5 19.5 0 01-6-6A19.8 19.8 0 012.1 4.2 2 2 0 014.1 2h3a2 2 0 012 1.7c.1.9.4 1.8.7 2.7a2 2 0 01-.5 2.1L8 9.8a16 16 0 006 6l1.3-1.3a2 2 0 012.1-.4c.9.3 1.8.6 2.7.7a2 2 0 011.7 2z"/>'
  };

  /* ---------- SCENES: edit labels here ---------- */
  // N(type, kind, name, children, branchLabel)
  function N(t,k,n,kids,b){ return {t:t,k:k,n:n,kids:kids||[],b:b}; }
  function chain(list,tail){ // list of [t,k,n]; tail = children of the last node
    var head=null,last=null;
    list.forEach(function(x){ var nd=N(x[0],x[1],x[2]); if(last) last.kids=[nd]; else head=nd; last=nd; });
    if(tail) last.kids=tail; return head;
  }
  function END(name,b){ var e=N('end','',name||'Workflow complete',[],b); e.pill=true; return e; }
  function withB(node,b){ node.b=b; return node; }

  function leadScene(){
    var sources=['Facebook','Google','Referral','Website','Walk-in','Event'], kids=[];
    sources.forEach(function(s,i){
      var items=[['tag','Action','Tag: '+s],['sms','Send SMS','Instant text'],['wait','Wait','Wait 2 days'],['sms','Send SMS','Follow-up text']];
      var split=(i===1||i===3);
      if(i===sources.length-1) items=items.slice(0,2);
      if(split){
        items.push(['if','If / Else','Replied?']);
        kids.push(chain(items,[withB(chain([['email','Send email','Reminder email']],[END()]),'No'),withB(END('Goal met'),'Yes')]));
      } else kids.push(chain(items,[END()]));
    });
    var root=chain([['trigger','Trigger','Form submitted'],['action','Action','Update contact'],['wait','Wait','Wait 5 minutes'],['if','If / Else','Lead source?']],kids);
    kids.forEach(function(k,i){ k.b=sources[i]; });
    root.alt=N('trigger','Trigger','Tag added');
    return {title:'New lead follow-up',root:root,pulses:6};
  }

  var SCENES=[
    {title:'New lead follow-up',chip:'Lead follow-up',build:leadScene},
    {title:'Appointment booking and reminders',chip:'Appointments and reminders',build:function(){
      var root=chain([['trigger','Trigger','Appointment booked'],['tag','Action','Tag: booked'],['sms','Send SMS','Confirmation text'],
        ['email','Send email','Confirmation and invite'],['wait','Wait','Until 24 hours before'],['sms','Send SMS','24-hour reminder'],
        ['email','Send email','24-hour reminder'],['wait','Wait','Until 2 hours before'],['sms','Send SMS','2-hour reminder'],
        ['wait','Wait','Until appointment ends'],['if','If / Else','Appointment status?']],[
        withB(chain([['tag','Action','Tag: showed'],['wait','Wait','Wait 1 day'],['sms','Send SMS','Thank you and review request']],[END()]),'Showed'),
        withB(chain([['tag','Action','Tag: no-show'],['sms','Send SMS','Sorry we missed you'],['email','Send email','Rebook link'],['wait','Wait','Wait 2 days'],['if','If / Else','Rebooked?']],[
          withB(END('Goal met'),'Yes'),withB(chain([['sms','Send SMS','Last nudge']],[END()]),'No')]),'No-show'),
        withB(chain([['tag','Action','Tag: cancelled'],['sms','Send SMS','Reschedule link']],[END()]),'Cancelled'),
        withB(chain([['action','Action','Update appointment'],['action','Action','Restart reminders']],[END('Re-enter workflow')]),'Rescheduled')]);
      return {title:'Appointment booking and reminders',root:root,pulses:5};
    }},
    {title:'Email nurture campaign',chip:'Email nurture',build:function(){
      var root=chain([['trigger','Trigger','Tag added: subscriber'],['email','Send email','Welcome email'],['wait','Wait','Wait 1 day'],
        ['email','Send email','Value email'],['wait','Wait','Wait 2 days'],['email','Send email','Case study'],['wait','Wait','Wait 2 days'],['if','If / Else','Engagement?']],[
        withB(chain([['tag','Action','Tag: hot lead'],['user','Internal','Notify sales team'],['action','Action','Create opportunity'],['sms','Send SMS','Book a call text']],[END()]),'Clicked'),
        withB(chain([['wait','Wait','Wait 3 days'],['email','Send email','Offer email'],['wait','Wait','Wait 2 days'],['if','If / Else','Booked?']],[
          withB(END('Goal met'),'Yes'),withB(chain([['email','Send email','Last chance email']],[END()]),'No')]),'Opened'),
        withB(chain([['email','Send email','Resend, new subject'],['wait','Wait','Wait 3 days'],['sms','Send SMS','Quick check-in'],['tag','Action','Tag: cold']],[END('Move to reactivation')]),'No open')]);
      return {title:'Email nurture campaign',root:root,pulses:5};
    }},
    {title:'Missed-call text back',chip:'Missed-call text back',build:function(){
      var reply=function(name){ return chain([['wait','Wait','Wait for reply'],['if','If / Else','Replied?']],[
        withB(chain([['tag','Action','Tag: needs callback'],['user','Internal','Notify owner']],[END()]),'Yes'),
        withB(chain([['wait','Wait','Wait 1 hour'],['action','Task','Create call-back task']],[END()]),'No')]); };
      var root=chain([['trigger','Trigger','Missed call'],['wait','Wait','Wait 1 minute'],['if','If / Else','Contact exists?']],[
        withB(chain([['action','Action','Create contact'],['sms','Send SMS','We missed your call, how can we help?']],[reply()]),'New caller'),
        withB(chain([['sms','Send SMS','Sorry we missed you, how can we help?']],[reply()]),'Existing contact')]);
      return {title:'Missed-call text back',root:root,pulses:5};
    }},
    {title:'Review requests',chip:'Review requests',build:function(){
      var root=chain([['trigger','Trigger','Job marked complete'],['wait','Wait','Wait 1 day'],['sms','Send SMS','Review request'],['wait','Wait','Wait 2 days'],['if','If / Else','Review link clicked?']],[
        withB(chain([['tag','Action','Tag: review pending'],['wait','Wait','Wait 2 days'],['if','If / Else','Review posted?']],[
          withB(chain([['tag','Action','Tag: promoter']],[END()]),'Yes'),withB(chain([['email','Send email','Gentle reminder']],[END()]),'No')]),'Clicked'),
        withB(chain([['email','Send email','Review request email'],['wait','Wait','Wait 3 days'],['sms','Send SMS','Final reminder']],[END()]),'Not clicked'),
        withB(chain([['user','Internal','Notify manager'],['sms','Send SMS','Private feedback link']],[END()]),'Unhappy')]);
      return {title:'Review requests',root:root,pulses:5};
    }},
    {title:'AI voice agent call handling',chip:'AI voice agent',build:function(){
      var root=chain([['call','Trigger','Inbound call'],['ai','AI voice agent','Answers and qualifies'],['if','If / Else','Caller intent?']],[
        withB(chain([['ai','AI voice agent','Checks calendar'],['action','Action','Book appointment'],['sms','Send SMS','Booking confirmation']],[END('Goal met')]),'Book'),
        withB(chain([['ai','AI voice agent','Answers from FAQs'],['action','Action','Log call summary']],[END()]),'Question'),
        withB(chain([['call','Action','Transfer to team'],['user','Internal','Notify owner']],[END()]),'Urgent'),
        withB(chain([['action','Action','Log voicemail'],['sms','Send SMS','Text back'],['action','Task','Create call-back task']],[END()]),'Hung up')]);
      return {title:'AI voice agent call handling',root:root,pulses:4};
    }},
    {title:'AI chatbot lead qualification',chip:'AI chatbot',build:function(){
      var root=chain([['trigger','Trigger','Instagram DM'],['ai','Conversation AI','Greets and asks questions'],['action','Action','Save answers to contact'],['if','If / Else','Qualified?']],[
        withB(chain([['action','Action','Create opportunity'],['ai','Conversation AI','Sends booking link'],['wait','Wait','Wait 1 hour'],['if','If / Else','Booked?']],[
          withB(chain([['user','Internal','Notify sales team']],[END('Goal met')]),'Yes'),withB(chain([['sms','Send SMS','Booking reminder']],[END()]),'No')]),'Yes'),
        withB(chain([['tag','Action','Tag: nurture'],['email','Send email','Add to nurture']],[END()]),'Not yet'),
        withB(chain([['user','Internal','Assign to team member'],['sms','Send SMS','Human follows up']],[END()]),'Unsure')]);
      root.alt=N('trigger','Trigger','Website chat');
      return {title:'AI chatbot lead qualification',root:root,pulses:4};
    }},
    {title:'Abandoned checkout recovery',chip:'Abandoned checkout',build:function(){
      var root=chain([['trigger','Trigger','Checkout started'],['wait','Wait','Wait 1 hour'],['if','If / Else','Purchased?']],[
        withB(chain([['tag','Action','Tag: customer'],['email','Send email','Thank you and receipt']],[END('Goal met')]),'Yes'),
        withB(chain([['sms','Send SMS','Finish your order'],['email','Send email','Your cart is waiting'],['wait','Wait','Wait 1 day'],['if','If / Else','Purchased?']],[
          withB(END('Goal met'),'Yes'),
          withB(chain([['email','Send email','Limited-time discount'],['wait','Wait','Wait 2 days'],['sms','Send SMS','Last reminder'],['tag','Action','Tag: lost checkout']],[END()]),'No')]),'No')]);
      return {title:'Abandoned checkout recovery',root:root,pulses:4};
    }},
    {title:'Old lead reactivation',chip:'Lead reactivation',build:function(){
      var root=chain([['trigger','Trigger','Added to reactivation list'],['sms','Send SMS','Still interested?'],['wait','Wait','Wait 2 days'],['if','If / Else','Replied?']],[
        withB(chain([['ai','Conversation AI','Handles the reply'],['if','If / Else','Interested?']],[
          withB(chain([['action','Action','Create opportunity'],['sms','Send SMS','Booking link']],[END('Goal met')]),'Yes'),
          withB(chain([['tag','Action','Tag: not interested'],['action','Action','Unsubscribe from list']],[END()]),'No')]),'Yes'),
        withB(chain([['email','Send email','Special offer'],['wait','Wait','Wait 3 days'],['sms','Send SMS','Final check-in'],['tag','Action','Tag: cold']],[END()]),'No')]);
      return {title:'Old lead reactivation',root:root,pulses:4};
    }},
    {title:'New client onboarding',chip:'Client onboarding',build:function(){
      var root=chain([['trigger','Trigger','Payment received'],['action','Action','Create sub-account'],['action','Action','Load snapshot'],['email','Send email','Welcome and login details'],
        ['action','Task','Create onboarding tasks'],['wait','Wait','Wait 1 day'],['if','If / Else','Onboarding form done?']],[
        withB(chain([['user','Internal','Notify account manager'],['sms','Send SMS','Book kickoff call']],[END('Goal met')]),'Yes'),
        withB(chain([['sms','Send SMS','Form reminder'],['wait','Wait','Wait 2 days'],['if','If / Else','Form done?']],[
          withB(END('Goal met'),'Yes'),withB(chain([['user','Internal','Account manager calls']],[END()]),'No')]),'No')]);
      return {title:'New client onboarding',root:root,pulses:4};
    }}
  ];

  /* ---------- layout ---------- */
  var vp=root.getElementById('vp'), stage=root.getElementById('stage'), world=root.getElementById('world'),
      svg=root.getElementById('edges'), pc=root.getElementById('pc'), wtitle=root.getElementById('wtitle'),
      chipsEl=root.getElementById('chips'), builderEl=root.getElementById('builder'), mm=root.getElementById('mm'), mctx=mm.getContext('2d');
  var NS='http://www.w3.org/2000/svg';
  var reduce=window.matchMedia&&window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var nodes=[],edges=[],emap={},leaves=[],W=0,H=0,maxLevel=0,dot=null,sceneIdx=0,sceneDef=null;
  var vw=0,vh=0,sFit=.3,start=0,lastT=0,raf=0,pulses=[],colors={},T_REVEAL=0,T_PULSE=0,T_TOTAL=0,T_FADE=0,gen=0;
  var REVEAL0=.4, DT=.42, PULSE_SPEED=620;

  function expandBranches(spec){ // turn a branch label into its own small node
    spec.kids=spec.kids.map(function(k){
      k=expandBranches(k);
      if(k.b){ var br={t:'branch',k:'',n:k.b,pill:true,kids:[k]}; k.b=null; return br; }
      return k;
    });
    return spec;
  }
  function slot(s){ return (s.pill?(s.t==='end'?150:Math.max(92,s.n.length*8+34)):NW)+GAPX; }
  function span(s){ if(!s.kids.length) return s.w=slot(s); var sum=0; s.kids.forEach(function(k){ sum+=span(k); }); return s.w=Math.max(slot(s),sum); }
  function place(s,left,depth,parent){
    var id=nodes.length, nw=s.pill?(s.t==='end'?150:Math.max(92,s.n.length*8+34)):NW;
    var node={id:id,type:s.t,kind:s.k,name:s.n,pill:!!s.pill,w:nw,h:s.pill?PH:NH,cx:left+s.w/2,level:depth,y:depth*STEP+PAD,parent:parent==null?[]:[parent]};
    nodes.push(node); if(parent!=null) edges.push({from:parent,to:id});
    var l=left; s.kids.forEach(function(k){ place(k,l,depth+1,id); l+=k.w; });
    if(!s.kids.length) leaves.push(id);
    return id;
  }
  function build(def){
    nodes=[];edges=[];emap={};leaves=[];
    var sc=def.build(); sceneDef=sc;
    var root=expandBranches(sc.root); span(root);
    var alt=root.alt;
    place(root,0,0,null);
    W=root.w+120; var off=(W-root.w)/2;
    nodes.forEach(function(n){ n.cx+=off; });
    if(alt){ // second trigger beside the first, both feeding the same child
      var r=nodes[0]; r.cx-=104;
      var id=nodes.length;
      nodes.push({id:id,type:alt.t,kind:alt.k,name:alt.n,pill:false,w:NW,h:NH,cx:r.cx+208,level:0,y:PAD,parent:[]});
      edges.push({from:id,to:1}); nodes[1].parent.push(id);
    }
    maxLevel=0; nodes.forEach(function(n){ if(n.level>maxLevel) maxLevel=n.level; });
    H=(maxLevel+1)*STEP+PAD*2;
  }
  function draw(){
    world.querySelectorAll('.node,.plus').forEach(function(e){ e.remove(); });
    while(svg.firstChild) svg.removeChild(svg.firstChild);
    world.style.width=W+'px'; world.style.height=H+'px';
    svg.setAttribute('width',W); svg.setAttribute('height',H); svg.setAttribute('viewBox','0 0 '+W+' '+H);
    nodes.forEach(function(n){
      var d=document.createElement('div');
      d.className='node t-'+n.type+(n.pill?' pill':'')+(n.type==='branch'?' branch':'');
      d.style.left=(n.cx-n.w/2)+'px'; d.style.top=(n.y+(n.pill?POFF:0))+'px'; d.style.width=n.w+'px';
      d.innerHTML=n.pill?'<div class="n">'+n.name+'</div>':
        '<div class="ic"><svg viewBox="0 0 24 24">'+ICONS[n.type]+'</svg></div><div class="tx"><div class="k">'+n.kind+'</div><div class="n">'+n.name+'</div></div>';
      world.appendChild(d); n.el=d; n.shown=false;
    });
    edges.forEach(function(e){
      var a=nodes[e.from], b=nodes[e.to];
      var x1=a.cx, y1=a.y+(a.pill?POFF+PH:NH), x2=b.cx, y2=b.y+(b.pill?POFF:0), ym=y1+(y2-y1)/2;
      var p=document.createElementNS(NS,'path'); p.setAttribute('pathLength','1');
      p.setAttribute('d',x1===x2?('M'+x1+' '+y1+'V'+y2):('M'+x1+' '+y1+'V'+ym+'H'+x2+'V'+y2));
      svg.appendChild(p); e.el=p; e.shown=false; emap[e.from+'-'+e.to]=e;
      if(x1===x2&&!a.pill&&!b.pill){
        var pl=document.createElement('div'); pl.className='plus'; pl.textContent='+';
        pl.style.left=(x1-7.5)+'px'; pl.style.top=(y1+(y2-y1)/2-7.5)+'px'; world.appendChild(pl); e.plus=pl;
      }
    });
    dot=document.createElementNS(NS,'circle'); dot.setAttribute('r','5'); dot.setAttribute('class','pulse'); dot.style.display='none'; svg.appendChild(dot);
    nodes.forEach(function(n,i){ n.t=REVEAL0+n.level*DT+(i%5)*.03; });
    edges.forEach(function(e){ e.t=nodes[e.to].t-.1; });
  }

  /* ---------- camera, minimap, pulses ---------- */
  function readColors(){
    var cs=getComputedStyle(host);
    ['--accent','--line'].forEach(function(k){ colors[k]=cs.getPropertyValue(k).trim(); });
  }
  function measure(){ builderEl.classList.toggle('narrow',builderEl.clientWidth<760); vw=vp.clientWidth; vh=vp.clientHeight; sFit=Math.min(1,Math.min((vw-40)/W,(vh-40)/H)); }
  function ease(p){ return p<.5?4*p*p*p:1-Math.pow(-2*p+2,3)/2; }
  function camera(t){
    var p=reduce?1:Math.max(0,Math.min(1,(t-.2)/(T_REVEAL+.4))), e=ease(p), s=1*(1-e)+sFit*e;
    var fy=(PAD+STEP*1.6)*(1-e)+(H/2)*e;
    var tx=vw/2-(W/2)*s, ty=vh/2-fy*s;
    world.style.transform='translate('+tx+'px,'+ty+'px) scale('+s+')';
    pc.textContent=Math.round(s*100)+'%';
    return {s:s,tx:tx,ty:ty};
  }
  function minimap(cam){
    var cw=mm.width, ch=mm.height, ms=Math.min((cw-8)/W,(ch-8)/H), ox=(cw-W*ms)/2, oy=(ch-H*ms)/2;
    mctx.clearRect(0,0,cw,ch); mctx.globalAlpha=.6; mctx.fillStyle=colors['--line'];
    nodes.forEach(function(n){ if(n.shown) mctx.fillRect(ox+(n.cx-n.w/2)*ms,oy+n.y*ms,Math.max(2,n.w*ms),Math.max(2,n.h*ms)); });
    mctx.globalAlpha=1; mctx.strokeStyle=colors['--accent']; mctx.lineWidth=2;
    var rx=ox+(-cam.tx/cam.s)*ms, ry=oy+(-cam.ty/cam.s)*ms, rw=(vw/cam.s)*ms, rh=(vh/cam.s)*ms;
    mctx.strokeRect(Math.max(1,rx),Math.max(1,ry),Math.min(rw,cw-2),Math.min(rh,ch-2));
  }
  function routeTo(id){ var r=[id]; while(nodes[r[0]].parent.length){ r.unshift(nodes[r[0]].parent[0]); } return r; }

  function markRan(p,bad){ p.removeAttribute('pathLength'); p.style.transition='none'; p.style.strokeDasharray='5 4'; p.style.strokeDashoffset='0'; p.classList.add(bad?'ranbad':'ran'); }
  function launchPulse(leaf,delay){
    var ids=routeTo(leaf), segs=[], total=0;
    for(var i=0;i<ids.length-1;i++){ var e=emap[ids[i]+'-'+ids[i+1]]; var len=e.el.getTotalLength(); total+=len; segs.push({e:e,len:len,to:ids[i+1]}); }
    pulses.push({segs:segs,i:0,d:0,at:delay,done:false,total:total});
  }
  function tickPulses(t,dt){
    var drawn=false;
    pulses.forEach(function(p){
      if(p.done||t<T_PULSE+p.at) return;
      var seg=p.segs[p.i]; if(!seg){ p.done=true; return; }
      p.d+=PULSE_SPEED*dt;
      if(p.d>=seg.len){
        var el=nodes[seg.to].el; el.classList.add('active'); markRan(seg.e.el); setTimeout(function(){ el.classList.remove('active'); },900);
        p.i++; p.d=0; seg=p.segs[p.i]; if(!seg){ p.done=true; return; }
      }
      var pt=seg.e.el.getPointAtLength(Math.min(p.d,seg.len));
      if(!drawn){ dot.style.display=''; dot.setAttribute('cx',pt.x); dot.setAttribute('cy',pt.y); drawn=true; }
      else { var c2=dot.cloneNode(); c2.setAttribute('cx',pt.x); c2.setAttribute('cy',pt.y); c2.setAttribute('class','pulse clone'); svg.appendChild(c2); }
    });
    if(!drawn) dot.style.display='none';
  }

  /* ---------- playback ---------- */
  function frame(now){
    if(!visible) return;
    var t=(now-start)/1000, dt=Math.min(.05,t-lastT); lastT=t;
    svg.querySelectorAll('circle.clone').forEach(function(c){ c.remove(); });
    nodes.forEach(function(n){ if(!n.shown&&t>=n.t){ n.shown=true; n.el.classList.add('show'); } });
    edges.forEach(function(e){ if(!e.shown&&t>=e.t){ e.shown=true; e.el.classList.add('show'); if(e.plus) e.plus.classList.add('show'); } });
    var cam=camera(t); minimap(cam);
    if(t>=T_PULSE) tickPulses(t,dt);
    if(t>=T_TOTAL&&!stage.classList.contains('fade')) stage.classList.add('fade');
    if(t>=T_FADE){ load((sceneIdx+1)%SCENES.length); return; }
    raf=requestAnimationFrame(frame);
  }
  function setChips(){
    Array.prototype.forEach.call(chipsEl.children,function(b,i){ b.classList.toggle('on',i===sceneIdx); b.setAttribute('aria-selected',i===sceneIdx); });
  }
  function load(i){
    cancelAnimationFrame(raf); sceneIdx=i; setChips();
    build(SCENES[i]); wtitle.textContent=sceneDef.title; draw(); measure(); readColors(); pulses=[];
    stage.classList.remove('fade');
    if(reduce){
      nodes.forEach(function(n){ n.shown=true; n.el.classList.add('show'); });
      edges.forEach(function(e){ e.el.classList.add('show'); if(e.plus) e.plus.classList.add('show'); });
      minimap(camera(99)); return;
    }
    T_REVEAL=REVEAL0+maxLevel*DT+.4; T_PULSE=T_REVEAL+.9;
    var pool=leaves.slice().sort(function(){ return Math.random()-.5; }), n=Math.min(sceneDef.pulses,pool.length), longest=0;
    for(var k=0;k<n;k++){ launchPulse(pool[k],k*.9); }
    pulses.forEach(function(p){ if(p.total>longest) longest=p.total; });
    T_TOTAL=T_PULSE+(n-1)*.9+longest/PULSE_SPEED+1.6; T_FADE=T_TOTAL+.55;
    start=performance.now(); lastT=0; raf=requestAnimationFrame(frame);
  }

  SCENES.forEach(function(s,i){
    var b=document.createElement('button'); b.type='button'; b.className='chip'; b.id='chip'+i; b.textContent=s.chip; b.setAttribute('role','tab');
    b.addEventListener('click',function(){ load(i); }); chipsEl.appendChild(b);
  });
  
  window.addEventListener('resize',function(){ measure(); });
  var first=Math.max(0,SCENES.findIndex(function(s){ return s.chip===host.dataset.start; }));
  var visible=false, pausedAt=0, started=false;
  new IntersectionObserver(function(es){ es.forEach(function(e){
    visible=e.isIntersecting;
    if(visible&&!started){ started=true; load(first); }
    else if(!visible&&started&&!reduce){ cancelAnimationFrame(raf); pausedAt=performance.now(); }
    else if(visible&&started&&!reduce&&pausedAt){ start+=performance.now()-pausedAt; pausedAt=0; raf=requestAnimationFrame(frame); }
  }); },{rootMargin:'100px'}).observe(host);
})();

})();
