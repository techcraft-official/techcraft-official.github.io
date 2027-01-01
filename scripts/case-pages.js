// Each model has its own state. No events are sent to a real gateway.
function wireCase(scope, key) {
  const L = (vi,en) => lang === "vi" ? vi : en;
  const box = scope.querySelector(".case-model");
  box.hidden=false;
  const result = box.querySelector("output");
  const button = scope.querySelector("[data-copy-case]");
  const event = (action) => report("tc_case_step", currentRepo(), {case_id:"case-"+key, case_action:action});
  button.onclick = async () => {
    const url = new URL(button.dataset.copyCase, location.origin).href;
    try {
      await navigator.clipboard.writeText(url);
      button.textContent = L("Đã sao chép link","Link copied");
      report("tc_case_copy",currentRepo(),{case_id:"case-"+key});
    } catch {
      const field = scope.querySelector(".case-url");
      field.hidden=false; field.value=url; field.focus(); field.select();
    }
  };
  if (key === "pending") {
    let paid, deliveries, received, missing, reconciled;
    const draw = (message) => {
      result.innerHTML = '<span class="case-kpi"><b>'+L("Đã thu","Charges")+' · 1</b><b>Webhook · '+received+'</b><b>'+L("Giao hàng","Fulfillments")+' · '+deliveries+'</b></span><strong>'+
        (paid ? L("Đã thanh toán","Paid") : L("Đang xác minh","Pending"))+'</strong> · '+message;
      for (const b of box.querySelectorAll("button")) {
        b.disabled = (b.value==="drop" && (missing || paid)) ||
          (b.value==="repeat" && received===0) || (b.value==="send" && received>0) ||
          (b.value==="check" && reconciled);
      }
    };
    function reset() {
      paid=false; deliveries=received=0; missing=reconciled=false;
      draw(L("Giây 3 · API hết thời gian chờ. Cổng đã thu tiền. Đừng tạo lệnh thu mới.","3 s · The API timed out. The gateway charged once. Do not issue another charge."));
    }
    reset();
    box.onclick = e => {
      const action=e.target.closest("button")?.value;
      if (!action) return;
      event(action);
      if(action==="reset") return reset();
      if(action==="drop") {
        missing=true;
        return draw(L("Giây 12 · Không nhận được sự kiện. Hãy tra cứu giao dịch tại cổng.","12 s · No event arrived. Check the transaction with the gateway."));
      }
      if(action==="repeat") {
        received++;
        return draw(L("Mã sự kiện đã ghi nhận. Bỏ qua bản trùng, không giao lần nữa.","Event ID already recorded. Ignore the duplicate without fulfilling twice."));
      }
      const wasPaid=paid;
      if(action==="check") reconciled=true;
      else received++;
      // One successful payment. Fulfillment is guarded by the payment ID, even across sources.
      if(!paid){ paid=true; deliveries++; }
      draw(wasPaid ? L("Đơn đã xử lý. Hai nguồn xác nhận cùng một khoản thu.","Already processed. Both sources confirm the same payment.") :
          action==="check" ? L("Đối soát xác nhận đã thu. Ghi nhận thành công và giao một lần.","Reconciliation confirms success. Mark paid and fulfill once.") :
          L("Webhook hợp lệ đến trễ. Ghi nhận sự kiện và giao một lần.","A delayed, valid webhook arrived. Record it and fulfill once."));
    };
  } else if (key === "pool") {
    const input=box.querySelector("input");
    function update() {
      const hold=Number(input.value), total=40+hold+20;
      result.innerHTML='<strong>'+total+' ms</strong> · '+(total<=1000 ? L("Trong ngân sách","Within budget") : L("Quá hạn","Over budget"))+
        '<br>40 + '+hold+' + 20 = '+total+' ms';
    }
    input.oninput=update;
    input.onchange=()=>event("hold");
    box.querySelector("button").onclick=()=>{input.value=300; update();event("shorter")};
    update();
  } else {
    const steps=[
      L("Sau DELETE · A thấy 1.000.000 dòng. Phiên mới thấy 500.000. Snapshot A vẫn cần phiên bản cũ.","After DELETE · A sees 1,000,000 rows. A new session sees 500,000. A still needs the old versions."),
      L("A đã kết thúc. Phiên mới thấy 500.000 dòng. Giả sử không còn snapshot nào cần các bản cũ.","A has ended. A new session sees 500,000 rows. Assume no snapshot still needs old versions."),
      L("Sau VACUUM · 500.000 dòng còn sống. Khoảng trống có thể dùng lại. Tệp có thể vẫn lớn như cũ.","After VACUUM · 500,000 live rows. Space is reusable. The file may remain the same size."),
      L("Ghi thêm 500.000 dòng cùng cỡ. Tổng cộng 1.000.000 dòng. Đo lại kích thước để kiểm tra mức tái sử dụng.","Insert 500,000 similar rows. Total 1,000,000. Measure file size again to check reuse.")
    ];
    let i=0;
    const next=box.querySelector("button");
    function draw(){
      result.textContent=steps[i];
      next.textContent=[L("Kết thúc phiên A","End session A"),L("Chạy VACUUM thử","Simulate VACUUM"),L("Thêm 500.000 dòng","Insert 500,000 rows"),L("Làm lại","Restart")][i];
    }
    next.onclick=()=>{i=(i+1)%4;draw();event("snapshot_"+i)};
    draw();
  }
}
