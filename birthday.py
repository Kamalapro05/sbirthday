import os
import webbrowser
from pathlib import Path

# birthday.py
# Run this file to create and open a unique birthday landing page for Swati.
# Enhanced with more celebration actions and a magical thought sequence.

HTML = r"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8" />
<meta name="viewport" content="width=device-width,initial-scale=1" />
<title>Swati — Aurora Bloom Jubilee</title>
<style>
    :root{
        --bg1:#0f1724; --bg2:#1f2a44; --accent:#ffd1e0; --accent2:#8be9fd;
    }
    html,body{height:100%;margin:0;font-family:Inter,ui-sans-serif,system-ui,Roboto,"Helvetica Neue",Arial;}
    body{
        background: radial-gradient(1200px 600px at 10% 10%, rgba(139,233,253,0.08), transparent),
                                radial-gradient(1000px 500px at 90% 90%, rgba(255,209,224,0.06), transparent),
                                linear-gradient(180deg,var(--bg1),var(--bg2));
        color:#fff; overflow:hidden; display:flex; align-items:center; justify-content:center;
    }
    .card{
        width:min(980px,94vw); padding:36px; border-radius:18px;
        background:linear-gradient(180deg, rgba(255,255,255,0.03), rgba(255,255,255,0.02));
        box-shadow: 0 8px 30px rgba(2,6,23,0.6);
        position:relative; overflow:visible;
    }
    h1{
        font-size: clamp(28px, 5vw, 56px); margin:0 0 8px 0; letter-spacing:0.6px;
        background: linear-gradient(90deg,var(--accent),var(--accent2));
        -webkit-background-clip:text; background-clip:text; color:transparent;
        text-shadow: 0 6px 28px rgba(0,0,0,0.6);
    }
    p.lead{margin:0 0 20px 0; opacity:0.86; font-size:18px}
    .tag{
        display:inline-block; padding:6px 12px; border-radius:999px; font-weight:600;
        background:linear-gradient(90deg, rgba(255,255,255,0.04), rgba(255,255,255,0.02));
        color:var(--accent); margin-bottom:12px;
    }
    .btn{
        appearance:none; border:0; padding:12px 18px; border-radius:12px; cursor:pointer;
        background:linear-gradient(90deg,#ff9ccf,#8be9fd); color:#072029; font-weight:700;
        box-shadow: 0 6px 18px rgba(139,233,253,0.12); transition:transform .18s ease;
    }
    .btn:active{transform:translateY(2px) scale(.995);}
    .controls{display:flex; gap:12px; align-items:center; margin-top:18px; flex-wrap:wrap;}
    /* glowing subtitle */
    .subtitle{font-style:italic; opacity:0.9; color:rgba(255,255,255,0.75)}
    /* floating petals / orbs */
    .float-wrap{position:absolute; inset:0; pointer-events:none; overflow:hidden;}
    .orb{
        position:absolute; width:14px; height:14px; border-radius:50%;
        background:radial-gradient(circle at 30% 30%, rgba(255,255,255,0.9), rgba(255,255,255,0.1));
        mix-blend-mode:screen; opacity:0.12; animation:floatUp linear infinite;
    }
    @keyframes floatUp{
        from { transform:translateY(40vh) scale(.6); opacity:0; }
        10% { opacity:.9 }
        to   { transform:translateY(-30vh) scale(1.2); opacity:0; }
    }
    /* message bubble */
    .note{
        margin-top:18px; padding:14px 16px; border-radius:12px; background:rgba(255,255,255,0.02);
        color:rgba(255,255,255,0.88);
    }
    /* small footer */
    .foot{font-size:13px; opacity:0.6; margin-top:14px;}
    /* canvas overlays */
    #party{position:absolute; inset:0; pointer-events:none;}
    #stars{position:absolute; inset:0; pointer-events:none; z-index:0;}
    /* petals (DOM) */
    .petal{
        position:absolute; width:18px; height:30px; border-radius:50% 50% 40% 40%;
        background:linear-gradient(160deg, rgba(255,200,220,0.95), rgba(255,240,180,0.9));
        transform-origin:center;
        opacity:0.95; pointer-events:none; mix-blend-mode:screen;
        animation:fall linear forwards;
    }
    @keyframes fall{
        from { transform:translateY(-20vh) rotate(0deg) scale(.8); opacity:0; }
        10% { opacity:1; }
        to   { transform:translateY(120vh) rotate(720deg) scale(1); opacity:0; }
    }
    /* responsive */
    @media (max-width:640px){
        .card{padding:20px}
        .controls{flex-direction:column; align-items:flex-start}
    }

    /* subtle modal for magical thought */
    .wish-modal{
        position:fixed; inset:0; display:flex; align-items:center; justify-content:center;
        background:linear-gradient(180deg, rgba(0,0,0,0.45), rgba(2,6,23,0.7));
        z-index:40; pointer-events:auto;
    }
    .wish-card{
        width:min(720px,92vw); padding:22px; border-radius:14px; background:linear-gradient(180deg, rgba(255,255,255,0.02), rgba(255,255,255,0.01));
        box-shadow:0 12px 40px rgba(0,0,0,0.6); color:#fff;
    }
    .close-x{cursor:pointer; opacity:0.8; float:right; font-weight:700;}
</style>
</head>
<body>
<div class="card" role="main" aria-labelledby="title">
    <div class="tag">Aurora Bloom Celebration</div>
    <h1 id="title">Swati — the Aurora of Laughter</h1>
    <p class="lead subtitle">Today the sky borrowed her smile: a radiant dance of light, petals, and stardust.</p>

    <div style="display:flex; gap:12px; flex-wrap:wrap; align-items:center;">
        <div class="controls">
            <button class="btn" id="ignite">Ignite the Aurora</button>
            <button class="btn" id="shower">Starlight Shower</button>
            <button class="btn" id="petal">Petal Cascade</button>
            <button class="btn" id="finale">Finale & Wish</button>
            <div style="flex:1"></div>
        </div>
    </div>

    <div class="note" id="message">A curated celebration for Swati: expect drifting petals, playful confetti, and a star-burst finale. Tap "Ignite the Aurora" to begin.</div>
    <div class="foot">Designed with a pinch of magic — for Swati's unforgettable day ✨</div>

    <div class="float-wrap" aria-hidden="true"></div>
    <canvas id="stars"></canvas>
    <canvas id="party"></canvas>
</div>

<!-- wish modal (hidden by default) -->
<div id="wishModal" style="display:none;" aria-hidden="true" class="wish-modal">
    <div class="wish-card" role="dialog" aria-modal="true" aria-labelledby="wishTitle">
        <div style="display:flex; align-items:center;">
            <div id="wishTitle" style="font-weight:800; font-size:20px; flex:1;">A Magic Thought for Swati</div>
            <div class="close-x" id="closeWish">✕</div>
        </div>
        <div id="wishBody" style="margin-top:12px; font-size:16px; color:rgba(255,255,255,0.92); min-height:68px;"></div>
        <div style="margin-top:12px; display:flex; gap:8px;">
            <button class="btn" id="wishAgain">Whisper Again</button>
            <div style="flex:1"></div>
            <button class="btn" id="shareWish" title="Copy the wish text">Copy Wish</button>
        </div>
    </div>
</div>

<script>
(function(){
    const canvas = document.getElementById('party');
    const ctx = canvas.getContext('2d');
    const starsCanvas = document.getElementById('stars');
    const sctx = starsCanvas.getContext('2d');
    let W = canvas.width = starsCanvas.width = innerWidth;
    let H = canvas.height = starsCanvas.height = innerHeight;
    addEventListener('resize', ()=>{ W = canvas.width = starsCanvas.width = innerWidth; H = canvas.height = starsCanvas.height = innerHeight; drawStars(); });

    // draw subtle twinkling starfield on separate canvas
    let starFields = [];
    function drawStars(){
        sctx.clearRect(0,0,W,H);
        starFields = [];
        for(let i=0;i<120;i++){
            const x = Math.random()*W, y = Math.random()*H*0.8;
            const r = Math.random()*1.6 + 0.4;
            const a = 0.6 + Math.random()*0.5;
            starFields.push({x,y,r,a,phase:Math.random()*Math.PI*2});
        }
        for(const s of starFields){
            sctx.beginPath();
            sctx.fillStyle = `rgba(255,255,255,${s.a})`;
            sctx.arc(s.x,s.y,s.r,0,Math.PI*2);
            sctx.fill();
        }
    }
    drawStars();
    // animate tiny twinkle
    function twinkle(){
        sctx.clearRect(0,0,W,H);
        for(const s of starFields){
            const flicker = 0.55 + 0.45 * (0.5 + 0.5*Math.sin(Date.now()/700 + s.phase));
            sctx.beginPath();
            sctx.fillStyle = `rgba(255,255,255,${Math.min(1, s.a * flicker)})`;
            sctx.arc(s.x,s.y,s.r,0,Math.PI*2);
            sctx.fill();
        }
        requestAnimationFrame(twinkle);
    }
    requestAnimationFrame(twinkle);

    // simple particle system for confetti/fireworks
    const particles = [];
    function rand(min,max){ return Math.random()*(max-min)+min }
    function makeBurst(x,y, count, palette, shape='round'){
        for(let i=0;i<count;i++){
            particles.push({
                x,y,
                vx: rand(-8,8),
                vy: rand(-16,-2),
                size: rand(4,12),
                life: rand(50,120),
                hue: palette[Math.floor(Math.random()*palette.length)],
                gravity: 0.22 + Math.random()*0.12,
                decay: 0.965 + Math.random()*0.03,
                shape: shape,
                rot: Math.random()*Math.PI*2,
                vrots: (Math.random()-0.5)*0.2
            });
        }
    }

    const colorPalettes = {
        aurora:['#ffd1e0','#ff9ccf','#8be9fd','#9af7c6','#fff59a'],
        stardust:['#ffffff','#f8e8ff','#c8f7ff','#ffd6b8'],
        confetti:['#ff9ccf','#ffecb3','#9af7c6','#8be9fd','#ffd1e0']
    };

    function update(){
        ctx.clearRect(0,0,W,H);
        for(let i=particles.length-1;i>=0;i--){
            const p = particles[i];
            p.vy += p.gravity;
            p.x += p.vx;
            p.y += p.vy;
            p.vx *= 0.998;
            p.vy *= 0.998;
            p.size *= p.decay;
            p.life--;
            p.rot += p.vrots;
            // draw
            if(p.shape === 'rect'){
                ctx.save();
                ctx.translate(p.x,p.y);
                ctx.rotate(p.rot);
                ctx.fillStyle = p.hue;
                ctx.fillRect(-p.size/2, -p.size/2, p.size, p.size*1.4);
                ctx.restore();
            } else {
                const g = ctx.createRadialGradient(p.x,p.y,0,p.x,p.y,p.size*5);
                g.addColorStop(0, p.hue);
                g.addColorStop(1, 'rgba(0,0,0,0)');
                ctx.fillStyle = g;
                ctx.fillRect(p.x-p.size*3, p.y-p.size*3, p.size*6, p.size*6);
            }
            // remove
            if(p.life <= 0 || p.size < 0.6 || p.y > H + 60){ particles.splice(i,1); }
        }
        requestAnimationFrame(update);
    }
    requestAnimationFrame(update);

    // floating orbs/petals (DOM)
    const floatWrap = document.querySelector('.float-wrap');
    function spawnOrbs(n=12){
        floatWrap.innerHTML = '';
        for(let i=0;i<n;i++){
            const d = document.createElement('div');
            d.className = 'orb';
            const left = Math.random()*100;
            const size = 8 + Math.random()*28;
            d.style.width = d.style.height = size+'px';
            d.style.left = left + '%';
            d.style.bottom = (-Math.random()*30 - 10) + 'vh';
            d.style.opacity = 0.06 + Math.random()*0.2;
            d.style.animationDuration = (8 + Math.random()*16) + 's';
            d.style.animationDelay = (Math.random()*4) + 's';
            d.style.background = `radial-gradient(circle at 30% 30%, rgba(255,255,255,0.9), rgba(255,255,255,0.06))`;
            floatWrap.appendChild(d);
        }
    }
    spawnOrbs(14);

    function spawnPetals(n=30){
        for(let i=0;i<n;i++){
            const p = document.createElement('div');
            p.className = 'petal';
            const left = Math.random()*100;
            const sizeW = 12 + Math.random()*28;
            const sizeH = 20 + Math.random()*38;
            p.style.width = sizeW + 'px';
            p.style.height = sizeH + 'px';
            p.style.left = left + '%';
            p.style.top = (-Math.random()*20 - 10) + 'vh';
            p.style.opacity = 0.85;
            p.style.transform = `rotate(${Math.random()*360}deg) scale(${0.8 + Math.random()*0.6})`;
            p.style.animationDuration = (6 + Math.random()*6) + 's';
            p.style.background = `linear-gradient(${120 + Math.random()*40}deg, rgba(${200+Math.floor(Math.random()*55)},${80+Math.floor(Math.random()*120)},${150+Math.floor(Math.random()*105)},0.98), rgba(255,240,180,0.85))`;
            floatWrap.appendChild(p);
            // remove after animation
            setTimeout(()=>{ p.remove(); }, (8 + Math.random()*6)*1000);
        }
    }

    // simple WebAudio chime sequence
    const AudioCtx = window.AudioContext || window.webkitAudioContext;
    let audioCtx = null;
    function playChime(sequence=[440,660,880], duration=400){
        if(!AudioCtx) return;
        if(!audioCtx) audioCtx = new AudioCtx();
        let t = audioCtx.currentTime;
        for(let i=0;i<sequence.length;i++){
            const o = audioCtx.createOscillator();
            const gain = audioCtx.createGain();
            o.type = 'sine';
            o.frequency.value = sequence[i];
            gain.gain.value = 0;
            o.connect(gain); gain.connect(audioCtx.destination);
            o.start(t + i * (duration/1000));
            gain.gain.linearRampToValueAtTime(0.12, t + i * (duration/1000) + 0.01);
            gain.gain.exponentialRampToValueAtTime(0.001, t + (i+1) * (duration/1000));
            o.stop(t + (i+1) * (duration/1000));
        }
    }

    // controls
    const messageEl = document.getElementById('message');
    document.getElementById('ignite').addEventListener('click', ()=>{
        const cx = innerWidth/2, cy = innerHeight/3;
        makeBurst(cx, cy, 120, colorPalettes.aurora, 'round');
        messageEl.textContent = 'Aurora ignited — petals are dancing!';
        playChime([420,560,720], 320);
        // soft continuing sparkles
        let waves = 0;
        const t = setInterval(()=>{
            makeBurst(cx + rand(-240,240), cy + rand(-160,160), 30, colorPalettes.aurora, 'round');
            waves++;
            if(waves>6) clearInterval(t);
        }, 420);
    });

    document.getElementById('shower').addEventListener('click', ()=>{
        const cx = innerWidth*Math.random(), cy = innerHeight*Math.random()*0.4 + 20;
        makeBurst(cx, cy, 60, colorPalettes.stardust, 'round');
        messageEl.textContent = 'A starlight shower graces Swati — make a wish!';
        playChime([880,1100], 280);
    });

    document.getElementById('petal').addEventListener('click', ()=>{
        spawnPetals(40);
        messageEl.textContent = 'Petal cascade — the garden twirls for you!';
        playChime([520,740,520], 220);
    });

    document.getElementById('finale').addEventListener('click', ()=>{
        // big finale sequence
        const cx = innerWidth/2, cy = innerHeight/3;
        for(let i=0;i<6;i++){
            setTimeout(()=>{ makeBurst(cx + rand(-420,420), cy + rand(-240,240), 140, colorPalettes.confetti, i%2? 'rect':'round'); }, i*380);
        }
        spawnPetals(90);
        messageEl.textContent = 'Finale — a wish takes flight. Speak your magic!';
        playChime([360,480,620,820], 360);
        // open wish modal after a beat
        setTimeout(()=>{ openWishModal(); }, 900);
    });

    // playful automatic intro
    setTimeout(()=>{ document.getElementById('ignite').click(); }, 800);

    // Gift message sequence (typed effect)
    const note = document.getElementById('message');
    const lines = [
        "A curated celebration for Swati: drifting petals, playful confetti, and a star-burst finale.",
        "May your laughter ripple like northern lights and your year bloom like midnight gardens.",
        "May starlight stitch your dreams; may tiny brave joys keep finding you.",
        "Tap the buttons to orchestrate more moments — the Aurora listens."
    ];
    let li = 0;
    function showLine(i){
        const text = lines[i];
        let k=0;
        note.textContent = '';
        const iv = setInterval(()=>{
            note.textContent += text[k++] || '';
            if(k>=text.length){ clearInterval(iv); }
        }, 18);
    }
    setTimeout(()=>{ showLine(li); li++; setInterval(()=>{ if(li>=lines.length) li=0; showLine(li++); }, 5200); }, 1800);

    // Wish modal and magic thought
    const wishModal = document.getElementById('wishModal');
    const wishBody = document.getElementById('wishBody');
    const closeWish = document.getElementById('closeWish');
    const wishAgain = document.getElementById('wishAgain');
    const shareWish = document.getElementById('shareWish');

    const magicalThoughts = [
        "May the moonlight braid your hopes into bright ribbons that guide you home.",
        "May laughter ripple through quiet rooms and turn small days into secret festivals.",
        "May every little kindness you give come back to you as a constellation of warm surprises.",
        "May your year bloom like an aurora — gentle, impossible, and unforgettable."
    ];

    function typeText(el, text, speed=22, cb){
        el.textContent = '';
        let i=0;
        const t = setInterval(()=>{ el.textContent += text[i++] || ''; if(i>text.length) { clearInterval(t); if(cb) cb(); } }, speed);
    }

    function openWishModal(){
        wishModal.style.display = 'flex';
        wishModal.setAttribute('aria-hidden','false');
        const idx = Math.floor(Math.random()*magicalThoughts.length);
        typeText(wishBody, magicalThoughts[idx], 22);
        playChime([520,760,520], 280);
    }
    function closeWishModal(){
        wishModal.style.display = 'none';
        wishModal.setAttribute('aria-hidden','true');
    }
    closeWish.addEventListener('click', closeWishModal);
    wishAgain.addEventListener('click', ()=>{
        const idx = Math.floor(Math.random()*magicalThoughts.length);
        typeText(wishBody, magicalThoughts[idx], 20);
        playChime([620,820], 260);
    });
    shareWish.addEventListener('click', ()=>{
        const text = wishBody.textContent || magicalThoughts[0];
        navigator.clipboard && navigator.clipboard.writeText(text).then(()=> {
            shareWish.textContent = 'Copied ✓';
            setTimeout(()=> shareWish.textContent = 'Copy Wish', 1400);
        }).catch(()=> {
            shareWish.textContent = 'Failed';
            setTimeout(()=> shareWish.textContent = 'Copy Wish', 1400);
        });
    });

})();
</script>
</body>
</html>
"""

def write_and_open():
        out = Path(__file__).with_name('swati_birthday_landing.html')
        out.write_text(HTML, encoding='utf-8')
        uri = out.resolve().as_uri()
        print(f"Landing page written to: {out}")
        webbrowser.open(uri)

if __name__ == "__main__":
        write_and_open()