(function(){
  var lang=document.documentElement.getAttribute('data-lang')||'';
  try{if(lang)localStorage.setItem('wm_lang',lang)}catch(e){}
  var b=document.querySelector('.burger'),n=document.getElementById('nav');
  if(b&&n)b.addEventListener('click',function(){var o=n.classList.toggle('open');b.setAttribute('aria-expanded',o?'true':'false')});
  document.addEventListener('click',function(e){var d=document.querySelector('.lg');if(d&&d.open&&!d.contains(e.target))d.open=false});
  var f=document.querySelector('.form');
  if(f)f.addEventListener('submit',function(e){
    var url=f.getAttribute('action'),m=f.querySelector('.fmsg'),btn=f.querySelector('button');
    if(!url)return e.preventDefault();
    e.preventDefault();btn.disabled=true;
    var d={_subject:'Weily Mining website: new message',_captcha:'false',_template:'table'};new FormData(f).forEach(function(v,k){d[k]=v});
    if(d._honey){f.reset();return}
    fetch(url,{method:'POST',body:JSON.stringify(d),headers:{'Content-Type':'application/json',Accept:'application/json'}})
      .then(function(r){if(!r.ok)throw 0;return r.json()}).then(function(){f.reset();m.textContent=f.getAttribute('data-ok')})
      .catch(function(){m.textContent=f.getAttribute('data-err')})
      .then(function(){btn.disabled=false});
  });
})();
