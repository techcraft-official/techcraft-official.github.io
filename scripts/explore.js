// Public TechCraft teaching material. No member-only excerpts or invented course metrics.
function renderSample(focus){
 const L=(vi,en)=>lang==="vi"?vi:en;
 const box=el("open-example");
 const slug=learning.samples[focus.slug]?focus.slug:learning.topicGuide[focus.id];
 const item=learning.samples[slug]?.[lang];
 const topic=insiderGroups.flatMap(group=>group[2]).find(row=>row[0]===focus.id);
 const active=!el("reading-pick").hidden && topic;
 box.hidden=!!active && !item;
 box.ontoggle=()=>{
   if(box.open)report("tc_preview_open",currentRepo(),{cta_position:"hub",lesson_part:active?slug:"lock_example"});
 };
 if(active){
   if(!item){box.replaceChildren();return}
   const [question,answer]=item;
   box.innerHTML='<summary>'+L("Đọc thử","Free example")+' · '+esc(topic[1])+'</summary>'+
    '<div class="lesson-mini"><small>'+L("BÀI TẬP MIỄN PHÍ","FREE EXERCISE")+'</small><h3>'+esc(question)+'</h3>'+
    '<p>'+esc(answer)+'</p><a href="'+AWESOME_URL+'repo/'+slug+'/'+lang+'/">'+L("Mở bài tập và lời giải","Open the exercise and solution")+' →</a></div>';
   return;
 }
 box.innerHTML='<summary>'+L("Đọc thử · Ai đang giữ lock?","Free example · Who holds the lock?")+'</summary>'+
 '<div class="lesson-mini"><small>'+L("POSTGRESQL · VÍ DỤ GIẢ LẬP","POSTGRESQL · SIMULATED EXAMPLE")+'</small>'+
 '<h3>'+L("Một câu UPDATE chờ 12 giây","An UPDATE waits 12 seconds")+'</h3>'+
 '<p>'+L("API chậm, CPU vẫn thấp. Hai phiên cùng sửa một đơn hàng. Bạn sẽ xem phiên nào trước?","The API is slow but CPU usage is low. Two sessions update the same order. Which one do you inspect first?")+'</p>'+
 '<div class="trace-diagram"><span>PID 42<br><b>UPDATE</b></span><strong>'+L("chờ →","waits →")+'</strong><span>PID 17<br><b>LOCK</b></span></div>'+
 '<pre><code>SELECT pg_blocking_pids(42);\n-- {17}</code></pre>'+
 '<p>'+L("Phiên 42 đang chờ phiên 17. Kiểm tra thời điểm bắt đầu giao dịch và trạng thái của phiên 17 trước khi cân nhắc thay đổi câu UPDATE.","Session 42 is waiting for session 17. Check when the transaction in session 17 started and what that session is doing before tuning the UPDATE.")+'</p>'+
 '<a href="https://github.com/techcraft-official/engineering-cheatsheets/blob/main/cheatsheets/postgresql-production-queries.md" target="_blank" rel="noopener noreferrer">'+L("Mở truy vấn gốc trên GitHub ↗","Open the source query on GitHub (VI) ↗")+'</a>'+
 '<small>'+L("Trích ý từ Engineering Cheatsheets, tài liệu công khai của TechCraft.","Adapted from TechCraft’s public Engineering Cheatsheets.")+'</small>'+
 '<a class="btn btn-insider-solid" href="https://www.patreon.com/collection/2115129" target="_blank" rel="noopener noreferrer">'+L("Xem bộ Database Internals ↗","Explore Database Internals (VI) ↗")+'</a></div>';
}
function renderCourses(){
 const copy=[
 ["Đã viết API và muốn tìm nguyên nhân request phải chờ.","For API developers diagnosing a slow request.","Theo dấu request, đo thời gian chờ kết nối và kiểm tra timeout.","Trace a request, check connection waits and review timeouts."],
 ["Đã dùng SQL và muốn hiểu cơ chế đọc dữ liệu.","For SQL users exploring how data is read.","Theo dõi truy vấn qua bộ nhớ đệm và các trang dữ liệu.","Follow a query through the buffer pool and data pages."],
 ["Đang thiết kế bảng và ràng buộc cho ứng dụng.","For developers designing tables and constraints.","Xem lại mô hình dữ liệu khi hai người cùng đặt một chỗ.","Review schema choices when two people reserve the same seat."],
 ["Đang tích hợp thanh toán hoặc xử lý webhook.","For engineers integrating payments or handling webhooks.","Phân tích retry, trạng thái giao dịch và nguy cơ trừ tiền hai lần.","Study retries, transaction states and duplicate charges."]
 ];
 const L=(vi,en)=>lang==="vi"?vi:en;
 const list=el("udemy-list");
 const expanded=new Set([...list.querySelectorAll("details[open]")].map(d=>d.dataset.key));
 const answers=[
  ["Đo riêng thời gian đợi kết nối và thời gian chạy SQL. Nếu chờ 900 ms rồi truy vấn chỉ mất 20 ms, hãy kiểm tra ai đang giữ kết nối.","Time pool acquisition separately from SQL. If acquisition takes 900 ms and SQL takes 20 ms, check which callers hold connections."],
  ["Bốn dòng kết quả vẫn có thể cần đọc hàng nghìn trang. Trên bản thử nghiệm, so số dòng và số block trong EXPLAIN (ANALYZE, BUFFERS).","Four rows may require thousands of pages. Compare rows and blocks in EXPLAIN (ANALYZE, BUFFERS) on a test database."],
  ["Dùng ràng buộc duy nhất trên cặp chuyến và ghế trong bảng giữ chỗ đang hiệu lực. Nếu ghi trùng, báo ghế vừa được đặt. Thử hai yêu cầu đồng thời.","Enforce a unique trip and seat pair on active reservations. Handle a conflict as an unavailable seat. Test two simultaneous requests."],
  ["Timeout chưa cho biết tiền đã bị trừ hay chưa. Tra cứu giao dịch cũ. Chỉ thử lại với cùng khóa khi cổng hỗ trợ và khóa còn hiệu lực.","A timeout leaves the charge unknown. Look up the original transaction. Retry with the same key only if the provider supports it and the key is still valid."]
 ];
 const order=lang==="en"?[3,0,1,2]:[0,1,2,3];
 list.innerHTML=order.map(i=>{
   const u=UDEMY[i];
   const c=copy[i],courseLang=i===3&&lang==="en"?"EN":"VI";
   const action=L("Xem giáo trình và học phí","View syllabus and price");
   const question=u[lang].replace(/ · (VI|English)$/,"");
   return '<article class="course-tile">'+
     '<a class="course-link" href="'+esc(u.url)+'" target="_blank" rel="noopener noreferrer" aria-label="'+esc(u.title+' · '+courseLang+' · '+action)+'">'+
       '<strong>'+esc(u.title)+'</strong><small>'+courseLang+'</small><span aria-hidden="true">↗</span></a>'+
     '<details class="course-info" data-key="'+i+'"'+(expanded.has(String(i))?' open':'')+'>'+
       '<summary>'+esc(question)+'</summary>'+
       '<div class="course-inner"><p>'+L(c[0],c[1])+'</p><p><b>'+L("Ví dụ từ TechCraft","TechCraft example")+'</b> · '+esc(L(...answers[i]))+'</p></div>'+
     '</details></article>';
 }).join("");
 for(const d of list.querySelectorAll("details")){
   let wasOpen=d.open;
   d.ontoggle=()=>{
     if(d.open&&!wasOpen)report("tc_course_preview",currentRepo(),{click_target:UDEMY[Number(d.dataset.key)].title,cta_position:"course_list"});
     wasOpen=d.open;
   };
 }
}
// The numbers below are teaching examples, never production telemetry.
const incidentNotes={
 pool:{
  vi:["API timeout dù CPU database chỉ 20%","Proxy → Chờ pool → SQL → Phản hồi",
    "Ngân sách 1.000 ms. Một request mất 40 ms ở proxy, 950 ms chờ kết nối và 20 ms chạy SQL. Tổng 1.010 ms, dù truy vấn rất nhanh.",
    "Giữ nguyên tải. Tách thời gian đợi pool khỏi thời gian giữ kết nối. Kiểm tra xem ứng dụng có giữ kết nối trong lúc gọi dịch vụ ngoài hay không.",
    "Nếu có thể tách lời gọi mạng khỏi giao dịch mà vẫn giữ đúng nghiệp vụ, hãy đo lại ở cùng tải. Với thời gian chờ còn 300 ms và các phần khác giữ nguyên, tổng sẽ là 360 ms. Theo dõi cả lỗi và p95.",
    "Nếu bản thân database đã quá tải, tăng số kết nối có thể kéo dài thời gian chạy SQL."],
  en:["API timeout at 20% database CPU","Proxy → Pool wait → SQL → Response",
    "With a 1,000 ms budget, one request spends 40 ms at the proxy, 950 ms waiting for a connection and 20 ms on SQL. Even fast SQL leaves a total of 1,010 ms.",
    "Keep the load fixed. Measure pool wait and connection hold time separately. Check for connections held during external calls.",
    "If business rules allow moving network calls outside the transaction, retest at the same load. Cutting the wait to 300 ms with everything else fixed gives 360 ms total. Check error rate and p95 too.",
    "If the database is already saturated, adding connections can slow down queries."],
  source:"production-incident-handbook/blob/main/playbooks/01-api-timeout-low-db-cpu.md"
 },
 vacuum:{
  vi:["Xóa nửa bảng, vì sao ổ đĩa vẫn đầy?","Snapshot cũ → DELETE → VACUUM → Tái sử dụng",
    "Một bảng thử nghiệm có một triệu dòng. Phiên A giữ snapshot trước khi phiên B xóa 500.000 dòng và commit. Phiên đọc mới thấy nửa triệu dòng, còn kích thước tệp gần như cũ.",
    "Trên dữ liệu thử, giữ một snapshot REPEATABLE READ bằng cách đọc bảng ở A. So số dòng A thấy với một phiên mới. Kiểm tra tuổi giao dịch, n_dead_tup ước tính và pg_relation_size của bảng.",
    "Kết thúc phiên thử A. Khi không còn snapshot cần các dòng cũ, chạy VACUUM thường trên bảng thử và ghi thêm dữ liệu tương tự. Quan sát khả năng dùng lại chỗ trống và tốc độ tăng tệp.",
    "VACUUM thường không đảm bảo trả dung lượng về hệ điều hành. Đừng chọn VACUUM FULL chỉ từ biểu đồ ổ đĩa. Viết lại bảng cần khóa mạnh và thêm dung lượng."],
  en:["Half the rows are gone. Why is the disk still full?","Old snapshot → DELETE → VACUUM → Reuse",
    "A test table has a million rows. A holds an earlier snapshot while B deletes 500,000 rows and commits. A fresh reader sees half a million rows, but the file barely shrinks.",
    "In a sandbox, read the table in a REPEATABLE READ transaction in A. Compare its count with a fresh session. Inspect transaction age, estimated n_dead_tup and the table’s pg_relation_size.",
    "End A. Once no snapshot needs those versions, run ordinary VACUUM on the test table and insert similar data. Check space reuse and file growth.",
    "Ordinary VACUUM does not guarantee returning space to the OS. A disk chart alone cannot justify VACUUM FULL. Rewriting a table takes a strong lock and extra space."],
  source:"database-internals/blob/main/02-mvcc-and-autovacuum/README.md"
 },
 pending:{
  vi:["Đã trừ tiền, đơn vẫn Pending","Yêu cầu → Timeout → Đối soát → Cập nhật",
    "Cổng ghi nhận thành công sau 2 giây. API timeout ở giây thứ 3. Webhook đến ở giây thứ 12. Trong 9 giây chờ, khách bấm thanh toán lại.",
    "Tra mã giao dịch trên cổng và mã đơn nội bộ. Khi trạng thái chưa rõ, hiển thị đang xác minh. Không tạo giao dịch mới chỉ vì client mất phản hồi.",
    "Mô phỏng mất phản hồi, sau đó phát cùng webhook hai lần. Xác thực sự kiện, ghi mã sự kiện cùng thay đổi trạng thái trong một giao dịch và chặn chuyển trạng thái lặp theo mã thanh toán. Kiểm tra một lần thu tiền và một lần giao hàng.",
    "Nếu webhook không đến, cần tác vụ đối soát. Khóa chống trùng hết hạn không chứng minh giao dịch cũ thất bại."],
  en:["Payment succeeded but the order is pending","Request → Timeout → Reconcile → Update",
    "The gateway records success at 2 s. The API times out at 3 s. A webhook arrives at 12 s. During that nine-second gap the customer taps Pay again.",
    "Look up the gateway transaction and internal order. Show a verification state while the outcome is unknown. A lost response alone cannot justify a new charge.",
    "Drop the response and replay the same webhook twice. Authenticate it, record its event ID atomically with the state update and guard against duplicate transitions for that payment. Verify one charge and one fulfillment.",
    "Reconcile separately if the webhook never arrives. An expired idempotency key does not establish that the previous charge failed."],
  source:"distributed-systems-patterns/blob/main/patterns/02-transactional-outbox-cdc.md"
 }
};
function incidentBody(note){
 const [,flow,...steps]=note[lang];
 const labels=lang==="vi"?["Dữ liệu giả lập","Kiểm tra đầu tiên","Thử và đối chiếu","Giới hạn"]:["Simulated data","First check","Test and verify","Limits"];
 return '<div class="incident-flow">'+esc(flow)+'</div>'+steps.map((s,i)=>'<h3>'+labels[i]+'</h3><p>'+esc(s)+'</p>').join("");
}

