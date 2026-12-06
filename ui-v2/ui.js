/* ui-v2 glue: chip groups mirror the original (hidden) selects so game.js keeps working untouched */
(function(){
  function build(box){
    var sel=document.getElementById(box.getAttribute("data-for")); if(!sel) return;
    // mirror programmatic value/disabled changes (game.js sets sel.value directly)
    try{
      var d=Object.getOwnPropertyDescriptor(HTMLSelectElement.prototype,"value");
      Object.defineProperty(sel,"value",{configurable:true,get:function(){return d.get.call(sel)},
        set:function(v){ d.set.call(sel,v); draw(); }});
    }catch(e){}
    function draw(){
      box.innerHTML=""; box.classList.toggle("locked", !!sel.disabled);
      Array.prototype.forEach.call(sel.options,function(o){
        var b=document.createElement("button"); b.type="button"; b.className="chip-opt"+(sel.value===o.value?" on":"");
        b.textContent=o.textContent; b.setAttribute("aria-pressed",sel.value===o.value);
        b.disabled=!!sel.disabled;
        b.addEventListener("click",function(){ if(sel.disabled) return; sel.value=o.value; sel.dispatchEvent(new Event("change",{bubbles:true})); draw(); });
        box.appendChild(b);
      });
    }
    draw();
    sel.addEventListener("change",draw);
    new MutationObserver(draw).observe(sel,{childList:true,subtree:true,characterData:true,attributes:true,attributeFilter:["disabled"]});
  }
  document.querySelectorAll(".chips[data-for]").forEach(build);
})();
