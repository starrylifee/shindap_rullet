"""신규 학생 맵을 실제 Chromium에서 검사한다. python tests/student_maps.py (Playwright 필요)"""
from pathlib import Path
from urllib.parse import urlsplit

from playwright.sync_api import sync_playwright


ROOT = Path(__file__).resolve().parents[1]
MAPS = ["st_usa", "st_stocking", "st_snowride", "st_candy", "st_rewind", "st_philippines"]


def serve_local(route):
    """게임과 원작은 로컬 파일에서만 읽는다."""
    url = urlsplit(route.request.url)
    file = (ROOT / (url.path[1:] or "index.html")).resolve()
    if url.hostname == "localhost" and ROOT in file.parents and file.is_file():
        route.fulfill(path=file)
    else:
        route.abort()


def inspect_ui(page):
    for w, h in [(1920, 1080), (1366, 768), (390, 844)]:
        page.set_viewport_size({"width": w, "height": h})
        for tab in ["전체", "나라별", "학생제작"]:
            page.locator("#mapTabs").get_by_text(tab, exact=True).click()
            names = page.locator(".m-name").all_text_contents()
            for key in MAPS:
                title = page.evaluate("id => MAPS.find(m => m.id === id).name.slice(5)", key)
                country = key in {"st_usa", "st_philippines"}
                assert (title in names) == (tab != "나라별" or country), (tab, key)
            assert page.evaluate("""() => Array.from(document.querySelectorAll('.map-btn')).every(b => {
                const r = b.getBoundingClientRect(), a = b.querySelector('.m-name').getBoundingClientRect();
                return a.top >= r.top && a.bottom <= r.bottom + 1 && a.left >= r.left && a.right <= r.right + 1;
            })"""), (w, tab)
            if w > 900:
                assert page.evaluate("""() => ['setupScreen','mapGrid','mapTabs'].every(id =>
                    $(id).scrollHeight <= $(id).clientHeight + 1 && $(id).scrollWidth <= $(id).clientWidth + 1)"""), (w, tab)
    page.set_viewport_size({"width": 1366, "height": 768})
    page.locator("#nameInput").fill("\n".join(f"P{i:02d}" for i in range(25)))
    for key in MAPS:
        title = page.evaluate("id => MAPS.find(m => m.id === id).name.slice(5)", key)
        page.locator(".map-btn").filter(has_text=title).click()
        assert page.evaluate("""id => mapChoice === id && MAP_ICONS[id] && sketchParts.length > 0
            && $('miniMap').width > 0 && $('miniName').textContent.includes(currentMapName)
            && $('miniHint').textContent.length && $('miniWrap').scrollHeight <= $('miniWrap').clientHeight + 1""", key)
        if key == "st_philippines":
            assert page.locator(".map-btn.active .m-len i.on").count() == 3
            assert "긴 코스" in page.locator("#miniName").inner_text()
        page.locator("#previewOriginalBtn").click()
        image = page.locator("#originalSketch")
        image.evaluate("el => el.decode()")
        ext = "png" if key == "st_philippines" else "jpg"
        assert image.get_attribute("src") == f"originals/{key[3:]}.{ext}"
        assert image.evaluate("el => el.naturalWidth > 0 && el.naturalHeight > el.naturalWidth")
        page.locator("#originalZoom").click()
        assert page.locator("#originalPaper.zoom").is_visible()
        page.locator("#originalClose").click()
        page.locator("#startBtn").click()
        page.wait_for_function("simT > .05")
        page.locator("#originalBtn").click()
        paused = page.evaluate("simT")
        page.wait_for_timeout(100)
        assert page.evaluate("simT") == paused
        page.locator("#originalClose").click()
        page.wait_for_function("t => simT > t", arg=paused)
        page.locator("#skipBtn").click()
        page.locator("#resultOverlay").wait_for()
        assert page.evaluate("uniqueOrder().length === 25 && uniqueFinish.length === 25")
        page.locator("#resultHomeBtn").click()