function renderCases(){
 const L=(vi,en)=>lang==="vi"?vi:en;
 const rows=[
 ["API chậm dù CPU thấp","Slow API, low CPU","connection-pool","developer-roadmap","Đo thời gian chờ kết nối trước khi tăng pool.","Measure connection waits before growing the pool.",2114789,"Backend Internals",0],
 ["Truy vấn SQL chậm","Slow SQL query","index-scan","awesome-database-learning","So sánh số trang cần đọc khi quét bảng và khi dùng index.","Compare the pages read by a full scan and an index scan.",2115129,"Database Internals",1],
 ["Một đơn bị trừ tiền hai lần","A duplicate charge","idempotency","system-design-101","Thử cho retry đến sau khi khóa chống trùng hết hạn.","Retry after the idempotency key expires.",2186651,"Payment System",3],
 ["Cache hết hạn đồng loạt","Cache stampede","stampede","awesome-redis","So sánh lượng truy vấn khi gộp các lượt đọc trùng.","Compare query counts with and without request coalescing.",2116449,"Caching Strategies",0],
 ["MVCC","MVCC","vacuum",null,"","",2115129,"Database Internals",1]
 ];
 const open=new Set(Array.from(el("case-routes").querySelectorAll("details[open]"),d=>d.dataset.lab));
 el("case-routes").innerHTML=rows.map(([vi,en,lab,slug,p,q,id,title,i],idx)=>{
   const u=UDEMY[i];
   const key=({"connection-pool":"pool",idempotency:"pending",vacuum:"vacuum"})[lab];
   const note=incidentNotes[key];
   const link=(url,text,external=false)=>'<a href="'+esc(url)+'"'+(external?' target="_blank" rel="noopener noreferrer"':'')+'>'+esc(text)+(external?" ↗":" →")+'</a>';
   const intro=note?incidentBody(note):'<p>'+L(p,q)+'</p>';
   const practice=lab==="vacuum"
     ?link("https://www.postgresql.org/docs/current/routine-vacuuming.html",L("Tài liệu PostgreSQL · EN","PostgreSQL documentation"),true)
     :link('/playgrounds/'+lab+'/'+lang+'/',L("Thử mô phỏng","Run the simulation"));
   const reading=note
     ?link("https://github.com/techcraft-official/"+note.source,L("Xem hướng dẫn trên GitHub","Read the GitHub guide · VI"),true)
     :link(AWESOME_URL+'repo/'+slug+'/'+lang+'/',L("Xem bài tập và lời giải","Explore the case and solution"));
   return '<details class="case-route" id="case-'+(key||lab)+'" data-lab="'+lab+'" '+(open.has(lab)?'open':'')+'><summary><small>0'+(idx+1)+'</small>'+esc(note?note[lang][0]:L(vi,en))+'</summary><div>'+
     intro+(lab==="vacuum"?reading+practice:practice+reading)+
     '<small>'+L("HỌC CHUYÊN SÂU","FURTHER STUDY")+'</small>'+
     link("https://www.patreon.com/collection/"+id,"Dev Insider · "+title+(lang==="en"?" (VI)":""),true)+
     link(u.url,"Udemy · "+u.title+(lang==="en"&&i!==3?" (VI)":""),true)+'</div></details>';
 }).join("");
 for(const d of el("case-routes").querySelectorAll(".case-route")){
   let previous=d.open;
   d.ontoggle=()=>{
     if(d.open&&!previous)report("tc_case_open",currentRepo(),{case_id:d.id,cta_position:"case_study"});
     previous=d.open;
   };
 }
 el("all-topics").textContent=L("Các bộ tài liệu theo chuyên ngành","More resources by discipline");
}
