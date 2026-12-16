"""오늘의 행운: Streamlit 룰렛 / 사다리타기 / 제비뽑기 앱.

실행 방법:
    python -m pip install streamlit
    python -m streamlit run app.py
"""

import json
import secrets

import streamlit as st
import streamlit.components.v1 as components


def make_ladder(count, rows=8):
    """각 행에서 가로줄이 겹치지 않는 무작위 사다리를 만든다."""
    bridges = []
    for _ in range(rows):
        row = []
        column = 0
        while column < count - 1:
            if secrets.randbelow(3) == 0:
                row.append(column)
                column += 2
            else:
                column += 1
        bridges.append(row)
    return bridges


def ladder_path(start, bridges):
    """선택된 참가자의 시작 열부터 사다리 끝까지의 열을 계산한다."""
    column = start
    path = [column]
    for bridge_list in bridges:
        row = set(bridge_list)
        if column in row:
            column += 1
        elif column - 1 in row:
            column -= 1
        path.append(column)
    return path


def participant_names(raw_names, count):
    """한 줄에 한 명씩, 비어 있는 줄은 기본 번호 이름으로 사용한다."""
    lines = raw_names.split("\n")
    return [(lines[i].strip()[:30] if i < len(lines) else "") for i in range(count)]


def render_stage(count, method, winner, bridges, prize, names):
    """세 가지 추첨 방식의 그림과 결과 화면을 생성한다."""
    payload = {
        "count": count,
        "method": method,
        "winner": winner,
        "bridges": bridges,
        "prize": prize,
        "names": names,
    }
    # 사용자 입력이 HTML script 태그를 끝내지 못하도록 이스케이프한다.
    data = json.dumps(payload, ensure_ascii=False).replace("<", "\\u003c")
    html = r'''<!doctype html>
<html lang="ko"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<style>
  * { box-sizing: border-box; }
  body { margin: 0; font-family: Pretendard, 'Malgun Gothic', system-ui, sans-serif; color: #26243a; }
  .stage { background: #fff; border: 1px solid #eae9f3; border-radius: 20px; padding: 22px; min-height: 520px; }
  .header { display: flex; justify-content: space-between; align-items: start; gap: 10px; }
  h2 { margin: 0; font-size: 17px; letter-spacing: -.04em; }
  .sub { color: #9694a9; font-size: 12px; margin: 7px 0 0; }
  .badge { border-radius: 99px; padding: 8px 12px; color: #7667ed; background: #f4f2ff; font-weight: 700; font-size: 12px; white-space: nowrap; }
  .area { height: 370px; display: flex; justify-content: center; align-items: center; overflow: hidden; }
  .wheel-wrap { width: min(330px, 82vw); height: min(330px, 82vw); border: 8px solid #fff; position: relative; border-radius: 50%; box-shadow: 0 0 0 1px #eeebfa, 0 12px 35px #5645a92b; }
  canvas { display: block; border-radius: 50%; width: 100%; height: 100%; }
  .pointer { position: absolute; left: 50%; top: -17px; z-index: 2; transform: translateX(-50%); width: 0; height: 0; border-left: 11px solid transparent; border-right: 11px solid transparent; border-top: 23px solid #3e365e; }
  .hub { position: absolute; left: 50%; top: 50%; transform: translate(-50%,-50%); display: grid; place-items: center; width: 44px; height: 44px; border-radius: 50%; background: white; border: 5px solid #f5f2ff; color: #7667ed; font-weight: 800; }
  .ladder-scroll { max-width: 100%; overflow: auto; background: #faf9ff; border-radius: 14px; }
  svg { display: block; margin: auto; min-width: 100%; }
  .number-button { cursor: pointer; outline: none; }
  .number-button rect { fill: #f0edff; stroke: #ded9ff; }
  .number-button:hover rect, .number-button:focus rect { fill: #ddd7ff; stroke: #7767ef; stroke-width: 2; }
  .cards { display: grid; grid-template-columns: repeat(auto-fit, minmax(100px, 1fr)); gap: 10px; width: 100%; max-height: 345px; overflow: auto; padding: 6px; }
  .card { min-height: 96px; border: 1px solid #ddd9fa; border-radius: 14px; background: #f5f3ff; color: #6555d7; cursor: pointer; font: inherit; display: grid; place-content: center; gap: 7px; text-align: center; }
  .card:hover, .card:focus-visible { border-color: #7969f1; background: #eeebff; outline: 2px solid #b2aaff; }
  .card span { font-size: 12px; overflow-wrap: anywhere; }
  .card strong { font-size: 16px; }
  .card[data-state="win"] { background: #7565ef; border-color: #7565ef; color: white; }
  .card[data-state="lose"] { background: #f4f4f7; color: #9191a2; border-color: #e6e6ec; }
  .result { min-height: 56px; border-radius: 12px; background: #f7f6ff; color: #85819b; font-size: 13px; display: flex; justify-content: center; align-items: center; text-align: center; padding: 12px; }
  .result strong { color: #6554e9; font-size: 16px; }
  @media (max-width: 400px) { .stage { padding: 14px; } .area { height: 350px; } }
</style></head><body>
<div class="stage"><div class="header"><div><h2 id="title"></h2><p class="sub" id="sub"></p></div><div class="badge" id="badge"></div></div>
<div class="area" id="area"></div><div class="result" id="result" role="status" aria-live="polite">✧ &nbsp;행운의 주인공을 기다리는 중</div></div>
<script>
const data = __DATA__;
const $ = id => document.getElementById(id);
const colors = ['#7869ef','#f49a89','#f4c76b','#7ccab8','#83b9eb','#b795e8','#ec9fc3','#9bcfa5','#f0b775','#8b9de6'];
const reduced = matchMedia('(prefers-reduced-motion: reduce)').matches;
$('badge').textContent = `참가자 ${data.count}명`;
const titles = {wheel:'행운의 룰렛', ladder:'두근두근 사다리', cards:'행운의 제비뽑기'};
const subtitles = {wheel:'버튼을 눌러 룰렛을 돌려보세요', ladder:'위쪽 번호를 눌러 사다리를 내려가 보세요', cards:'참가자 카드를 눌러 제비를 열어보세요'};
$('title').textContent = titles[data.method];
$('sub').textContent = subtitles[data.method];
function person(i) { return data.names[i] ? `${i+1}번 ${data.names[i]}` : `${i+1}번 참가자`; }
function setResult(text, win=false) {
  const result=$('result'); result.replaceChildren();
  if (win) { const strong=document.createElement('strong'); strong.textContent=`✦ ${text}`; result.append(strong); }
  else result.textContent=`✧ ${text}`;
}
function showWinner() { setResult(`오늘의 행운은 ${person(data.winner)}!`, true); }
function wheel() {
  $('area').innerHTML = '<div class="wheel-wrap"><span class="pointer"></span><canvas width="900" height="900" aria-label="참가자 룰렛"></canvas><span class="hub">✦</span></div>';
  const canvas = document.querySelector('canvas'), ctx = canvas.getContext('2d'), r = 450, a = Math.PI * 2 / data.count;
  for (let i = 0; i < data.count; i++) {
    const start = -Math.PI / 2 - a / 2 + i * a;
    ctx.beginPath(); ctx.moveTo(r,r); ctx.arc(r,r,r-2,start,start+a); ctx.closePath();
    ctx.fillStyle = colors[i % colors.length]; ctx.fill(); ctx.strokeStyle = '#ffffffc0'; ctx.lineWidth = 3; ctx.stroke();
    ctx.save(); ctx.translate(r,r); ctx.rotate(-Math.PI / 2 + i * a); ctx.textAlign = 'center'; ctx.textBaseline = 'middle'; ctx.fillStyle = '#fff';
    ctx.font = `bold ${data.count > 14 ? 30 : data.count > 9 ? 35 : 42}px system-ui, sans-serif`;
    const label = data.count <= 8 && data.names[i] ? `${i+1} ${Array.from(data.names[i]).slice(0,3).join('')}` : (data.count > 12 ? String(i+1) : `${i+1}번`);
    ctx.fillText(label, r*.71, 0, r*.54); ctx.restore();
  }
  if (data.winner !== null) {
    $('result').textContent = '✧ 행운의 주인공을 찾고 있어요...';
    const duration = reduced ? 100 : 3500, degrees = 360*5 + (360 - data.winner*360/data.count)%360;
    requestAnimationFrame(() => requestAnimationFrame(() => {canvas.style.transition = `transform ${duration}ms cubic-bezier(.12,.75,.12,1)`; canvas.style.transform = `rotate(${degrees}deg)`;}));
    setTimeout(showWinner, duration + 100);
  }
}
function ladder() {
  const rows = data.bridges.length, gap = 68, left = 40, top = 56, bottom = 290, rowGap = (bottom-top)/(rows+1);
  const x = i => left+i*gap, width = left*2+gap*(data.count-1), NS = 'http://www.w3.org/2000/svg';
  const scroll = document.createElement('div'); scroll.className = 'ladder-scroll'; const svg = document.createElementNS(NS,'svg');
  svg.setAttribute('width', width); svg.setAttribute('height', 345); svg.setAttribute('viewBox', `0 0 ${width} 345`); svg.setAttribute('role','group'); svg.setAttribute('aria-label','참가자 사다리'); scroll.append(svg); $('area').append(scroll);
  function el(name, attrs, text) { const e=document.createElementNS(NS,name); for(const [k,v] of Object.entries(attrs)) e.setAttribute(k,v); if(text!==undefined)e.textContent=text; svg.append(e); return e; }
  let busy = false;
  $('result').textContent = '✧ 위쪽 참가자 번호를 눌러 주세요';
  for (let i=0;i<data.count;i++) {
    el('line',{x1:x(i),y1:top,x2:x(i),y2:bottom,stroke:'#d2cfee','stroke-width':3,'stroke-linecap':'round'});
    const button = el('g',{class:'number-button',role:'button',tabindex:'0','aria-label':`${person(i)} 선택`});
    button.append(el('rect',{x:x(i)-24,y:3,width:48,height:29,rx:9}));
    button.append(el('text',{x:x(i),y:23,'text-anchor':'middle',fill:'#5c4cd4','font-size':13,'font-weight':700},`${i+1}번`));
    if (data.names[i]) button.append(el('text',{x:x(i),y:45,'text-anchor':'middle',fill:'#77728e','font-size':10},Array.from(data.names[i]).slice(0,5).join('')));
    button.addEventListener('click', () => choose(i));
    button.addEventListener('keydown', event => { if (event.key === 'Enter' || event.key === ' ') {event.preventDefault(); choose(i);} });
    el('circle',{cx:x(i),cy:bottom+20,r:13,fill:'#edeafb'});
    el('text',{x:x(i),y:bottom+24,'text-anchor':'middle',fill:'#aaa4c8','font-size':12,'font-weight':800},'?');
  }
  data.bridges.forEach((row,j) => row.forEach(i => el('line',{x1:x(i),y1:top+rowGap*(j+1),x2:x(i+1),y2:top+rowGap*(j+1),stroke:'#b8b2dc','stroke-width':3,'stroke-linecap':'round'})));
  function choose(start) {
    if (busy) return;
    busy = true;
    svg.querySelector('.active-route')?.remove();
    setResult(`${person(start)}의 사다리를 내려가는 중...`);
    let column = start;
    const points = [`${x(column)},${top}`];
    for (let j=0; j<rows; j++) {
      const y=top+rowGap*(j+1), row=data.bridges[j];
      points.push(`${x(column)},${y}`);
      if (row.includes(column)) column++; else if (row.includes(column-1)) column--;
      points.push(`${x(column)},${y}`);
    }
    const end=column; points.push(`${x(end)},${bottom}`);
    const line=el('polyline',{class:'active-route',points:points.join(' '),fill:'none',stroke:'#7666f4','stroke-width':5,'stroke-linecap':'round','stroke-linejoin':'round'});
    const length=line.getTotalLength(); line.style.strokeDasharray=length; line.style.strokeDashoffset=length; void line.getBoundingClientRect();
    const duration=reduced?100:2400; line.style.transition=`stroke-dashoffset ${duration}ms linear`; line.style.strokeDashoffset='0';
    setTimeout(() => {
      const won = end === data.prize;
      el('circle',{cx:x(end),cy:bottom+20,r:14,fill:won?'#7565f2':'#afb0bf'});
      el('text',{x:x(end),y:bottom+24,'text-anchor':'middle',fill:'#fff','font-size':11,'font-weight':800},won?'★':'×');
      setResult(won ? `${person(start)} 당첨!` : `${person(start)}: 꽝이에요. 다른 번호를 눌러 보세요.`, won);
      busy = false;
    },duration+100);
  }
}
function cards() {
  const grid=document.createElement('div'); grid.className='cards'; grid.setAttribute('aria-label','참가자 제비'); $('area').append(grid);
  setResult('참가자 카드를 눌러 제비를 열어 주세요');
  for (let i=0; i<data.count; i++) {
    const button=document.createElement('button'); button.type='button'; button.className='card'; button.dataset.card=String(i+1);
    button.setAttribute('aria-label', `${person(i)} 제비 열기`);
    const title=document.createElement('strong'); title.textContent=`${i+1}번`;
    const subtitle=document.createElement('span'); subtitle.textContent=data.names[i] || '제비 열기';
    button.append(title, subtitle);
    button.addEventListener('click', () => {
      const won=i === data.prize; button.dataset.state=won?'win':'lose';
      title.textContent=won?'당첨!':'꽝'; subtitle.textContent=person(i);
      button.setAttribute('aria-label', `${person(i)} ${won?'당첨':'꽝'}`);
      setResult(won ? `${person(i)} 당첨!` : `${person(i)}: 꽝이에요. 다른 카드를 열어 보세요.`, won);
    });
    grid.append(button);
  }
}
if (data.method === 'wheel') wheel(); else if (data.method === 'ladder') ladder(); else cards();
</script></body></html>'''
    return html.replace("__DATA__", data)