# 출발부터 모든 구슬의 실제 결승선 통과까지 확인한다. 결과 바로보기의 강제 종료는 사용하지 않는다.
RACE = """([ids, count, seed, word]) => {
  const random = Math.random, bounce = beepBounce, shake = shakeRunner;
  let rescues = 0;
  shakeRunner = r => { rescues++; shake(r); };
  // 효과음의 음높이 추첨은 실제 시각에 따라 달라지므로 물리 재현에서는 제외한다.
  beepBounce = () => {};
  Math.random = () => ((seed = (Math.imul(seed, 1664525) + 1013904223) >>> 0) / 4294967296);
  try {
    blockEdited = !!word; blockPlace = 'middle'; $('schoolInput').value = word;
    mapChain = ids;
    const map = ids.length > 1 ? makeChainDef() : MAPS.find(m => m.id === ids[0]);
    simT = 0; finishedCount = 0; uniqueFinish = []; gateOpen = false;
    raceToken++; winnerDeclared = false; resultShown = false;
    mode = count === 2 ? 'last' : 'first';
    buildMap(map);
    spawnRunners(Array.from({length: count}, (_, i) => ({name: 'P' + i, count: 1})));
    const lastY = finishY;
    let lag = 0;
    for (let f = 0; f < 60 * 180 && finishedCount < runners.length; f++) {
      if (f === 96) gateOpen = true;
      stepPhysics(DT);
      for (const r of runners) lag = Math.max(lag, r.lagT);
    }
    const expected = mode === 'last' ? uniqueFinish.at(-1) : uniqueFinish[0];
    // 스위스의 삼각 범퍼처럼 멀리 튀어 다니는 구슬은 제자리 끼임과 구분한다.
    // 실제 자동 흔들기와 25초 통과 구제 직전까지 내려오지 못한 경우를 모두 검출한다.
    if (rescues || lag >= JAM_GHOST_SEC - DT || uniqueFinish.length !== count || uniqueOrder().length !== count ||
        !runners.every(r => r.finished && r.y > lastY) || raceWinners[0] !== expected ||
        sketchParts.some(p => p.queue?.length || p.left < 0)) {
      throw Error(JSON.stringify({ids, count, rescues, lag, time: simT, finishedCount, places: uniqueFinish.length}));
    }
    return Number(simT.toFixed(1));
  } finally { Math.random = random; beepBounce = bounce; shakeRunner = shake; }
}"""


# 이어달리기에서 버섯으로 지름이 92까지 커져도 벽이나 회전 날개 끝에 끼지 않아야 한다.
CLEARANCE = """ids => {
  for (const id of ids) {
    buildMap(MAPS.find(m => m.id === id), true);
    const circles = pegs.concat(spinners.map(s => ({x: s.cx, y: s.cy, r: s.len + s.t/2})));
    const check = (p, gap) => {
      if (gap < 92) throw Error(id + ' gap ' + gap.toFixed(1) + ' at ' + p.x + ',' + p.y);
    };
    circles.forEach((p, i) => {
      for (const q of circles.slice(i + 1)) {
        check(p, Math.hypot(q.x - p.x, q.y - p.y) - p.r - q.r);
      }
      for (const w of walls) {
        const dx = w.x2 - w.x1, dy = w.y2 - w.y1;
        const u = Math.max(0, Math.min(1, ((p.x - w.x1)*dx + (p.y - w.y1)*dy) / (dx*dx + dy*dy)));
        check(p, Math.hypot(w.x1 + u*dx - p.x, w.y1 + u*dy - p.y) - p.r - w.t/2);
      }
    });
  }
}"""


