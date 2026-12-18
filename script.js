/* ---------- Content (edit here) ---------- */
const skills = [
  { title: "Artificial Intelligence & Machine Learning", items: ["Machine Learning fundamentals", "Scikit-learn", "PyTorch", "Large Language Models", "Retrieval-Augmented Generation (RAG)", "AI-integrated applications"] },
  { title: "Software Engineering", items: ["MVVM architecture", "Data structures and algorithms (coursework)", "Database systems (coursework)", "Operating systems (coursework)"] },
  { title: "Full-Stack Development", items: ["HTML and CSS", "React", "FastAPI", "Flask", "REST APIs", "PostgreSQL", "Firebase", "Flutter (mobile)"] },
  { title: "Cybersecurity", items: ["Firebase Authentication", { note: "Secure architectures are a core area I’m exploring. Entries will be added as I build verifiable experience." }] },
  { title: "Programming Languages", items: ["C++", "Python", "Dart", "JavaScript", "TypeScript"] },
  { title: "Tools & Technologies", items: ["Git", "GitHub", ["Docker", "learning and practising"]] }
];

/* To add a project, copy one object. To show a real screenshot, add  screenshot: "assets/projects/your-file.png"  (it then replaces the illustrative visual and is labelled "Screenshot"). Leave `links` empty until a real link exists. */
const projects = [
  { title: "Student Hub", status: "Academic project", image: "student-hub",
    alt: "Illustrative mockup of the Student Hub mobile app showing a student list and a student detail screen",
    desc: "A Flutter application for managing student records. Each record holds the student’s name, father’s name, student ID and subjects. IDs can be generated, and editing a record keeps its existing ID.",
    tags: ["Flutter", "Dart"], links: [] },
  { title: "TasteTogether", status: "Team project", image: "tastetogether",
    alt: "Illustrative mockup of the TasteTogether app showing notifications, followers and notification preferences",
    desc: "A collaborative Flutter app for food and social interaction, built by a team of three with Naina and Hira. It uses MVVM architecture and GetX.",
    contribution: "My part: the Notifications, Followers and Notification Preferences screens. The rest of the app was built by my teammates.",
    tags: ["Flutter", "Dart", "GetX", "MVVM"],
    links: [{ label: "Team repository on GitHub", href: "https://github.com/nainaharesh/TasteTogether" }] },
  { title: "Lost & Found", status: "Live", image: "lost-found",
    alt: "Illustrative mockup of a Lost and Found web application with a grid of listed items",
    desc: "A university database and web development project for listing lost and found items, deployed online.",
    tags: ["Web", "DBMS"], links: [{ label: "Open live site", href: "https://lost-found-4u.vercel.app/" }] },
  { title: "Navigation System", status: "Academic project", image: "navigation-system",
    alt: "Illustrative mockup of a map-based navigation web interface with a route between two points",
    desc: "A Flask-based navigation system built for a data structures and algorithms course. Detailed description to be added.",
    tags: ["Python", "Flask", "DSA"], links: [{ label: "GitHub profile", href: "https://github.com/SameenMohsin" }] },
  { title: "Nimbus Weather App", status: "Flutter project", image: "nimbus-weather",
    alt: "Illustrative mockup of the Nimbus weather app showing current conditions and a weekly forecast",
    desc: "A Flutter weather application. Feature details will be added here.",
    tags: ["Flutter", "Dart"], links: [] },
  { title: "Expense Tracker", status: "Flutter project", image: "expense-tracker",
    alt: "Illustrative mockup of an expense tracking mobile app with a balance card and spending chart",
    desc: "A Flutter expense tracking project. Feature details will be added here.",
    tags: ["Flutter", "Dart"], links: [] },
  { title: "Cinebox", status: "Flutter project", image: "cinebox",
    alt: "Illustrative mockup of the Cinebox entertainment app showing a featured title and browse grid",
    desc: "A Flutter entertainment app project. Feature details will be added here.",
    tags: ["Flutter", "Dart"], links: [] },
  { title: "Fuel Guard", status: "Concept", concept: true, image: "fuel-guard",
    alt: "Illustrative concept mockup of a fuel monitoring dashboard and mobile app",
    desc: "A concept for monitoring fuel levels with an ESP32 microcontroller and sensors, paired with a Flutter and Firebase app. It is a development concept and has not been verified as a working system.",
    tags: ["ESP32", "IoT", "Flutter", "Firebase"], links: [] },
  { title: "Nexora AI", status: "Concept", concept: true, image: "nexora-ai",
    alt: "Illustrative concept mockup of an AI workspace dashboard with document scanning and assistant panel",
    desc: "A proposed AI product for startups and entrepreneurs. The intended direction combines Flutter, a web application, OCR and machine learning. It is a concept and is not yet implemented.",
    tags: ["Flutter", "Web", "OCR", "Machine Learning"], links: [] }
];

