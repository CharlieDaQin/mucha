const state = {
  data: null,
  tab: "growth",
  currentAudio: null
};

const tabs = document.querySelectorAll(".tabs button");
const modalOverlay = document.getElementById("modal-overlay");
const modalContent = document.getElementById("modal-content");
const modalClose = document.getElementById("modal-close");

tabs.forEach(b => b.addEventListener("click", () => switchTab(b.dataset.tab)));
modalClose.addEventListener("click", closeModal);
modalOverlay.addEventListener("click", (e) => {
  if (e.target === modalOverlay) closeModal();
});

function switchTab(t) {
  state.tab = t;
  document.querySelectorAll(".view").forEach(v => v.classList.add("hidden"));
  document.getElementById(t).classList.remove("hidden");
  tabs.forEach(b => b.classList.toggle("active", b.dataset.tab === t));
}

function renderTimeline(list, bio) {
  const container = document.getElementById("growth");
  const wrap = document.createElement("div");
  wrap.className = "timeline";
  
  list.forEach(it => {
    const item = document.createElement("div");
    item.className = "timeline-item";
    item.addEventListener("click", () => showTimelineModal(it));
    
    const dot = document.createElement("div");
    dot.className = "timeline-dot";
    
    const content = document.createElement("div");
    content.className = "timeline-content";
    
    const date = document.createElement("div");
    date.className = "timeline-date";
    date.textContent = it.year;
    
    const title = document.createElement("div");
    title.className = "card-title";
    title.textContent = it.title;
    
    const desc = document.createElement("div");
    desc.textContent = it.text;
    
    content.appendChild(date);
    content.appendChild(title);
    content.appendChild(desc);
    item.appendChild(dot);
    item.appendChild(content);
    wrap.appendChild(item);
  });
  
  container.innerHTML = "";
  container.appendChild(wrap);
  
  if (bio) {
    const bioSec = document.createElement("div");
    bioSec.className = "biography-section";
    
    const h2 = document.createElement("h2");
    h2.textContent = bio.title;
    
    const p = document.createElement("p");
    p.innerText = bio.content;
    
    bioSec.appendChild(h2);
    bioSec.appendChild(p);
    container.appendChild(bioSec);
  }
}

function renderGallery(items) {
  const container = document.getElementById("gallery");
  const grid = document.createElement("div");
  grid.className = "gallery-grid";
  
  items.forEach(it => {
    const card = document.createElement("div");
    card.className = "card";
    card.addEventListener("click", () => showGalleryModal(it));
    
    const img = document.createElement("img");
    img.src = it.image_url;
    img.alt = it.title;
    
    const body = document.createElement("div");
    body.className = "card-body";
    
    const title = document.createElement("div");
    title.className = "card-title";
    title.textContent = it.title;
    
    const meta = document.createElement("div");
    meta.className = "card-meta";
    meta.textContent = `${it.year} · 点击查看详情`;
    
    body.appendChild(title);
    body.appendChild(meta);
    card.appendChild(img);
    card.appendChild(body);
    grid.appendChild(card);
  });
  
  container.innerHTML = "";
  container.appendChild(grid);
}

function renderInfluence(list) {
  const container = document.getElementById("influence");
  const wrap = document.createElement("div");
  wrap.className = "timeline";
  
  list.forEach(it => {
    const item = document.createElement("div");
    item.className = "timeline-item";
    item.style.cursor = "default"; // Disable pointer for non-clickable items
    
    const dot = document.createElement("div");
    dot.className = "timeline-dot";
    
    const content = document.createElement("div");
    content.className = "timeline-content";
    
    const tag = document.createElement("span");
    tag.className = "timeline-tag";
    tag.textContent = it.tag;
    
    const title = document.createElement("div");
    title.className = "card-title";
    title.textContent = it.title;
    
    const desc = document.createElement("div");
    desc.textContent = it.text;
    
    title.prepend(tag);
    content.appendChild(title);
    content.appendChild(desc);
    item.appendChild(dot);
    item.appendChild(content);
    wrap.appendChild(item);
  });
  
  container.innerHTML = "";
  container.appendChild(wrap);
}