MECHANICS = """() => {
  const check = (ok, msg) => { if (!ok) throw Error(msg); };
  const map = id => {
    runners = []; simT = 0; gateOpen = true; blockEdited = false;
    buildMap(MAPS.find(m => m.id === id));
  };
  const part = k => sketchParts.find(p => p.k === k);
  const ball = p => {
    const r = new Runner('P' + runners.length, '', '#ffaacc', p.x, p.y);
    r.vy = 250; runners.push(r); return r;
  };
  const sub = DT / SUBSTEPS;
  const steps = n => { for (let i = 0; i < n; i++) stepPhysics(DT); };
  map('st_stocking');
  const sock = part('stocking'), a = ball(sock), b = ball(sock);
  steps(12);
  check(sock.queue.length === 2 && a.sketchHold.kind === 'queue', 'two wait');
  const d = ball(sock); steps(1);
  check(!sock.queue.length && [a,b,d].every(r => r.sketchHold.kind === 'toe'), 'third releases all');
  steps(46);
  check([a,b,d].every(r => !r.sketchHold && r.y > sock.y + 191), 'sock exit');
  map('st_stocking');
  const tail = ball(part('stocking'));
  steps(205);
  check(!tail.sketchHold && tail.y > part('stocking').y + 191, 'tail timeout');
  map('st_stocking');
  const ticket = ball(part('mint')), express = part('express');
  stepSketch(ticket, sub);
  ticket.y = express.y - 190;
  tickSketch(DT); tickSketch(DT);
  check(runners.length === 2 && runners[1].name === ticket.name, 'one mint twin at sleigh');
  ticket.x = sketchX(express, simT) - express.dir * 70; ticket.y = express.y;
  stepSketch(ticket, sub); moveSketchRider(ticket, .29);
  check(ticket.x === part('santa').x && ticket.y === part('santa').y - 118, 'direct ride to Santa');
  map('st_candy');
  const candy = ball(part('sweet'));
  stepSketch(candy, sub);
  const xy = [candy.x, candy.y];
  steps(179);
  check(candy.sketchHold && candy.x === xy[0] && candy.y === xy[1], 'held 3s');
  steps(1);
  check(!candy.sketchHold, 'released after 3s');
  check(!sugarOpen(1.98) && sugarOpen(2.1) && !sugarOpen(3) && sugarOpen(5.5), 'gate phase');
  map('st_candy');
  const wrapped = Array.from({length: 25}, () => ball(part('sweet')));
  for (const r of wrapped) stepSketch(r, sub);
  check(new Set(wrapped.map(r => r.x + ',' + r.y)).size === wrapped.length, 'separate candy seats');
  map('st_candy');
  const group = Array.from({length: 15}, () => ball(part('sugarDoor')));
  for (const r of group) stepSketch(r, sub);
  steps(29);
  check(group.every(r => part('lolly').seen.has(r) && !r.sketchHold), 'simultaneous portal landing');
  map('st_snowride');
  const slope = walls.find(w => w.sketch === 'snow');
  const snow = ball({x: slope.x1 + 65, y: slope.y1 - 20});
  for (let i = 0; i < 30; i++) sketchWallHit(snow, slope, sub);
  check(snow.sketchHold.kind === 'snowman', 'snowman');
  steps(29); check(snow.sketchHold, 'snowman duration');
  steps(1); check(!snow.sketchHold, 'snowman release');
  map('st_usa');
  const random = Math.random;
  try {
    Math.random = () => 0;
    const gun = part('blaster'), twin = ball(gun), last = ball(gun);
    twin.name = last.name;
    stepSketch(twin, sub); stepSketch(last, sub);
    check(twin.swallowed && !last.swallowed && last.sketchHold?.kind === 'pop', 'preserve last marble');
    moveSketchRider(last, .6);
    check(!last.sketchHold && last.y > gun.y, 'last marble back in play');
  } finally { Math.random = random; }
  map('st_usa');
  const c = ball(part('cola'));
  stepSketch(c, sub);
  sketchWallHit(c, walls.find(w => w.sketch === 'cash'), sub);
  check(c.r > RUNNER_R && c.sketchBuff.kind === 'cola', 'cola on cash');
  items.push(new Item(c.x, c.y, 'grow'));
  steps(1);
  for (let i = 1; i < 180; i++) tickSketch(DT);
  check(!c.sketchBuff && Math.abs(c.r - RUNNER_R * growFactor) < .001, 'cola expires but mushroom stays');
  const wave = ball(part('swim')); stepSketch(wave, sub);
  check(wave.sketchBuff.time === 6 && wave.sketchBuff.scale !== 1, 'swim');
  map('st_rewind');
  const pad = part('rewind'), reset = part('startDial'), marble = ball(pad);
  for (let i = 0; i < 3; i++) {
    marble.x = pad.x; marble.y = pad.y;
    stepSketch(marble, sub);
    check(pad.left === 2-i, 'three rewinds');
    moveSketchRider(marble, .69);
    check(marble.y === reset.y, 'return to start');
  }
  marble.x = pad.x; marble.y = pad.y;
  check(!stepSketch(marble, sub) && !marble.sketchHold, 'spent pad');
  map('st_rewind'); check(part('rewind').left === 3, 'new game resets');
  const local = sketchParts.filter(p => p.k === 'backstep');
  check(local.length === 3 && spinners.length === 5, 'rewind layout');
  simT = .65;
  for (const dial of local) {
    const contact = {x: sketchX(dial, simT), y: dial.y};
    const a = ball(contact), b = ball(contact);
    for (const r of [a, b]) {
      stepSketch(r, sub);
      check(r.sketchHold?.kind === 'rewind', 'moving clock contact');
      moveSketchRider(r, .5);
      check(r.y === dial.toY && r.y < dial.y && r.y > part('startDial').y, 'short rewind');
      r.x = contact.x; r.y = contact.y;
      check(!stepSketch(r, sub) && !r.sketchHold, 'one short rewind per marble per clock');
    }
  }
  const spring = part('spring'), rider = ball(spring);
  stepSketch(rider, sub);
  check(rider.vy < 0 && rider.vx < 0, 'spring launches toward center');
  rider.vy = 240; stepSketch(rider, sub);
  check(rider.vy === 240, 'spring does not trap the same rider');
  mapChain = ['st_swiss', 'st_rewind'];
  const relay = makeChainDef();
  check(!relay.noItems && relay.lightItems, 'keep light items in a student relay');
  buildMap(relay, true);
  check(sketchParts.filter(p => p.k === 'backstep').every(p => p.toY > bgZones[1].y0),
        'short rewinds stay in their map');
  const moving = part('rewind');
  const rewound = ball({x: sketchX(moving, simT), y: moving.y});
  stepSketch(rewound, sub); moveSketchRider(rewound, .69);
  check(rewound.y === part('startDial').y && rewound.y > bgZones[1].y0, 'rewind within its own map');
  map('st_philippines');
  check(finishY >= 8550 && mapLen.st_philippines === 3, 'long course');
  check(!items.length && !holes.length && !pads.length, 'dedicated devices only');
  const mangoes = sketchParts.filter(p => p.k === 'mango');
  const sails = sketchParts.filter(p => p.k === 'parasail');
  check(mangoes.length === 3 && sails.length === 2 && sails[0].blue && !sails[1].blue, 'fruit and sails');
  const boat = part('ferry'), ice = pegs.find(p => p.sketch === 'haloHalo');
  const flag = part('phFlag'), whale = part('whale');
  check(boat.y < mangoes[0].y && mangoes[2].y < ice.y && ice.y < flag.y &&
        flag.y < sails[0].y && sails[1].y < whale.y && whale.y < finishY, 'drawing order');
  simT = .91;
  const passenger = ball({x:sketchX(boat, simT) - 38, y:boat.y - 84});
  stepSketch(passenger, sub);
  check(passenger.vy < 0 && !passenger.sketchHold, 'moving ferry deflects marbles');
  const fruit = ball(mangoes[0]); stepSketch(fruit, sub);
  check(fruit.sketchBuff.scale < 1 && fruit.sketchBuff.kind === 'mango', 'mango slows');
  for (let i = 0; i < 179; i++) tickSketch(DT);
  check(fruit.sketchBuff.left > 0, 'slow lasts 3 seconds');
  tickSketch(DT); stepSketch(fruit, sub);
  check(!fruit.sketchBuff, 'same fruit does not retrigger');
  for (const sail of sails) {
    const flyer = ball({x:sketchX(sail, simT), y:sail.y});
    stepSketch(flyer, sub);
    check(flyer.sketchBuff.scale > 1 && flyer.sketchBuff.kind === 'parasail', 'sail boosts');
    for (let i = 0; i < 299; i++) tickSketch(DT);
    check(flyer.sketchBuff.left > 0, 'boost lasts 5 seconds');
    tickSketch(DT); check(!flyer.sketchBuff, 'boost expires');
  }
  const arrivals = Array.from({length:6}, () => ball(whale));
  for (const r of arrivals) stepSketch(r, sub);
  check(!whale.left && !arrivals[5].sketchHold, 'five shared returns, then the whale dives');
  for (const r of arrivals.slice(0,5)) {
    moveSketchRider(r, .4);
    check(!r.sketchHold && r.x === flag.x && r.y === flag.y && r.bestY === flag.y, 'flag landing');
    check(!stepSketch(r, sub) && r.vy > 0, 'flag is scenery');
  }
  for (const dx of [-26, 0, 26]) {
    const peg = ball({x:whale.x + dx, y:whale.y - RUNNER_R - 10});
    stepSketch(peg, sub);
    check(peg.vy < 0 && !peg.sketchHold, 'three connected pegs after dive');
  }
  map('st_philippines'); check(part('whale').left === 5, 'fresh whale on restart');
  mapChain = ['st_usa', 'st_philippines', 'st_candy'];
  blockEdited = true; blockPlace = 'middle'; $('schoolInput').value = '신답';
  buildMap(makeChainDef(), true);
  const returning = ball(part('whale'));
  stepSketch(returning, sub); moveSketchRider(returning, .4);
  check(returning.y === part('phFlag').y && returning.y > bgZones[1].y0 &&
    returning.y < bgZones[1].y1, 'flag belongs to this relay leg after inserting letters');
  map('st_japan');
  const up = walls.find(w => w.jp?.art === 'noodle' && w.y2 < w.y1);
  const noodle = ball({ x: up.x1, y: up.y1 });
  noodle.vx = noodle.vy = 0;
  jpWallHit(noodle, up, sub);
  check(noodle.vx * (up.x2 - up.x1) > 0, 'noodle pushes toward exit');
  map('classic'); check(!sketchParts.length && walls.every(w => !w.sketch), 'clear course');
}"""