def main():
    st.set_page_config(page_title="오늘의 행운", page_icon="✦", layout="wide")
    st.markdown(
        """<style>
        .stApp { background: #f5f5fb; }
        .block-container { max-width: 1150px; padding-top: 3rem; }
        h1, h2, h3 { letter-spacing: -.04em; }
        div.stButton > button { background: #6d5dfc; border: 0; color: white; font-weight: 700; min-height: 48px; }
        div.stButton > button:hover { background: #5e4ee5; color: white; }
        </style>""",
        unsafe_allow_html=True,
    )
    st.caption("✦  A LITTLE BIT OF LUCK")
    st.title("오늘의 주인공은 누구?")
    st.write("고민은 잠시 내려놓고, 행운에 맡겨보세요.")

    settings, visual = st.columns([1, 2], gap="large")
    with settings:
        st.subheader("추첨 설정")
        count = int(st.number_input("참가 인원", min_value=2, max_value=20, value=6, step=1, help="2명부터 20명까지 참여할 수 있어요."))
        raw_names = st.text_area("참가자 이름 (선택)", placeholder="이름을 한 줄에 한 명씩 입력하세요", help="입력 순서대로 1번부터 배정돼요. 비워두면 번호로 표시됩니다.", max_chars=1000)
        names = participant_names(raw_names, count)
        if len(raw_names.split("\n")) > count:
            st.caption(f"참가 인원에 맞게 처음 {count}줄만 사용해요.")
        choice = st.radio("추첨 방식", ["룰렛 돌리기", "사다리타기", "제비뽑기"])
        method = {"룰렛 돌리기": "wheel", "사다리타기": "ladder", "제비뽑기": "cards"}[choice]
        button_label = {"wheel": "룰렛 돌리기", "ladder": "새 사다리 만들기", "cards": "새 제비 만들기"}[method]
        pressed = st.button(button_label, type="primary", use_container_width=True)
        notes = {"wheel": "한 번에 한 명의 행운을 뽑아요.", "ladder": "위쪽 번호를 누르면 경로와 결과가 나타나요.", "cards": "참가자 카드를 누르면 제비가 열려요."}
        st.caption(notes[method])

    config = (count, method, tuple(names))
    if st.session_state.get("draw_config") != config:
        st.session_state.draw_config = config
        st.session_state.winner = None
        st.session_state.bridges = make_ladder(count)
        st.session_state.prize = secrets.randbelow(count)
    if pressed:
        if method == "wheel":
            # 운영체제의 안전한 난수로 참가자를 균등하게 뽑는다.
            st.session_state.winner = secrets.randbelow(count)
        else:
            # 새 게임에 사용할 사다리와 단 하나의 당첨 칸을 미리 정한다.
            st.session_state.winner = None
            st.session_state.bridges = make_ladder(count)
            st.session_state.prize = secrets.randbelow(count)

    with visual:
        components.html(
            render_stage(count, method, st.session_state.winner, st.session_state.bridges, st.session_state.prize, names),
            height=560,
            scrolling=True,
        )


if __name__ == "__main__":
    main()
