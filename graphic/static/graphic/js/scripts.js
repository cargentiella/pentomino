const apiImage = "/api/image";
const apiMovie = "/api/movie";
let cachedLines = null;
let currentObjectUrl = null;
let currentController = null;

function setFormDisabled(isDisabled) {
  const targetIds = [
    'solution-selial-number',
    'solution-selial-range',
    'solution-button',  
  ];

  targetIds.forEach((id) => {
    const el = document.getElementById(id);
    if (el) {
      el.disabled = isDisabled;
    }
  });
}

async function getLineFromFile(url, lineNumber) {
  if (!cachedLines) {
    const response = await fetch(url);
    if (!response.ok) {
      throw new Error(`HTTP Error: ${response.status}`);
    }
    const text = await response.text();
    cachedLines = text.split(/\r?\n/);
  }
  if (lineNumber < 1 || lineNumber > cachedLines.length) {
    return null;
  }
  return cachedLines[lineNumber - 1];
}

async function loadImage(lineNumber) {
  const img = document.getElementById('graph-image');
  const solutionFile = document.getElementById('solution-file').value;
  const description = document.getElementById('solution-description');

  if (currentController) {
    currentController.abort();
  }
  currentController = new AbortController();

  // 処理開始時に入力を禁止する
  setFormDisabled(true);

  try {
    let lineText = null;
    try {
      lineText = await getLineFromFile(solutionFile, lineNumber);
      description.textContent = lineText !== null ? lineText : '指定した行は存在しません';
    } catch (err) {
      console.error(err);
      description.textContent = 'ファイルの読み込みに失敗しました';
      return;
    }

    if (lineText === null) return;

    const params = new URLSearchParams(window.location.search);
    params.set('solution', lineText);

    const response = await fetch(`${apiImage}?${params.toString()}`, {
      signal: currentController.signal,
      cache: 'no-store',
    });
    if (!response.ok) {
      throw new Error(`HTTP ${response.status}`);
    }

    const blob = await response.blob();
    const nextUrl = URL.createObjectURL(blob);
    img.src = nextUrl;

    await img.decode();

    if (currentObjectUrl) {
      URL.revokeObjectURL(currentObjectUrl);
    }
    currentObjectUrl = nextUrl;
  } catch (err) {
    if (err.name !== 'AbortError') {
      console.error(err);
    }
  } finally {
    setFormDisabled(false);
  }
}

async function loadMovie(lineNumber) {
  const img = document.getElementById('graph-image');
  const solutionFile = document.getElementById('solution-file').value;
  const description = document.getElementById('solution-description');

  if (currentController) {
    currentController.abort();
  }
  currentController = new AbortController();

  // 処理開始時に入力を禁止する
  setFormDisabled(true);

  try {
    let lineText = null;
    try {
      lineText = await getLineFromFile(solutionFile, lineNumber);
      description.textContent = lineText !== null ? lineText : '指定した行は存在しません';
    } catch (err) {
      console.error(err);
      description.textContent = 'ファイルの読み込みに失敗しました';
      return;
    }

    if (lineText === null) return;

    const params = new URLSearchParams(window.location.search);
    params.set('solution', lineText);

    const response = await fetch(`${apiMovie}?${params.toString()}`, {
      signal: currentController.signal,
      cache: 'no-store',
    });
    if (!response.ok) {
      throw new Error(`HTTP ${response.status}`);
    }

    const blob = await response.blob();
    const nextUrl = URL.createObjectURL(blob);
    img.src = nextUrl;

    await img.decode();

    if (currentObjectUrl) {
      URL.revokeObjectURL(currentObjectUrl);
    }
    currentObjectUrl = nextUrl;
  } catch (err) {
    if (err.name !== 'AbortError') {
      console.error(err);
    }
  } finally {
    setFormDisabled(false);
  }
}

document.addEventListener('DOMContentLoaded', () => {
  const solutionNumber = document.getElementById('solution-selial-number');
  const solutionRange = document.getElementById('solution-selial-range');
  const solutionButton = document.getElementById('solution-button');

  solutionRange.addEventListener('input', () => {
    solutionNumber.value = solutionRange.value;
  });
  solutionRange.addEventListener('change', () => {
    loadImage(Number(solutionRange.value));
  });
  solutionNumber.addEventListener('input', () => {
    solutionRange.value = solutionNumber.value;
  });
  solutionNumber.addEventListener('change', () => {
    loadImage(Number(solutionNumber.value));
  });
  solutionButton.addEventListener('click', () => {
    loadMovie(Number(solutionNumber.value));
  });

  if (solutionNumber.value != 0) {
    loadImage(Number(solutionNumber.value));
  } else {
    setFormDisabled(true);
  }
});
