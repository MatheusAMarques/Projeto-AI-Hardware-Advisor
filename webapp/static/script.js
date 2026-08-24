const CIRCUMFERENCE = 364.4; // 2 * PI * 58 (raio do gauge)
const TICK_COUNT = 40;

const DECIMALS = {
  "cpu.uso": 1,
  "cpu.frequencia": 2,
  "ram.uso": 1,
  "ram.usada": 2,
  "ram.disponivel": 2,
  "ram.total": 2,
  "disco.uso": 1,
  "disco.usado": 2,
  "disco.livre": 2,
  "disco.total": 2,
};

function getValor(dados, caminho) {
  return caminho.split(".").reduce((obj, chave) => (obj == null ? obj : obj[chave]), dados);
}

function formatarValor(caminho, valor) {
  if (valor === null || valor === undefined) return null;
  if (caminho in DECIMALS) return Number(valor).toFixed(DECIMALS[caminho]);
  return valor;
}

function desenharTicks(svg) {
  const grupo = svg.querySelector("[data-ticks]");
  if (!grupo || grupo.childElementCount) return;
  const cx = 70, cy = 70, rOuter = 66, rInner = 61;
  for (let i = 0; i < TICK_COUNT; i++) {
    const ang = (i / TICK_COUNT) * 2 * Math.PI;
    const x1 = cx + rInner * Math.cos(ang);
    const y1 = cy + rInner * Math.sin(ang);
    const x2 = cx + rOuter * Math.cos(ang);
    const y2 = cy + rOuter * Math.sin(ang);
    const linha = document.createElementNS("http://www.w3.org/2000/svg", "line");
    linha.setAttribute("x1", x1.toFixed(2));
    linha.setAttribute("y1", y1.toFixed(2));
    linha.setAttribute("x2", x2.toFixed(2));
    linha.setAttribute("y2", y2.toFixed(2));
    grupo.appendChild(linha);
  }
}

function estadoPorPercentual(pct) {
  if (pct >= 85) return "instrument--crit";
  if (pct >= 65) return "instrument--warn";
  return "";
}

function atualizarGauge(secao, pct) {
  const svg = secao.querySelector(".gauge__value");
  const valorSeguro = Math.max(0, Math.min(100, pct));
  const offset = CIRCUMFERENCE * (1 - valorSeguro / 100);
  svg.style.strokeDashoffset = offset.toFixed(2);

  secao.classList.remove("instrument--warn", "instrument--crit");
  const estado = estadoPorPercentual(valorSeguro);
  if (estado) secao.classList.add(estado);
}

function preencherCampos(dados) {
  document.querySelectorAll("[data-field]").forEach((el) => {
    const caminho = el.dataset.field;
    const bruto = getValor(dados, caminho);
    const formatado = formatarValor(caminho, bruto);

    if (formatado === null) {
      el.textContent = el.dataset.fallback || "--";
    } else {
      el.textContent = formatado;
    }
  });

  atualizarGauge(document.querySelector('[data-metric="cpu"]'), dados.cpu.uso);
  atualizarGauge(document.querySelector('[data-metric="ram"]'), dados.ram.uso);
  atualizarGauge(document.querySelector('[data-metric="disco"]'), dados.disco.uso);
}

function atualizarRelogios() {
  const agora = new Date().toLocaleTimeString("pt-BR");
  document.getElementById("clock").textContent = agora;
}

async function buscarDados() {
  try {
    const resposta = await fetch("/api/hardware");
    if (!resposta.ok) throw new Error("Falha na API");
    const dados = await resposta.json();

    preencherCampos(dados);

    document.getElementById("status-dot").classList.add("is-live");
    document.getElementById("status-text").textContent = "AO VIVO";
    document.getElementById("last-update").textContent =
      "ÚLTIMA LEITURA: " + new Date().toLocaleTimeString("pt-BR");
  } catch (erro) {
    document.getElementById("status-dot").classList.remove("is-live");
    document.getElementById("status-text").textContent = "SEM CONEXÃO";
    console.error(erro);
  }
}

async function testarHardware() {
  const botao = document.getElementById("btn-testar");
  botao.disabled = true;
  botao.textContent = "Testando...";

  await buscarDados();

  document.getElementById("hero").classList.add("is-hidden");
  document.getElementById("dashboard").classList.remove("is-hidden");

  // A partir daqui, atualiza sozinho a cada 1 segundo.
  setInterval(buscarDados, 1000);
}

document.querySelectorAll(".gauge").forEach(desenharTicks);
atualizarRelogios();
setInterval(atualizarRelogios, 1000);

document.getElementById("btn-testar").addEventListener("click", testarHardware);
