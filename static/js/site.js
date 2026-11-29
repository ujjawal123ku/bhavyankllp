
var WA=SITE.wa,EMAIL=SITE.email,base="https://wa.me/91"+WA+"?text=";
var $=function(i){return document.getElementById(i)},still=matchMedia("(prefers-reduced-motion:reduce)").matches,fine=matchMedia("(hover:hover) and (pointer:fine)").matches;
var hello="Hello Bhavyank Global Exim, I would like to enquire about exporting.";
document.querySelectorAll("[data-wa]").forEach(function(a){a.href=base+encodeURIComponent(hello);a.target="_blank";a.rel="noopener"});
var wtx=$("wa-text");if(wtx)wtx.textContent=SITE.phone;var ml=$("mail-link");if(ml){ml.href="mailto:"+EMAIL;ml.textContent=EMAIL}

var mb=$("mb"),mnv=$("mnav");
function mclose(){mnv.classList.remove("open");mb.setAttribute("aria-expanded","false");mb.setAttribute("aria-label","Open menu")}
mb.onclick=function(){var o=!mnv.classList.contains("open");mnv.classList.toggle("open",o);mb.setAttribute("aria-expanded",o);mb.setAttribute("aria-label",o?"Close menu":"Open menu")};
mnv.addEventListener("click",function(e){if(e.target.closest("a"))mclose()});
addEventListener("click",function(e){if(!e.target.closest(".isl"))mclose()});
addEventListener("keydown",function(e){if(e.key==="Escape")mclose()});
addEventListener("resize",function(){if(innerWidth>1079)mclose()});
/* products: rendered by Django, read from the page */
var cat="All",pick=[],grid=$("list"),catsEl=$("cats");
function prodUrl(c,q){var p=[];if(c)p.push("cat="+encodeURIComponent(c));if(q)p.push("q="+encodeURIComponent(q));return "/products/"+(p.length?"?"+p.join("&"):"")+"#products"}
if(grid&&catsEl&&$("q")&&$("none")&&$("cat-data")){
var cats=["All"].concat(JSON.parse($("cat-data").textContent));
cats.forEach(function(n){var b=document.createElement("button");b.type="button";b.textContent=n;b.setAttribute("aria-pressed",n==="All");b.onclick=function(){setCat(n)};catsEl.appendChild(b)});
[].forEach.call(grid.children,function(c){c.querySelector(".add").onclick=function(){toggle(c.dataset.name)}});
function setCat(n){cat=n;[].forEach.call(catsEl.children,function(x){x.setAttribute("aria-pressed",x.textContent===n)});filter()}
function filter(){var q=$("q").value.trim().toLowerCase(),k=0;[].forEach.call(grid.children,function(c){var ok=(cat==="All"||c.dataset.cat===cat)&&c.dataset.n.indexOf(q)>-1;c.hidden=!ok;if(ok){k++;c.classList.add("in")}});$("none").hidden=k>0}
$("q").oninput=filter;
function applyQuery(){var qp=new URLSearchParams(location.search);if(qp.get("cat"))cat=qp.get("cat");if(qp.get("q"))$("q").value=qp.get("q");setCat(cat);filter()}
applyQuery();
addEventListener("popstate",applyQuery);
}
/* poster panels */
var pns=document.querySelectorAll(".pn");
pns.forEach(function(p){var open=function(){pns.forEach(function(q){q.classList.toggle("on",q===p)})};p.addEventListener("mouseenter",open);p.addEventListener("focus",open);p.addEventListener("click",open);
p.querySelector(".go").addEventListener("click",function(e){if(grid){e.preventDefault();$("q").value="";setCat(e.currentTarget.dataset.c)}else{location.href=prodUrl(e.currentTarget.dataset.c,"")}})});
function toast(t){var e=$("toast");e.textContent=t;e.className="show";clearTimeout(toast.t);toast.t=setTimeout(function(){e.className=""},1800)}
function toggle(n){var i=pick.indexOf(n);if(i>-1){pick.splice(i,1)}else{pick.push(n);toast(n+" added to your enquiry")}render();try{sessionStorage.setItem("pick",JSON.stringify(pick))}catch(x){}}
/* enquiry builder */
function msg(){var v=function(i){var el=$(i);return el?el.value.trim():""},L=["Hello Bhavyank Global Exim,"];
var who="I am "+(v("f-name")||"[your name]");
if(v("f-company"))who+=" from "+v("f-company");
if(v("f-country"))who+=" in "+v("f-country");
who+=".";
if(v("f-email"))who+=" Email: "+v("f-email")+".";
if(v("f-phone"))who+=" Phone/WA: "+v("f-phone")+".";
L.push(who);
L.push("Products: "+(pick.length?pick.join(", "):"[choose products]"));
if(v("f-port"))L.push("Destination port: "+v("f-port"));
if(v("f-inco"))L.push("Trade terms: "+v("f-inco"));
if(v("f-packing"))L.push("Packing: "+v("f-packing"));
if(v("f-size"))L.push("Shipment size: "+v("f-size"));
if(v("f-note"))L.push("Notes: "+v("f-note"));
L.push("Please share your best quote.");return L.join("\n")}
function render(){if(grid){[].forEach.call(grid.children,function(c){var on=pick.indexOf(c.dataset.name)>-1,b=c.querySelector(".add");b.setAttribute("aria-pressed",on);b.textContent=on?"Added":"Add to enquiry"})}
var s=$("sel");if(s){s.innerHTML=pick.length?"":"<em>Nothing chosen yet. Add products above.</em>";
pick.forEach(function(n){var e=document.createElement("span");e.textContent=n;var b=document.createElement("button");b.type="button";b.textContent="×";b.setAttribute("aria-label","Remove "+n);b.onclick=function(){toggle(n)};e.appendChild(b);s.appendChild(e)})}
var ct=$("cart");if(ct){ct.hidden=!pick.length;$("cn").textContent=pick.length}
var pv=$("pv");if(pv){var m=msg();pv.textContent=m;$("send-wa").href=base+encodeURIComponent(m);$("send-mail").href="mailto:"+EMAIL+"?subject="+encodeURIComponent("Export enquiry")+"&body="+encodeURIComponent(m)}}
["f-name","f-company","f-email","f-phone","f-country","f-port","f-inco","f-packing","f-size","f-note"].forEach(function(i){var el=$(i);if(el){el.oninput=render;el.onchange=render}});
if($("send-mail"))$("send-mail").onclick=async function(e){e.preventDefault();var b=this;
if(!$("f-name")||!$("f-name").value.trim()){toast("Please enter your name first");if($("f-name"))$("f-name").focus();return}
b.textContent="Sending…";b.style.pointerEvents="none";
var data={access_key:"19d035c9-ad98-42d9-bfbe-e36e44d7f8db",subject:"New export enquiry — "+($("f-name").value.trim()||"Website"),from_name:$("f-name").value.trim()||"Website enquiry",email:$("f-email")?$("f-email").value.trim():"",phone:$("f-phone")?$("f-phone").value.trim():"",message:$("pv").textContent};
try{var r=await fetch("https://api.web3forms.com/submit",{method:"POST",headers:{"Content-Type":"application/json",Accept:"application/json"},body:JSON.stringify(data)});var j=await r.json();
if(j.success){toast("Enquiry sent! We will reply soon.");b.textContent="Sent ✓"}
else throw new Error(j.message||"failed")}catch(x){toast("Could not send — please use WhatsApp or email");b.textContent="Send by email";b.style.pointerEvents=""}};
/* ship progress along the bottom of the screen */
function sc(){var tf=$("tf"),ts=$("ts");if(!tf||!ts)return;var d=document.documentElement,p=scrollY/(d.scrollHeight-innerHeight||1);p=Math.max(0,Math.min(1,p));tf.style.width=p*100+"%";ts.style.left="calc("+p*100+"% - "+p*48+"px)"}
addEventListener("scroll",sc,{passive:true});sc();
/* mouse: hero spotlight, parallax, cursor ship, ripples */
var hero=$("hero"),cs=$("cs"),par=hero?[].slice.call(hero.querySelectorAll("[data-d]")):[],tx=.5,ty=.5,cx=.5,cy=.5,px=0,py=0,sx=0,sy=0,sdir=1,inside=false,vis=true;
if(hero){
hero.addEventListener("pointermove",function(e){if(e.pointerType==="touch")return;var r=hero.getBoundingClientRect();px=e.clientX-r.left;py=e.clientY-r.top;tx=px/r.width;ty=py/r.height;if(!inside){sx=px;sy=py}inside=true;cs.classList.add("on")});
hero.addEventListener("pointerleave",function(){inside=false;cs.classList.remove("on");tx=ty=.5});
hero.addEventListener("pointerdown",function(e){if(still)return;var r=hero.getBoundingClientRect(),s=document.createElement("span");s.className="rip";s.style.left=e.clientX-r.left+"px";s.style.top=e.clientY-r.top+"px";hero.appendChild(s);setTimeout(function(){s.remove()},1000)});
function loop(t){if(vis){if(!inside&&!fine){tx=.5+Math.sin(t/2300)*.2;ty=.5+Math.cos(t/2900)*.12}
cx+=(tx-cx)*.07;cy+=(ty-cy)*.07;var w=hero.offsetWidth,h=hero.offsetHeight;
hero.style.setProperty("--mx",cx*w+"px");hero.style.setProperty("--my",cy*h+"px");
par.forEach(function(el){var d=+el.dataset.d,b=+(el.dataset.r||0),k=+(el.dataset.t||0);el.style.transform="translate("+(cx-.5)*d+"px,"+(cy-.5)*d*.5+"px) rotate("+(b+(cx-.5)*k)+"deg)"});
if(fine){var dx=px-sx;sx+=dx*.08;sy+=(py-sy)*.08;if(Math.abs(dx)>8)sdir=dx>0?1:-1;cs.style.transform="translate("+(sx-36)+"px,"+(sy-34)+"px) scaleX("+sdir+")"}}
requestAnimationFrame(loop)}
if(!still){if("IntersectionObserver" in window)new IntersectionObserver(function(es){vis=es[0].isIntersecting}).observe(hero);requestAnimationFrame(loop)}}
/* mouse: magnetic buttons, spotlight on rows and cards, 3D tilt */
var mags=[].slice.call(document.querySelectorAll(".mag"));
if(fine&&!still)addEventListener("pointermove",function(e){mags.forEach(function(b){var r=b.getBoundingClientRect(),dx=e.clientX-(r.left+r.width/2),dy=e.clientY-(r.top+r.height/2);b.style.transform=Math.hypot(dx,dy)<90?"translate("+dx*.25+"px,"+dy*.35+"px)":""})},{passive:true});
addEventListener("pointermove",function(e){var s=e.target.closest&&e.target.closest("[data-spot]");if(s){var r=s.getBoundingClientRect();s.style.setProperty("--x",e.clientX-r.left+"px");s.style.setProperty("--y",e.clientY-r.top+"px")}},{passive:true});
document.querySelectorAll(".tilt").forEach(function(el){if(!fine||still)return;
el.addEventListener("pointermove",function(e){var r=el.getBoundingClientRect(),x=(e.clientX-r.left)/r.width-.5,y=(e.clientY-r.top)/r.height-.5;el.style.transform="perspective(900px) rotateY("+x*8+"deg) rotateX("+-y*8+"deg)";el.style.setProperty("--gx",(x+.5)*100+"%");el.style.setProperty("--gy",(y+.5)*100+"%")});
el.addEventListener("pointerleave",function(){el.style.transform=""})});
/* canvas: grain texture over the whole page */
(function(){var c=document.createElement("canvas");c.width=c.height=140;var g=c.getContext("2d"),im=g.createImageData(140,140);for(var k=0;k<im.data.length;k+=4){var v=Math.random()*255;im.data[k]=im.data[k+1]=im.data[k+2]=v;im.data[k+3]=255}g.putImageData(im,0,0);var gr=$("gr");if(gr)gr.style.backgroundImage="url("+c.toDataURL()+")"})();
/* canvas: grains and spice flakes floating in the hero, pushed away by the cursor */
if(hero&&$("gc"))(function(){var c=$("gc"),g=c.getContext("2d"),w=0,h=0,d=Math.min(devicePixelRatio||1,2),ps=[],C=["#F6EED6","#D8381A","#E8A91C","#D9B06B","#E8EDEA"];
function size(){w=hero.offsetWidth;h=hero.offsetHeight;c.width=w*d;c.height=h*d;g.setTransform(d,0,0,d,0,0);ps=[];var n=Math.max(24,Math.min(70,Math.round(w*h/15000)));
for(var i=0;i<n;i++)ps.push({x:Math.random()*w,y:Math.random()*h,bx:(Math.random()-.5)*.3,by:-.12-Math.random()*.25,ex:0,ey:0,s:3+Math.random()*3.5,a:Math.random()*6.3,va:(Math.random()-.5)*.03,k:i%5})}
function draw(){g.clearRect(0,0,w,h);ps.forEach(function(p){
if(!still){var dx=p.x-px,dy=p.y-py,ds=Math.hypot(dx,dy)||1;if(inside&&ds<140){var f=(1-ds/140)*.9;p.ex+=dx/ds*f;p.ey+=dy/ds*f}
p.x+=p.bx+p.ex;p.y+=p.by+p.ey;p.ex*=.92;p.ey*=.92;p.a+=p.va;
if(p.y<-12){p.y=h+12;p.x=Math.random()*w}if(p.x<-12)p.x=w+12;if(p.x>w+12)p.x=-12}
g.save();g.translate(p.x,p.y);g.rotate(p.a);g.globalAlpha=.8;g.fillStyle=C[p.k];g.beginPath();
if(p.k===0)g.ellipse(0,0,p.s,p.s*.38,0,0,6.3);else if(p.k===3){g.arc(-p.s*.45,0,p.s*.5,0,6.3);g.arc(p.s*.45,0,p.s*.55,0,6.3)}else if(p.k===4)g.arc(0,0,p.s*.35,0,6.3);else g.rect(-p.s*.6,-p.s*.35,p.s*1.2,p.s*.7);
g.fill();g.restore()})}
size();addEventListener("resize",function(){size();if(still)draw()});
if(still)draw();else(function f(){if(vis)draw();requestAnimationFrame(f)})()})();
/* canvas: draggable globe with animated shipping routes from Gujarat */
if($("gl"))(function(){var c=$("gl"),g=c.getContext("2d"),W=0,R=0,d=Math.min(devicePixelRatio||1,2),rot=-1.25,tilt=.42,drag=false,lx=0,ly=0,vel=.0035,gv=true,q=Math.PI/180;
var A=[23,72],D=[[25.2,55.3],[1.3,103.8],[51.9,4.5],[40.7,-74],[31.2,121.5],[-29.9,31],[-33.9,151.2],[37.8,-122.4],[-23.5,-46.6]];
function V(a,o){a*=q;o*=q;return[Math.cos(a)*Math.sin(o),Math.sin(a),Math.cos(a)*Math.cos(o)]}
function P(v,k){var cr=Math.cos(rot),sr=Math.sin(rot),ct=Math.cos(tilt),st=Math.sin(tilt),x=v[0]*cr+v[2]*sr,z=v[2]*cr-v[0]*sr,y=v[1]*ct-z*st,z2=v[1]*st+z*ct;return[W/2+x*R*k,W/2-y*R*k,z2]}
function size(){W=c.clientWidth||300;R=W*.42;c.width=W*d;c.height=W*d;g.setTransform(d,0,0,d,0,0)}
function seg(a,b){var z=(a[2]+b[2])/2;if(z<0)return;g.strokeStyle="rgba(201,160,74,"+(.1+.28*z)+")";g.beginPath();g.moveTo(a[0],a[1]);g.lineTo(b[0],b[1]);g.stroke()}
function dot(p,r,col){g.fillStyle=col;g.beginPath();g.arc(p[0],p[1],r,0,6.3);g.fill()}
function draw(t){var m=W/2,i,j,p,o;g.clearRect(0,0,W,W);
var gr=g.createRadialGradient(m*.8,m*.72,R*.1,m,m,R);gr.addColorStop(0,"rgba(31,98,76,.6)");gr.addColorStop(1,"rgba(7,31,24,.8)");
g.beginPath();g.arc(m,m,R,0,6.3);g.fillStyle=gr;g.fill();g.lineWidth=1.5;g.strokeStyle="rgba(201,160,74,.6)";g.stroke();g.lineWidth=1;
for(i=-60;i<=60;i+=30){p=null;for(j=-180;j<=180;j+=8){o=P(V(i,j),1);if(p)seg(p,o);p=o}}
for(i=-180;i<180;i+=30){p=null;for(j=-90;j<=90;j+=8){o=P(V(j,i),1);if(p)seg(p,o);p=o}}
var a=V(A[0],A[1]);
D.forEach(function(b,n){var bv=V(b[0],b[1]),w=Math.acos(Math.max(-1,Math.min(1,a[0]*bv[0]+a[1]*bv[1]+a[2]*bv[2]))),sw=Math.sin(w),k=1+.25*Math.min(1,w/1.6),pts=[],s;
for(s=0;s<=48;s++){var u=s/48,f1=Math.sin((1-u)*w)/sw,f2=Math.sin(u*w)/sw,v=[f1*a[0]+f2*bv[0],f1*a[1]+f2*bv[1],f1*a[2]+f2*bv[2]];pts.push(P(v,1+(k-1)*Math.sin(Math.PI*u)))}
for(s=1;s<=48;s++){var z=(pts[s][2]+pts[s-1][2])/2;if(z<-.05)continue;g.strokeStyle="rgba(201,160,74,.2)";g.beginPath();g.moveTo(pts[s-1][0],pts[s-1][1]);g.lineTo(pts[s][0],pts[s][1]);g.stroke()}
var h=((t||0)/4200+n*.19)%1.35,e=Math.min(48,Math.round(h*48)),s0=Math.max(1,e-12),on=false;
g.strokeStyle="rgba(240,208,120,.95)";g.lineWidth=2;g.beginPath();for(s=s0;s<=e;s++){if(pts[s][2]<-.05){on=false;continue}if(!on){g.moveTo(pts[s][0],pts[s][1]);on=true}else g.lineTo(pts[s][0],pts[s][1])}g.stroke();g.lineWidth=1;
if(e>=1&&pts[e][2]>0)dot(pts[e],3,"#FFE9A8");
var bp=P(bv,1);if(bp[2]>0)dot(bp,2.6,"#C9A04A")});
var ip=P(a,1);if(ip[2]>0){var pu=((t||0)/40)%24;g.strokeStyle="rgba(201,160,74,"+(1-pu/24)+")";g.beginPath();g.arc(ip[0],ip[1],5+pu,0,6.3);g.stroke();dot(ip,4.5,"#FFE9A8");dot(ip,2.2,"#C9A04A")}}
function end(){drag=false}
c.addEventListener("pointerdown",function(e){drag=true;lx=e.clientX;ly=e.clientY;try{c.setPointerCapture(e.pointerId)}catch(x){}});
c.addEventListener("pointermove",function(e){if(!drag)return;var dx=e.clientX-lx,dy=e.clientY-ly;lx=e.clientX;ly=e.clientY;rot+=dx*.008;vel=dx*.0015;if(e.pointerType==="mouse")tilt=Math.max(-.1,Math.min(.9,tilt+dy*.004));if(still)draw(0)});
c.addEventListener("pointerup",end);c.addEventListener("pointercancel",end);
size();addEventListener("resize",function(){size();if(still)draw(0)});
if("IntersectionObserver" in window)new IntersectionObserver(function(es){gv=es[0].isIntersecting}).observe(c);
if(still)draw(0);else requestAnimationFrame(function f(t){if(gv){if(!drag){rot+=vel;vel+=(.0035-vel)*.03}draw(t)}requestAnimationFrame(f)})})();
/* best-product cards open the filtered list; gallery lightbox */
document.querySelectorAll(".go2").forEach(function(a){a.addEventListener("click",function(e){if(grid){e.preventDefault();$("q").value=a.dataset.q||"";setCat(a.dataset.c)}else{location.href=prodUrl(a.dataset.c,a.dataset.q)}})});
var lb=$("lb"),lbi=$("lbi");
if(lb&&lbi)document.querySelectorAll("[data-lb]").forEach(function(b){b.onclick=function(){var im=b.querySelector("img");lbi.src=im.src;lbi.alt=im.alt;if(lb.showModal)lb.showModal();else lb.setAttribute("open","")}});
if(lb)lb.addEventListener("click",function(e){if(e.target===lb||e.target.id==="lbc")lb.close()});
/* welcome pop-up, once per visit */
var pop=$("pop");
function openPop(){try{if(sessionStorage.getItem("popSeen"))return}catch(x){}
if(!pop||pop.open||!pop.showModal)return;pop.showModal();try{sessionStorage.setItem("popSeen","1")}catch(x){}}
setTimeout(openPop,7000);
if(pop)pop.addEventListener("click",function(e){if(e.target===pop||(e.target.closest&&e.target.closest("[data-x]")))pop.close()});
/* product page: variant & grade selection and add to enquiry */
var pda=$("pd-add");
if(pda){
  function updatePdSelection(){
    var base=pda.getAttribute("data-base-name")||pda.getAttribute("data-name");
    var vChip=document.querySelector("#pd-variant-chips button.active");
    var gChip=document.querySelector("#pd-grade-chips button.active");
    var parts=[];
    if(vChip)parts.push(vChip.getAttribute("data-val"));
    if(gChip){
      var gVal=gChip.getAttribute("data-val");
      if(!vChip||vChip.getAttribute("data-val")!==gVal)parts.push(gVal);
    }
    var full=base;
    if(parts.length)full+=" ("+parts.join(", ")+")";
    pda.dataset.name=full;
  }
  document.querySelectorAll(".pd-variant-chips button, .pd-grade-chips button").forEach(function(btn){
    btn.addEventListener("click",function(){
      var parent=btn.parentElement;
      parent.querySelectorAll("button").forEach(function(b){b.classList.remove("active");b.setAttribute("aria-pressed","false")});
      btn.classList.add("active");
      btn.setAttribute("aria-pressed","true");
      updatePdSelection();
    });
  });
  pda.onclick=function(){
    updatePdSelection();
    toggle(pda.dataset.name);
    var msg=$("pd-added-msg");if(msg)msg.hidden=false;
  };
}
/* product gallery: enlarge */
if(lb&&lbi)[].forEach.call(document.querySelectorAll("#gal2 button"),function(b){b.onclick=function(){var m=b.querySelector("img");lbi.src=m.src;lbi.alt=m.alt;lb.showModal()}});
/* count-up and reveal */
function count(el){var n=+el.dataset.n,s=null;if(still){el.textContent=n;return}
function f(t){if(!s)s=t;var p=Math.min((t-s)/1200,1);el.textContent=Math.round(n*p);if(p<1)requestAnimationFrame(f)}requestAnimationFrame(f)}
var nums=document.querySelectorAll("b[data-n]"),rv=document.querySelectorAll(".rv");
if("IntersectionObserver" in window){
var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add("in");io.unobserve(e.target)}})},{threshold:.12});
rv.forEach(function(el){io.observe(el)});
var io2=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){count(e.target);io2.unobserve(e.target)}})},{threshold:.5});
nums.forEach(function(el){io2.observe(el)});
}else{rv.forEach(function(el){el.classList.add("in")});nums.forEach(function(el){el.textContent=el.dataset.n})}

/* keep the enquiry list while moving between pages */
try{var sp=JSON.parse(sessionStorage.getItem("pick")||"[]");pick=grid?sp.filter(function(n){return[].some.call(grid.children,function(c){return c.dataset.name==n})}):[]}catch(x){}
render();markNav();
function markNav(){var p=location.pathname;[].forEach.call(document.querySelectorAll("#mnav a"),function(a){var h=a.getAttribute("href"),on=h==p||(h=="/products/"&&p.indexOf("/products/")==0)||(h=="/blog/"&&p.indexOf("/blog/")==0);on?a.setAttribute("aria-current","page"):a.removeAttribute("aria-current")})}
