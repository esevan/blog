document.addEventListener('DOMContentLoaded',()=>{
 const form=document.querySelector('.post-filters'), search=document.querySelector('#post-search'), category=document.querySelector('#post-category'), kind=document.querySelector('#post-kind'), count=document.querySelector('#post-count'), noResults=document.querySelector('.no-results');
 if (!form||!search||!category||!kind||!count||!noResults) return;
 const cards=[...document.querySelectorAll('.post-card')];form.hidden=false;
 function filter(){
   const tokens=search.value.toLocaleLowerCase().trim().split(/\s+/).filter(Boolean);let matches=0;
   for(const card of cards){
     const visible=(!category.value||(category.value==='archive'?card.dataset.archive==='true':card.dataset.category===category.value))&&(!kind.value||card.dataset.kind===kind.value)&&tokens.every(term=>card.dataset.search.toLocaleLowerCase().includes(term));
     card.hidden=!visible;if(visible)matches++;
   }
   count.textContent=matches+' / '+cards.length+' POSTS';noResults.hidden=matches!==0;
 }
 form.addEventListener('submit',ev=>{ev.preventDefault();filter()});
 search.addEventListener('input',filter);category.addEventListener('change',filter);kind.addEventListener('change',filter);
 if (new URLSearchParams(location.search).get('archive')==='1') {category.value='archive'; filter();}
});
