/* 앱뜰 · 수업별 정보 처리 범위와 교사 자기점검. 외부 호출이나 브라우저 저장을 하지 않습니다. */
(() => {
  'use strict';
  const selector = "[data-apptteul-footer]";
  const mount = () => {
    const anchor = document.querySelector(selector);
    if (!anchor || document.getElementById('tdg-profile')) return;
    const slot = document.createElement('div');
    slot.id = 'tdg-slot';
    slot.setAttribute('lang', 'ko');
    slot.innerHTML = String.raw`
<style>
#tdg-slot,#tdg-sheet{box-sizing:border-box!important;display:block;min-width:0;line-height:normal;letter-spacing:normal;color-scheme:light;isolation:isolate}
#tdg-slot{width:100%;max-width:650px;flex:0 0 auto;margin-inline:auto;padding:1px 6px 4px;position:relative;z-index:1;pointer-events:auto}
#tdg-slot #tdg-profile#tdg-profile{margin:7px auto!important}
#tdg-slot #tdg-profile#tdg-profile summary:focus-visible,#tdg-sheet :focus-visible{outline:3px solid #347b69!important;outline-offset:3px!important}
#tdg-sheet{position:fixed!important;inset:0!important;width:min(680px,calc(100vw - 20px))!important;max-width:none!important;height:fit-content!important;max-height:90vh!important;max-height:90dvh!important;overflow-y:auto!important;overscroll-behavior:contain;margin:auto!important;padding:0 12px 12px!important;color:#13221c!important;border:2px solid #192d23!important;border-radius:18px!important;background:#f7faf7!important;box-shadow:0 12px 70px #061e1f44!important;pointer-events:auto!important;text-align:left;text-shadow:none;touch-action:pan-y;user-select:text}
#tdg-sheet:not([open]){display:none!important}
#tdg-sheet::backdrop{background:rgba(10,23,22,.57)}
#tdg-sheet .tdg-bar{display:flex!important;justify-content:space-between;align-items:center;gap:8px;position:sticky;top:0;z-index:1;background:#f7faf7;color:#12261b;padding:9px 0 7px;font:700 15px/1.4 system-ui,sans-serif}
#tdg-sheet .tdg-close{all:unset;display:block;flex:none;padding:8px 13px;cursor:pointer;border:1px solid #adbcaf;border-radius:12px;background:white;color:#1e3d2b;font:700 14px/1.2 system-ui,sans-serif}
#tdg-sheet .tdg-context{display:block;margin:0 0 6px;padding:10px 13px;border-radius:10px;background:#e2f3ed;color:#172f26;font:500 14px/1.65 system-ui,'Malgun Gothic',sans-serif;letter-spacing:normal;text-align:left;white-space:normal;word-break:keep-all;overflow-wrap:anywhere}
#tdg-sheet #tdg-profile#tdg-profile{margin:9px auto!important;border-radius:14px!important}
#tdg-sheet #tdg-profile#tdg-profile summary{white-space:normal!important;justify-content:center!important;flex-wrap:wrap!important}
#tdg-sheet #tdg-profile#tdg-profile summary svg{height:106px!important;width:106px!important;max-width:106px!important;max-height:106px!important;flex-basis:100%!important}
#tdg-sheet #tdg-profile#tdg-profile summary{display:grid!important;grid-template-columns:106px auto!important;grid-template-rows:auto auto!important;column-gap:16px!important;row-gap:6px!important}
#tdg-sheet #tdg-profile#tdg-profile summary svg{grid-row:1 / 3!important;grid-column:1!important}
#tdg-sheet #tdg-profile#tdg-profile .tdg-t{grid-column:2!important;grid-row:1!important;align-self:end!important;font-size:15px!important}
#tdg-sheet #tdg-profile#tdg-profile .tdg-c{grid-column:2!important;grid-row:2!important;align-self:start!important;justify-self:start!important;font-size:13px!important}
#tdg-sheet #tdg-profile#tdg-profile :is(.tdg-s,.tdg-m){display:none!important}
#tdg-slot{container-type:inline-size}
@container (max-width:380px){
  #tdg-slot #tdg-profile#tdg-profile:not(.tdg-mini) .tdg-m{font-size:0!important}
  #tdg-slot #tdg-profile#tdg-profile:not(.tdg-mini) .tdg-m::after{content:'▾';font-size:15px}
}
@container (max-width:270px){
  #tdg-slot #tdg-profile#tdg-profile .tdg-s{display:none!important}
  #tdg-slot #tdg-profile#tdg-profile:not(.tdg-mini) .tdg-m{display:none!important}
  #tdg-slot #tdg-profile#tdg-profile:not(.tdg-mini) summary{justify-content:center!important}
}

@media print{#tdg-slot,#tdg-sheet{display:none!important}}
</style>
<!--tdg-profile:start--><style id="tdg-pcss">#tdg-pcss#tdg-pcss{display:none!important}#tdg-profile#tdg-profile,#tdg-profile#tdg-profile :where(*:not(svg):not(svg *)){all:revert!important;box-sizing:border-box!important}#tdg-profile#tdg-profile{display:block!important;visibility:visible!important;opacity:1!important;position:static!important;float:none!important;clear:both!important;width:fit-content!important;max-width:100%!important;height:auto!important;min-height:0!important;max-height:none!important;margin:8px auto!important;padding:3px 10px 3px 6px!important;background:#fff!important;color:#10120e!important;border:2px solid #10120e!important;border-radius:999px!important;box-shadow:2px 2px #10120e!important;font:12px/1.5 system-ui,"Malgun Gothic",sans-serif!important;letter-spacing:normal!important;text-transform:none!important;text-align:left!important;text-indent:0!important;overflow:visible!important;overflow-wrap:anywhere!important;word-break:keep-all!important;transform:none!important;filter:none!important;clip:auto!important;clip-path:none!important;pointer-events:auto!important}#tdg-profile#tdg-profile[open]{width:auto!important;max-width:520px!important;padding:8px 12px 10px!important;border-radius:14px!important;box-shadow:3px 3px #10120e!important}#tdg-profile#tdg-profile :where(*:not(svg):not(svg *)){font-family:inherit!important;font-size:inherit!important;line-height:inherit!important;color:inherit!important;letter-spacing:inherit!important;text-transform:none!important;text-align:inherit!important;background:none!important;border:0!important;box-shadow:none!important;transform:none!important;filter:none!important;clip:auto!important;clip-path:none!important;overflow:visible!important;max-height:none!important;float:none!important;position:static!important;visibility:inherit!important;opacity:1!important;pointer-events:auto!important}#tdg-profile#tdg-profile>summary{display:flex!important;flex-wrap:nowrap!important;align-items:center!important;gap:5px!important;min-width:0!important;max-width:100%!important;height:20px!important;line-height:20px!important;margin:0!important;padding:0!important;cursor:pointer!important;list-style:none!important}#tdg-profile#tdg-profile>summary::-webkit-details-marker{display:none!important}#tdg-profile#tdg-profile>summary::marker{content:""!important}#tdg-profile#tdg-profile .tdg-t{display:inline!important;flex:none!important;margin:0!important;padding:0!important;font-weight:700!important;font-size:12px!important;line-height:20px!important;color:#10120e!important;white-space:nowrap!important}#tdg-profile#tdg-profile .tdg-s{display:block!important;flex:0 1 auto!important;min-width:0!important;height:18px!important;line-height:18px!important;margin:0!important;padding:0 6px!important;background:#d4cefe!important;color:#10120e!important;border-radius:999px!important;font-size:11px!important;font-weight:600!important;white-space:nowrap!important;overflow:hidden!important;text-overflow:ellipsis!important}#tdg-profile#tdg-profile .tdg-c{display:inline-block!important;flex:none!important;height:18px!important;line-height:18px!important;margin:0!important;padding:0 6px!important;background:#f0f0e8!important;color:#10120e!important;border-radius:999px!important;font-size:11px!important;font-weight:700!important;white-space:nowrap!important}#tdg-profile#tdg-profile .tdg-c.tdg-c1{background:#ddf23d!important}#tdg-profile#tdg-profile .tdg-m{display:inline!important;flex:none!important;margin:0!important;margin-left:auto!important;padding:0!important;font-size:12px!important;line-height:20px!important;color:#52554f!important;white-space:nowrap!important}#tdg-profile#tdg-profile .tdg-b{display:block!important;margin:8px 0 0!important;padding:8px 2px 0!important;border-top:1px solid #ddddd5!important;font-size:13px!important;line-height:1.55!important}#tdg-profile#tdg-profile:not([open]) .tdg-b{display:none!important}#tdg-profile#tdg-profile .tdg-n{display:block!important;font-weight:700!important;margin:0 0 6px!important}#tdg-profile#tdg-profile .tdg-sh{display:block!important;margin:8px 0 4px!important;padding:0!important;font-size:12px!important;font-weight:700!important;color:#52554f!important}#tdg-profile#tdg-profile ul{display:block!important;list-style:none!important;margin:0 0 8px!important;padding:0!important}#tdg-profile#tdg-profile li{display:flex!important;align-items:baseline!important;gap:8px!important;margin:3px 0!important;padding:0!important;list-style:none!important}#tdg-profile#tdg-profile .tdg-ax li>b{display:block!important;flex:0 0 88px!important;margin:0!important;padding:0!important;font-weight:700!important}#tdg-profile#tdg-profile .tdg-pr li>b{display:block!important;flex:0 0 68px!important;margin:0!important;padding:0!important;font-weight:700!important}#tdg-profile#tdg-profile .tdg-pr li.tdg-wait>b{color:#52554f!important}#tdg-profile#tdg-profile li>.tdg-v{display:block!important;flex:1 1 auto!important;min-width:0!important;margin:0!important;padding:0!important}#tdg-profile#tdg-profile .tdg-u-txt{color:#7b7e76!important}#tdg-profile#tdg-profile .tdg-f{display:block!important;margin:8px 0 0!important;padding:8px 0 0!important;border-top:1px solid #ddddd5!important;color:#52554f!important;font-size:12px!important}#tdg-profile#tdg-profile :where(*)::before,#tdg-profile#tdg-profile :where(*)::after,#tdg-profile#tdg-profile::before,#tdg-profile#tdg-profile::after{content:none!important;display:none!important}#tdg-profile#tdg-profile svg{display:block!important;visibility:visible!important;opacity:1!important;flex:none!important;color:#10120e!important;width:20px!important;height:20px!important;min-width:20px!important;max-width:20px!important;min-height:20px!important;max-height:20px!important;margin:0!important;padding:0!important;border:0!important;outline:none!important;background:none!important;box-shadow:none!important;box-sizing:border-box!important;position:static!important;float:none!important;transform:none!important;filter:none!important;clip:auto!important;clip-path:none!important;overflow:visible!important;pointer-events:none!important}#tdg-profile#tdg-profile svg *{display:inline!important;visibility:visible!important;opacity:1!important;color:#10120e!important;fill-opacity:1!important;stroke-opacity:1!important;stroke-dasharray:none!important;stroke-dashoffset:0!important;stroke-linecap:butt!important;stroke-linejoin:miter!important;transform:none!important;filter:none!important;clip:auto!important;clip-path:none!important;vector-effect:none!important}#tdg-profile#tdg-profile svg .tdg-k{fill:#10120e!important;stroke:none!important}#tdg-profile#tdg-profile svg .tdg-l{fill:#ddf23d!important;stroke:#10120e!important;stroke-width:3px!important}#tdg-profile#tdg-profile svg .tdg-u{fill:#fff!important;stroke:#9a9e95!important;stroke-width:3px!important}#tdg-profile#tdg-profile svg .tdg-g{fill:none!important;stroke:#515849!important;stroke-width:1px!important}#tdg-profile#tdg-profile svg .tdg-a{fill:none!important;stroke:#81867a!important;stroke-width:1px!important}#tdg-profile#tdg-profile svg .tdg-p{fill:#93e8d1!important;fill-opacity:.78!important;stroke:#fff!important;stroke-width:4px!important}#tdg-profile#tdg-profile svg .tdg-d{fill:#fff!important;stroke:none!important}</style><details class="tdg-profile tdg-mini" id="tdg-profile"><summary><svg xmlns="http://www.w3.org/2000/svg" aria-hidden="true" width="20" height="20" viewBox="-104 -104 208 208" style="flex:none;width:20px;height:20px;max-width:20px;margin:0"><polygon points="0,-101 78.96,-62.97 98.47,22.47 43.82,91 -43.82,91 -98.47,22.47 -78.96,-62.97" class="tdg-k" fill="#10120e"/><polygon points="0,-98 76.62,-61.1 60.2,-48.01 0,-77" class="tdg-l" fill="#ddf23d" stroke="#10120e" stroke-width="3"/><polygon points="76.62,-61.1 95.54,21.81 75.07,17.13 60.2,-48.01" class="tdg-l" fill="#ddf23d" stroke="#10120e" stroke-width="3"/><polygon points="95.54,21.81 42.52,88.29 33.41,69.37 75.07,17.13" class="tdg-l" fill="#ddf23d" stroke="#10120e" stroke-width="3"/><polygon points="42.52,88.29 -42.52,88.29 -33.41,69.37 33.41,69.37" class="tdg-l" fill="#ddf23d" stroke="#10120e" stroke-width="3"/><polygon points="-42.52,88.29 -95.54,21.81 -75.07,17.13 -33.41,69.37" class="tdg-l" fill="#ddf23d" stroke="#10120e" stroke-width="3"/><polygon points="-95.54,21.81 -76.62,-61.1 -60.2,-48.01 -75.07,17.13" class="tdg-l" fill="#ddf23d" stroke="#10120e" stroke-width="3"/><polygon points="-76.62,-61.1 0,-98 0,-77 -60.2,-48.01" class="tdg-l" fill="#ddf23d" stroke="#10120e" stroke-width="3"/><polygon points="0,-16 13.86,-8 13.86,8 0,16 -13.86,8 -13.86,-8" class="tdg-g" stroke="#515849" fill="none" stroke-width="1"/><polygon points="0,-32 27.71,-16 27.71,16 0,32 -27.71,16 -27.71,-16" class="tdg-g" stroke="#515849" fill="none" stroke-width="1"/><polygon points="0,-48 41.57,-24 41.57,24 0,48 -41.57,24 -41.57,-24" class="tdg-g" stroke="#515849" fill="none" stroke-width="1"/><polygon points="0,-64 55.43,-32 55.43,32 0,64 -55.43,32 -55.43,-32" class="tdg-g" stroke="#515849" fill="none" stroke-width="1"/><path class="tdg-a" d="M0 0L0 -64" stroke="#81867a" stroke-width="1"/><path class="tdg-a" d="M0 0L55.43 -32" stroke="#81867a" stroke-width="1"/><path class="tdg-a" d="M0 0L55.43 32" stroke="#81867a" stroke-width="1"/><path class="tdg-a" d="M0 0L0 64" stroke="#81867a" stroke-width="1"/><path class="tdg-a" d="M0 0L-55.43 32" stroke="#81867a" stroke-width="1"/><path class="tdg-a" d="M0 0L-55.43 -32" stroke="#81867a" stroke-width="1"/><polygon points="0,-48 13.86,-8 27.71,16 0,16 -27.71,16 -55.43,-32" class="tdg-p" fill="#93e8d1" fill-opacity=".78" stroke="white" stroke-width="4"/><circle class="tdg-d" cx="0" cy="-48" r="5" fill="white"/><circle class="tdg-d" cx="13.86" cy="-8" r="5" fill="white"/><circle class="tdg-d" cx="27.71" cy="16" r="5" fill="white"/><circle class="tdg-d" cx="0" cy="16" r="5" fill="white"/><circle class="tdg-d" cx="-27.71" cy="16" r="5" fill="white"/><circle class="tdg-d" cx="-55.43" cy="-32" r="5" fill="white"/></svg><strong class="tdg-t">정보 처리</strong><span class="tdg-s">학기 이후까지 · 전송 없음</span><span class="tdg-c tdg-c1">원칙 7/7</span><span class="tdg-m">▾</span></summary><div class="tdg-b"><span class="tdg-n">신답룰렛 · 2026-12-20 확인</span><span class="tdg-sh">정보 처리 6항목</span><ul class="tdg-ax"><li><b>정보 민감도</b><span class="tdg-v">일반 활동</span></li><li><b>식별 가능성</b><span class="tdg-v">이름·학번 등</span></li><li><b>수집 범위</b><span class="tdg-v">여러 활동 항목</span></li><li><b>보관 기간</b><span class="tdg-v">학기 이후까지</span></li><li><b>열람 범위</b><span class="tdg-v">학급 안에서</span></li><li><b>외부 전송</b><span class="tdg-v">전송 없음</span></li></ul><span class="tdg-sh">7대 원칙 자기점검 7/7</span><ul class="tdg-pr"><li class="tdg-ok"><b>배움</b><span class="tdg-v">우리 반에서 돌아가며 맡을 일을 정할 때 누구에게나 참여할 기회가 가는지 아이들과 살핍니다.</span></li><li class="tdg-ok"><b>역할</b><span class="tdg-v">구슬이 뽑은 순서를 보고 제가 역할을 맡기 어려운 사정이 있는 아이와 먼저 의논합니다.</span></li><li class="tdg-ok"><b>정보 보호</b><span class="tdg-v">구슬과 결과 영상에 이름이 보이므로 화면에 띄워도 좋은 별칭으로 참가자를 구분합니다.</span></li><li class="tdg-ok"><b>검토</b><span class="tdg-v">같은 별칭을 두 번 넣거나 한 명을 뺐을 때 출발 전 명단에서 알아챌 수 있는지 봅니다.</span></li><li class="tdg-ok"><b>공공성</b><span class="tdg-v">구슬의 움직임을 따라가기 어려운 아이에게는 추첨을 마친 뒤 순서를 천천히 읽어 줍니다.</span></li><li class="tdg-ok"><b>저작물</b><span class="tdg-v">추첨 영상을 수업 밖에 나눌 때는 참여자의 뜻과 화면에 쓰인 그림과 소리의 이용 조건을 확인합니다.</span></li><li class="tdg-ok"><b>설명</b><span class="tdg-v">어떤 일을 추첨으로 정하고 어떤 사정은 따로 의논할지 시작 전에 알려 줍니다.</span></li></ul><span class="tdg-f">개발자가 스스로 점검하고 적은 정보 처리 범위와 7대 원칙 자기점검입니다. 바깥 7칸은 7대 원칙 확인 여부, 가운데 6축은 바깥으로 갈수록 정보를 적게, 짧게, 좁게 다룹니다. 안전 등급이나 점수가 아니며, 교육청 인증이나 학교 심의 결과를 뜻하지 않습니다.</span></div></details><!--tdg-profile:end-->`;
    const profile = slot.querySelector('details');
    const summary = profile.querySelector('summary');
    summary.setAttribute('aria-expanded', 'false');
    summary.setAttribute('aria-haspopup', 'dialog');
    summary.setAttribute('aria-label', '정보 처리 6항목과 교사 자기점검 7개 확인 내용 보기');
    anchor.after(slot);
    const sheet = document.createElement('dialog');
    sheet.id = 'tdg-sheet';
    sheet.lang = 'ko';
    sheet.setAttribute('aria-label', '정보 처리와 교사 자기점검');
    sheet.innerHTML = `<div class="tdg-bar"><span>신답룰렛</span><button type="button" class="tdg-close" autofocus>닫기</button></div><div class="tdg-context">이 기기에 저장한 명단과 교실에 보여 주는 추첨 결과를 포함했습니다. 직접 저장한 결과 영상은 따로 관리합니다. 저장본을 따로 지우지 않으면 학기가 끝난 뒤에도 남을 수 있습니다.</div>`;
    sheet.querySelector('button').addEventListener('click', () => sheet.close());
    sheet.addEventListener('click', event => {
      const bounds = sheet.getBoundingClientRect();
      if (event.target === sheet && (event.clientX < bounds.left || event.clientX > bounds.right || event.clientY < bounds.top || event.clientY > bounds.bottom)) sheet.close();
    });
    sheet.addEventListener('close', () => {
      profile.open = false;
      slot.append(profile);
      slot.style.minHeight = '';
      summary.setAttribute('aria-expanded', 'false');
      sheet.remove();
      summary.focus({preventScroll:true});
    });
    summary.addEventListener('click', event => {
      event.preventDefault();
      if (sheet.open) { sheet.close(); return; }
      if (!slot.isConnected) return;
      const container = slot.closest('dialog[open]') || document.body;
      slot.style.minHeight = slot.offsetHeight + 'px';
      container.append(sheet);
      sheet.append(profile);
      profile.open = true;
      summary.setAttribute('aria-expanded', 'true');
      sheet.showModal();
      sheet.scrollTop = 0;
    });
    for (const el of [slot, sheet]) {
      for (const key of ['pointerdown','touchstart','click','keydown','keyup']) {
        el.addEventListener(key, e => e.stopPropagation());
      }
    }
  };
  mount();
})();