function renderTour(tour) {
  const container = document.getElementById("tour");
  const wrap = document.createElement("div");
  wrap.className = "tour-container";
  
  const intro = document.createElement("p");
  intro.className = "tour-intro";
  intro.textContent = tour.intro;
  wrap.appendChild(intro);
  
  tour.stops.forEach((stop, index) => {
    const step = document.createElement("div");
    step.className = "tour-step";
    
    const num = document.createElement("div");
    num.className = "tour-number";
    num.textContent = index + 1;
    
    const content = document.createElement("div");
    content.className = "tour-content";
    
    const title = document.createElement("div");
    title.className = "tour-title";
    title.textContent = stop.title;
    
    const desc = document.createElement("div");
    desc.className = "tour-desc";
    desc.textContent = stop.description;
    
    const audioBtn = document.createElement("div");
    audioBtn.className = "audio-player";
    audioBtn.dataset.audioUrl = stop.audio_url;
    audioBtn.innerHTML = `
      <div class="play-icon"></div>
      <span class="audio-label">播放讲解</span>
      <span class="audio-time">${stop.audio_duration}</span>
    `;
    audioBtn.addEventListener("click", () => toggleAudio(audioBtn));
    
    content.appendChild(title);
    content.appendChild(desc);
    content.appendChild(audioBtn);
    step.appendChild(num);
    step.appendChild(content);
    wrap.appendChild(step);
  });
  
  container.innerHTML = "";
  container.appendChild(wrap);
}

// Modal Logic
function showTimelineModal(item) {
  const html = `
    <div class="modal-body modal-timeline-layout">
      <div class="modal-timeline-year">${item.year}</div>
      <div class="modal-timeline-title">${item.title}</div>
      <div class="context-grid">
        <div class="context-card">
          <div class="info-label">历史背景</div>
          <div class="info-value">${item.historical_context || "暂无详细信息"}</div>
        </div>
        <div class="context-card">
          <div class="info-label">艺术主流</div>
          <div class="info-value">${item.art_movement || "暂无详细信息"}</div>
        </div>
      </div>
      <div class="modal-desc">${item.text}</div>
    </div>
  `;
  modalContent.innerHTML = html;
  modalOverlay.classList.remove("hidden");
}

function showGalleryModal(item) {
  const details = item.details || {};
  const html = `
    <div class="modal-body modal-gallery-layout">
      <div class="modal-image-container">
        <img src="${item.image_url}" class="modal-image" alt="${item.title}">
      </div>
      <div class="modal-info">
        <h2>${item.title}</h2>
        <div class="info-item">
          <div class="info-label">创作年份</div>
          <div class="info-value">${item.year}</div>
        </div>
        <div class="info-item">
          <div class="info-label">技法</div>
          <div class="info-value">${details.technique || "未知"}</div>
        </div>
        <div class="info-item">
          <div class="info-label">尺寸</div>
          <div class="info-value">${details.dimensions || "未知"}</div>
        </div>
        <div class="info-item">
          <div class="info-label">现藏处</div>
          <div class="info-value">${details.location || "私人收藏"}</div>
        </div>
        <div class="modal-desc">
          ${details.description || "暂无描述"}
        </div>
      </div>
    </div>
  `;
  modalContent.innerHTML = html;
  modalOverlay.classList.remove("hidden");
}

function closeModal() {
  modalOverlay.classList.add("hidden");
  setTimeout(() => {
    modalContent.innerHTML = "";
  }, 300);
}

// Simulated Audio Player
function toggleAudio(btn) {
  const label = btn.querySelector(".audio-label");
  const isPlaying = label.textContent === "暂停播放";
  const url = btn.dataset.audioUrl;
  
  // Stop current audio if any
  if (state.currentAudio) {
    state.currentAudio.pause();
    state.currentAudio = null;
  }
  
  // Reset all other buttons
  document.querySelectorAll(".audio-player").forEach(b => {
    b.querySelector(".audio-label").textContent = "播放讲解";
    b.style.background = "";
  });
  
  if (!isPlaying && url) {
    label.textContent = "暂停播放";
    btn.style.background = "#eaddcf";
    
    const audio = new Audio(url);
    audio.play();
    state.currentAudio = audio;
    
    audio.onended = () => {
        label.textContent = "播放讲解";
        btn.style.background = "";
        state.currentAudio = null;
    };
  }
}

async function load() {
  try {
    const res = await fetch("data/mucha.json");
    const json = await res.json();
    state.data = json;
    renderTimeline(json.timeline, json.biography);
    renderGallery(json.gallery);
    renderInfluence(json.influence);
    if (json.tour) renderTour(json.tour);
  } catch (e) {
    console.error("Failed to load data", e);
  }
}

load();
if ('serviceWorker' in navigator) {
  window.addEventListener('load', () => {
    navigator.serviceWorker.register('sw.js');
  });
}