/* ---------- Rendering ---------- */
const esc = s => s.replace(/&/g, "&amp;").replace(/</g, "&lt;");

document.getElementById("skill-grid").innerHTML = skills.map(g => `
  <div class="skill"><h3>${esc(g.title)}</h3><ul>${g.items.map(i =>
    Array.isArray(i) ? `<li>${esc(i[0])}<small>${esc(i[1])}</small></li>` : i.note ? `<li class="note">${esc(i.note)}</li>` : `<li>${esc(i)}</li>`).join("")}</ul></div>`).join("");

document.getElementById("project-grid").innerHTML = projects.map(p => `
  <article class="card reveal">
    <div class="card-visual"><img src="${p.screenshot || `assets/projects/${p.image}.svg`}" alt="${esc(p.alt)}" width="640" height="400" loading="lazy"><span class="vis-tag">${p.screenshot ? "Screenshot" : "Illustrative visual, not a screenshot"}</span></div>
    <div class="card-body">
      <div class="card-top"><h3>${esc(p.title)}</h3><span class="status${p.concept ? " concept" : ""}">${esc(p.status)}</span></div>
      <p>${esc(p.desc)}</p>
      ${p.contribution ? `<p class="contrib">${esc(p.contribution)}</p>` : ""}
      <ul class="tags">${p.tags.map(t => `<li>${esc(t)}</li>`).join("")}</ul>
      <div class="links">${p.links.length
        ? p.links.map(l => `<a href="${l.href}" target="_blank" rel="noopener">${esc(l.label)}</a>`).join("")
        : `<span>Link to be added</span>`}</div>
    </div>
  </article>`).join("");

/* ---------- Hero: interconnected-systems graph ---------- */
(function () {
  const svg = document.getElementById("network"); if (!svg) return;
  const N = [[250,60,1],[120,130,0],[380,120,0],[60,250,0],[210,200,1],[330,250,0],[440,300,0],[130,340,0],[260,360,1],[380,420,0],[70,450,0],[200,490,0],[320,510,0],[450,480,0]];
  const E = [[0,1],[0,2],[0,4],[1,3],[1,4],[2,5],[4,5],[4,7],[3,7],[5,6],[5,8],[7,8],[8,9],[7,10],[8,11],[9,12],[9,13],[11,12],[6,9],[10,11]];
  const flows = [[0,4],[4,5],[5,8],[8,9],[7,8],[1,4]];
  const ns = "http://www.w3.org/2000/svg";
  const add = (tag, attrs, parent = svg) => { const e = document.createElementNS(ns, tag); for (const k in attrs) e.setAttribute(k, attrs[k]); parent.appendChild(e); return e; };
  add("circle", { cx: 250, cy: 280, r: 235, class: "ring r1" });
  add("circle", { cx: 250, cy: 280, r: 175, class: "ring r2" });
  E.forEach(([a, b]) => add("line", { x1: N[a][0], y1: N[a][1], x2: N[b][0], y2: N[b][1], class: "edge" }));
  flows.forEach(([a, b], i) => { const l = add("line", { x1: N[a][0], y1: N[a][1], x2: N[b][0], y2: N[b][1], class: "flow" }); l.style.animationDelay = `${-i * 1.7}s`; });
  N.forEach(([x, y, k], i) => { const c = add("circle", { cx: x, cy: y, r: k ? 7 : 4.5, class: "node" + (k ? " key" : "") }); c.style.animationDelay = `${-i * 0.9}s`; });
})();

/* ---------- Navigation ---------- */
const header = document.querySelector(".site-header");
const toggle = document.querySelector(".nav-toggle");
const nav = document.getElementById("nav");
toggle.addEventListener("click", () => {
  const open = nav.classList.toggle("open");
  toggle.setAttribute("aria-expanded", open);
  toggle.setAttribute("aria-label", open ? "Close menu" : "Open menu");
});
nav.querySelectorAll("a").forEach(a => a.addEventListener("click", () => {
  nav.classList.remove("open"); toggle.setAttribute("aria-expanded", "false");
}));

