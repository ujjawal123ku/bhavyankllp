(function(){
var KEY='django.admin.navSidebarIsOpen';
function closeMobile(){
if(window.innerWidth>1024)return;
try{localStorage.setItem(KEY,'false')}catch(e){}
var main=document.getElementById('main'),nav=document.getElementById('nav-sidebar');
if(main)main.classList.remove('shifted');
if(nav)nav.setAttribute('aria-expanded','false');
}
var t;
window.addEventListener('resize',function(){clearTimeout(t);t=setTimeout(closeMobile,120)});
})();
