const form = document.querySelector('#download-form');
const urlInput = document.querySelector('#video-url');
const folderInput = document.querySelector('#folder');
const qualityInput = document.querySelector('#quality');
const chooseFolderButton = document.querySelector('#choose-folder');
const clearUrlButton = document.querySelector('#clear-url');
const downloadButton = document.querySelector('#download-button');
const activityLabel = document.querySelector('#activity-label');
const activityEmpty = document.querySelector('#activity-empty');
const activityProgress = document.querySelector('#activity-progress');
const activityResult = document.querySelector('#activity-result');
const progressBar = document.querySelector('#progress-bar');
const progressPercent = document.querySelector('#progress-percent');
const progressMessage = document.querySelector('#progress-message');
const progressFile = document.querySelector('#progress-file');
const progressExtra = document.querySelector('#progress-extra');
const resultIcon = document.querySelector('#result-icon');
const resultTitle = document.querySelector('#result-title');
const resultDetail = document.querySelector('#result-detail');
let polling;

function showSection(section) {
  [activityEmpty, activityProgress, activityResult].forEach((item) => { item.hidden = item !== section; });
}

function setBusy(isBusy) {
  downloadButton.disabled = isBusy;
  downloadButton.querySelector('span').textContent = isBusy ? 'Download em andamento' : 'Iniciar download';
  chooseFolderButton.disabled = isBusy;
  urlInput.disabled = isBusy;
  qualityInput.disabled = isBusy;
}

function renderState(state) {
  if (state.status === 'downloading') {
    showSection(activityProgress);
    activityLabel.textContent = 'Baixando';
    progressBar.style.width = `${state.percent || 0}%`;
    progressPercent.textContent = `${state.percent || 0}%`;
    progressMessage.textContent = state.message;
    progressFile.textContent = state.filename || 'Processando vídeo';
    progressExtra.textContent = [state.speed, state.eta ? `restante ${state.eta}` : ''].filter(Boolean).join(' · ');
    setBusy(true);
  } else if (state.status === 'completed') {
    showSection(activityResult);
    activityLabel.textContent = 'Concluído';
    resultIcon.classList.remove('error');
    resultIcon.textContent = '✓';
    resultTitle.textContent = 'Download concluído';
    resultDetail.textContent = state.message;
    setBusy(false);
  } else if (state.status === 'error') {
    showSection(activityResult);
    activityLabel.textContent = 'Atenção';
    resultIcon.classList.add('error');
    resultIcon.textContent = '!';
    resultTitle.textContent = 'Não foi possível baixar';
    resultDetail.textContent = state.error || state.message;
    setBusy(false);
  }
}

async function pollStatus() {
  try {
    const response = await fetch('/api/status');
    const state = await response.json();
    renderState(state);
    if (state.status !== 'downloading' && polling) {
      clearInterval(polling);
      polling = null;
    }
  } catch (error) {
    activityLabel.textContent = 'Servidor offline';
  }
}

chooseFolderButton.addEventListener('click', async () => {
  chooseFolderButton.disabled = true;
  chooseFolderButton.textContent = 'Abrindo...';
  try {
    const response = await fetch('/api/select-folder', { method: 'POST' });
    const data = await response.json();
    if (data.folder) folderInput.value = data.folder;
  } finally {
    chooseFolderButton.disabled = false;
    chooseFolderButton.textContent = 'Escolher';
  }
});

urlInput.addEventListener('input', () => { clearUrlButton.hidden = !urlInput.value; });
clearUrlButton.addEventListener('click', () => { urlInput.value = ''; clearUrlButton.hidden = true; urlInput.focus(); });

form.addEventListener('submit', async (event) => {
  event.preventDefault();
  if (!urlInput.value.trim() || !folderInput.value.trim()) return;
  setBusy(true);
  showSection(activityProgress);
  activityLabel.textContent = 'Preparando';
  progressMessage.textContent = 'Preparando download...';
  progressBar.style.width = '0%';
  progressPercent.textContent = '0%';
  try {
    const response = await fetch('/api/download', {
      method: 'POST', headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ url: urlInput.value, folder: folderInput.value, quality: qualityInput.value }),
    });
    const data = await response.json();
    if (!response.ok) throw new Error(data.error || 'Não foi possível iniciar o download.');
    polling = setInterval(pollStatus, 700);
    await pollStatus();
  } catch (error) {
    renderState({ status: 'error', message: error.message, error: error.message });
  }
});

pollStatus();