const links = [...nav.querySelectorAll("a")];
const targets = links.map(a => document.querySelector(a.getAttribute("href")));
if ("IntersectionObserver" in window) {
  const io = new IntersectionObserver(entries => entries.forEach(e => {
    if (e.isIntersecting) links.forEach(a => a.classList.toggle("active", a.getAttribute("href") === "#" + e.target.id));
  }), { rootMargin: "-45% 0px -50% 0px" });
  targets.forEach(t => t && io.observe(t));
}
document.getElementById("year").textContent = new Date().getFullYear();


/* ---------- Gentle reveal for project cards ---------- */
(function () {
  const cards = document.querySelectorAll(".reveal");
  if (!("IntersectionObserver" in window) || matchMedia("(prefers-reduced-motion: reduce)").matches) { cards.forEach(c => c.classList.add("in")); return; }
  const io = new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting) { e.target.classList.add("in"); io.unobserve(e.target); } }), { rootMargin: "0px 0px -8% 0px" });
  cards.forEach(c => io.observe(c));
})();

/* ---------- Hero 3D: interconnected computational structure (Three.js) ----------
   Loads only on screens >= 760px with WebGL. Otherwise the SVG graph above stays as the fallback. */
(function () {
  const host = document.querySelector(".hero-visual");
  if (!host || !matchMedia("(min-width: 760px)").matches) return;
  try { const t = document.createElement("canvas"); if (!(t.getContext("webgl") || t.getContext("experimental-webgl"))) return; } catch (e) { return; }
  const tag = document.createElement("script");
  tag.src = "https://cdnjs.cloudflare.com/ajax/libs/three.js/r128/three.min.js";
  tag.async = true;
  tag.onload = () => { try { build(window.THREE); } catch (e) { console.warn("3D visual unavailable, using fallback.", e); } };
  document.head.appendChild(tag);

  function build(THREE) {
    const reduce = matchMedia("(prefers-reduced-motion: reduce)").matches;
    const renderer = new THREE.WebGLRenderer({ antialias: true, alpha: true, powerPreference: "low-power" });
    renderer.setPixelRatio(Math.min(window.devicePixelRatio || 1, 1.75));
    const canvas = renderer.domElement; canvas.className = "hero-canvas"; canvas.setAttribute("aria-hidden", "true");
    host.appendChild(canvas);
    const scene = new THREE.Scene();
    const camera = new THREE.PerspectiveCamera(38, 1, 0.1, 50); camera.position.z = 11.5;
    const root = new THREE.Group(); scene.add(root);

    // soft round sprite for nodes
    const c = document.createElement("canvas"); c.width = c.height = 64;
    const g = c.getContext("2d"), grad = g.createRadialGradient(32, 32, 0, 32, 32, 32);
    grad.addColorStop(0, "rgba(255,255,255,1)"); grad.addColorStop(.35, "rgba(255,255,255,.55)"); grad.addColorStop(1, "rgba(255,255,255,0)");
    g.fillStyle = grad; g.fillRect(0, 0, 64, 64);
    const sprite = new THREE.CanvasTexture(c);

    const SILVER = 0xd6d0c4, CHAMP = 0xc8b283;
    const lineMat = (col, op) => new THREE.LineBasicMaterial({ color: col, transparent: true, opacity: op, depthWrite: false });
    const uniqueVerts = geo => { const p = geo.attributes.position, seen = new Map();
      for (let i = 0; i < p.count; i++) { const v = new THREE.Vector3().fromBufferAttribute(p, i), k = v.toArray().map(n => n.toFixed(3)).join(); if (!seen.has(k)) seen.set(k, v); }
      return [...seen.values()]; };
    const pointsOf = (verts, size, col, op) => {
      const geo = new THREE.BufferGeometry().setFromPoints(verts);
      return new THREE.Points(geo, new THREE.PointsMaterial({ map: sprite, size, color: col, transparent: true, opacity: op, depthWrite: false, blending: THREE.AdditiveBlending, sizeAttenuation: true })); };

    // outer lattice
    const outerGeo = new THREE.IcosahedronGeometry(2.6, 1);
    const outerEdges = new THREE.EdgesGeometry(outerGeo);
    root.add(new THREE.LineSegments(outerEdges, lineMat(SILVER, .22)));
    const ov = uniqueVerts(outerGeo);
    root.add(pointsOf(ov, .13, SILVER, .9));
    root.add(pointsOf(ov.filter((_, i) => i % 5 === 0), .3, CHAMP, .85));

    // inner counter-rotating form
    const inner = new THREE.Group(); root.add(inner);
    const inGeo = new THREE.OctahedronGeometry(1.35, 0);
    inner.add(new THREE.LineSegments(new THREE.EdgesGeometry(inGeo), lineMat(CHAMP, .6)));
    inner.add(pointsOf(uniqueVerts(inGeo), .22, CHAMP, 1));

    // fine orbit rings
    [[3.35, 1.15, .2], [3.0, 1.9, .14]].forEach(([r, tilt, op]) => {
      const ring = new THREE.Mesh(new THREE.TorusGeometry(r, .004, 6, 160), new THREE.MeshBasicMaterial({ color: CHAMP, transparent: true, opacity: op }));
      ring.rotation.x = tilt; ring.rotation.y = tilt * .6; root.add(ring); });

    // light pulses travelling along edges
    const ep = outerEdges.attributes.position, segs = [];
    for (let i = 0; i < ep.count; i += 2) segs.push([new THREE.Vector3().fromBufferAttribute(ep, i), new THREE.Vector3().fromBufferAttribute(ep, i + 1)]);
    const pulses = Array.from({ length: 9 }, () => ({ s: segs[Math.floor(Math.random() * segs.length)], t: Math.random(), v: .12 + Math.random() * .16 }));
    const pGeo = new THREE.BufferGeometry().setFromPoints(pulses.map(() => new THREE.Vector3()));
    root.add(new THREE.Points(pGeo, new THREE.PointsMaterial({ map: sprite, size: .2, color: 0xffffff, transparent: true, opacity: .95, depthWrite: false, blending: THREE.AdditiveBlending })));
    const placePulses = () => { const a = pGeo.attributes.position;
      pulses.forEach((p, i) => { const v = p.s[0].clone().lerp(p.s[1], p.t); a.setXYZ(i, v.x, v.y, v.z); }); a.needsUpdate = true; };

    function resize() { const w = host.clientWidth, h = host.clientHeight || 520; renderer.setSize(w, h, false); camera.aspect = w / h; camera.position.z = Math.max(8.5, 2.9 / (Math.tan(19 * Math.PI / 180) * camera.aspect)); camera.updateProjectionMatrix(); render(); }
    function render() { renderer.render(scene, camera); }
    new ResizeObserver(resize).observe(host);

    let mx = 0, my = 0, tx = 0, ty = 0;
    window.addEventListener("pointermove", e => { mx = (e.clientX / innerWidth - .5); my = (e.clientY / innerHeight - .5); }, { passive: true });

    let visible = true, last = performance.now();
    new IntersectionObserver(es => { visible = es[0].isIntersecting; if (visible && !reduce) { last = performance.now(); loop(); } }).observe(host);
    let raf = 0;
    function loop() {
      cancelAnimationFrame(raf);
      if (!visible || document.hidden) return;
      const now = performance.now(), dt = Math.min((now - last) / 1000, .05); last = now;
      root.rotation.y += dt * .09; root.rotation.x = Math.sin(now / 9000) * .12;
      inner.rotation.y -= dt * .22; inner.rotation.z += dt * .1;
      tx += (mx - tx) * .04; ty += (my - ty) * .04;
      root.position.x = tx * .5; root.position.y = -ty * .35;
      pulses.forEach(p => { p.t += dt * p.v; if (p.t > 1) { p.t = 0; p.s = segs[Math.floor(Math.random() * segs.length)]; } });
      placePulses(); render();
      raf = requestAnimationFrame(loop);
    }
    document.addEventListener("visibilitychange", () => { if (!document.hidden && !reduce) { last = performance.now(); loop(); } });
    host.classList.add("has-3d");
    placePulses(); resize();
    if (!reduce) loop();
  }
})();


/* ---------- Resume: embedded PDF viewer on larger screens; preview image link on phones/tablets ---------- */
(function () {
  const box = document.getElementById("resume-viewer");
  if (!box || !matchMedia("(min-width: 981px)").matches) return;
  const load = () => {
    const f = document.createElement("iframe");
    f.src = "assets/resume/Sameen_Mohsin_Resume.pdf#view=FitH";
    f.title = "Sameen Mohsin resume (PDF)";
    box.appendChild(f); box.classList.add("live");
  };
  if ("IntersectionObserver" in window) {
    const io = new IntersectionObserver(es => { if (es[0].isIntersecting) { load(); io.disconnect(); } }, { rootMargin: "400px" });
    io.observe(box);
  } else load();
})();