def inspect_clock(page):
    # 실제 경기 루프에 일정한 화면 갱신 시각을 보낸다. 그리기와 녹화만 제외한다.
    page.evaluate("""() => {
      window.requestAnimationFrame = () => 0;
      render = captureRecFrame = startRecording = updateLiveRank = beepBounce = () => {};
      const check = (ok, msg) => { if (!ok) throw Error(msg); };
      const run = (fps, speed) => {
        let seed = 84709;
        Math.random = () => ((seed = (Math.imul(seed, 1664525) + 1013904223) >>> 0) / 4294967296);
        const entries = Array.from({length:4}, (_,i) => ({name: 'P'+i, count: 1}));
        launchRace(entries, MAPS.find(m => m.id === 'st_stocking'));
        speedMult = speed;
        loop(0);
        for (let f = 1; f <= 3*fps; f++) {
          loop(f * 1000 / fps);
          check(gateOpen === (f/fps >= 1.6), 'countdown at ' + fps);
        }
        check(Math.abs(simT - 3*speed) < 1e-6, 'clock drift at ' + fps);
        return JSON.stringify(runners.map(r => [r.x, r.y, r.vx, r.vy]));
      };
      for (const speed of [1, 4]) {
        const reference = run(60, speed);
        for (const fps of [10, 15, 20, 30, 75, 90, 120, 144]) {
          check(run(fps, speed) === reference, 'different positions at ' + fps);
        }
      }
      const before = simT;
      speedMult = 1;
      originalDialog.showModal(); loop(12000);
      originalDialog.close(); loop(14000);
      check(simT === before, 'catch-up after pause');
      loop(14100);
      check(Math.abs(simT - before - .1) < 1e-6, 'resume');
      loop(45100);
      check(Math.abs(simT - before - .35) < 1e-6, 'long gap cap');
    }""")


