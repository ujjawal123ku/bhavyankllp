(function(){
var hdr=document.querySelector("header.main");if(!hdr)return;
var lastY=scrollY,tick=false;
function closeMenu(){var mb=document.getElementById("mb"),mnv=document.getElementById("mnav");if(mnv)mnv.classList.remove("open");if(mb){mb.setAttribute("aria-expanded","false");mb.setAttribute("aria-label","Open menu")}}
function onScroll(){var y=scrollY;
if(y<=80){hdr.classList.remove("is-hidden")}
else if(y>lastY+6){hdr.classList.add("is-hidden");closeMenu()}
else if(y<lastY-6){hdr.classList.remove("is-hidden")}
lastY=y}
addEventListener("scroll",function(){if(tick)return;tick=true;requestAnimationFrame(function(){tick=false;onScroll()})},{passive:true});
onScroll();
})();
