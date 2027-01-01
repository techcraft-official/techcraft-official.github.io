function renderLearning(){
 const L=(vi,en)=>lang==="vi"?vi:en;
 const {labs,paths,titles}=learning;
 const read=key=>{
   try{
     const items=JSON.parse(localStorage.getItem("tc_"+key)||"[]");
     return Array.isArray(items)?[...new Set(items.filter(s=>typeof s==="string"&&Object.hasOwn(titles,s)))]:[];
   }catch{return []}
 };
 const a=(href,text)=>{
   const node=document.createElement("a");node.href=href;node.textContent=text;return node;
 };
 const guide=s=>AWESOME_URL+"repo/"+s+"/"+lang+"/";
 const saved=read("saved"),recent=read("recent"),done=new Set(read("done"));
 const root=el("continue-study");
 root.replaceChildren();
 const last=recent[0];
 const path=paths.find(p=>p.slugs.includes(last));
 if(path){
   const count=path.slugs.filter(s=>done.has(s)).length;
   const i=path.slugs.indexOf(last);
   const next=path.slugs.slice(i).concat(path.slugs.slice(0,i)).find(s=>!done.has(s));
   const title=document.createElement("h2");title.className="section-h";
   title.textContent=L("Học tiếp","Continue learning")+" · "+path[lang]+" · "+count+"/"+path.slugs.length;
   const bar=document.createElement("progress");bar.max=path.slugs.length;bar.value=count;bar.setAttribute("aria-label",path[lang]);
   let part;
   try{part=localStorage.getItem("tc_read_part")}catch{}
   const resume=next===last && [last+"/discussion",last+"/insider_preview"].includes(part);
   const prefix=resume ? (part.endsWith("/discussion") ? L("Đọc tiếp lời giải","Resume solution") : L("Đọc tiếp ví dụ","Resume example"))+" · " : "";
   root.append(title,bar,next?a(guide(next)+(resume?"#continue":""),prefix+titles[next][lang]+" →"):a(el("all-paths").href,L("Đã hoàn thành · Chọn lộ trình khác","Finished · Pick another path")));
 }
 if(saved.length){
   const panel=document.createElement("details"),summary=document.createElement("summary");
   summary.textContent=L("Bài đã lưu","Saved guides")+" · "+saved.length;
   panel.append(summary,...saved.map(s=>a(guide(s),titles[s][lang])));
   root.append(panel);
 }
 root.hidden=!root.childElementCount;
 const finished=new Set();
 try{const ids=JSON.parse(localStorage.getItem("tc_lab_done")||"[]");if(Array.isArray(ids))for(const l of labs)if(ids.includes(l.id))finished.add(l.id)}catch{}
 const week=Math.floor((Date.now()-Date.UTC(2026,11,27,17))/604800000);
 const featured=labs[((week%labs.length)+labs.length)%labs.length];
 const list=[featured,...labs.filter(l=>l!==featured)];
 const cards=list.map((l,i)=>{
   const link=a("/playgrounds/"+l.id+"/"+lang+"/",l[lang]);
   const badge=document.createElement("span");badge.textContent=finished.has(l.id)?"✓":String(labs.indexOf(l)+1).padStart(2,"0");
   if(finished.has(l.id))link.setAttribute("aria-label",l[lang]+L(" · Đã hoàn thành"," · Completed"));
   const arrow=document.createElement("b");arrow.setAttribute("aria-hidden","true");arrow.textContent="→";
   link.prepend(badge);link.append(arrow);if(i===0)link.id="try-now";
   return link;
 });
 el("weekly").textContent=L("Thử thách tuần này","This week’s challenge");
 el("lab-pick").replaceChildren(cards[0]);
 el("lab-list").replaceChildren(...cards.slice(1));
 const remaining=cards.length-1;
 el("lab-more").textContent=L("Xem "+remaining+" thử thách khác","Explore "+remaining+" more challenge"+(remaining===1?"":"s"))+" · "+finished.size+"/"+cards.length+" "+L("đã đạt","completed");
 el("lab-intro").textContent=L("Dành 5 phút thử điều chỉnh và chia sẻ kết quả.","Take five minutes to experiment and share your result.");
 el("practice-list").querySelectorAll("a").forEach((link,i)=>{
  link.href=link.href.replace(/README(?:\.en)?\.md/,"README"+(lang==="vi"?"":".en")+".md");
  link.textContent=[L("Chạy 6 lab sự cố","Run 6 failure labs"),L("6 quyết định kiến trúc","6 engineering decisions"),L("6 câu phỏng vấn","6 interview scenarios")][i]+" ↗";
 });
}
window.addEventListener("pageshow",renderLearning);
window.addEventListener("storage",renderLearning);