def inspect_record_option(page):
    page.locator('button[data-tab="prefs"]').click()
    option = page.locator("#optRecord")
    assert option.is_checked()
    option.uncheck()
    page.reload()
    page.evaluate("soundOn = bgmOn = false")
    assert not option.is_checked()
    page.locator("#startBtn").click()
    page.wait_for_function("simT > .05")
    assert page.evaluate("!recActive && !recorder && !recBlob")
    page.locator("#homeBtn").click()
    page.locator('button[data-tab="prefs"]').click()
    option.check()
    assert page.evaluate("loadState().recordRace")


def main():
    errors = []
    with sync_playwright() as pw:
        browser = pw.chromium.launch(headless=True)
        page = browser.new_page()
        page.set_default_navigation_timeout(90000)
        page.route("**/*", serve_local)
        page.on("pageerror", lambda err: errors.append(str(err)))
        page.goto("http://localhost/")
        page.evaluate("soundOn = bgmOn = false")
        inspect_ui(page)
        inspect_record_option(page)
        inspect_clock(page)
        print("Race clock and recording option OK", flush=True)
        page.reload()
        page.evaluate("soundOn = bgmOn = false")
        page.evaluate(CLEARANCE, MAPS)
        page.evaluate(MECHANICS)
        print("UI and individual devices OK", flush=True)
        for key in MAPS:
            times = [page.evaluate(RACE, [[key], size, seed, ""]) for size, seed in [(2, 9), (25, 2), (25, 93)]]
            print(key, times, flush=True)
        for chain in [["st_usa", "st_stocking", "st_rewind"], ["st_snowride", "st_candy", "st_rewind"],
                      ["classic", "st_stocking", "st_candy"], ["st_usa", "st_philippines", "st_candy"]]:
            print(chain, page.evaluate(RACE, [chain, 25, 37, "신답"]), flush=True)
        relay = ["st_swiss", "st_candy", "st_japan"]
        print(relay, page.evaluate(RACE, [relay, 25, 691, "ABCDEFG"]), flush=True)
        browser.close()
    assert not errors, errors


if __name__ == "__main__":
    main()
