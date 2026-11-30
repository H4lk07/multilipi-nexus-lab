/**
 * MultiLipi Nexus Stress Lab - Client-side Interactive Web Components & DOM Mutations
 */

// 1. Shadow DOM Web Component
class NexusShadowCard extends HTMLElement {
  constructor() {
    super();
    const shadow = this.attachShadow({ mode: 'open' });

    const wrapper = document.createElement('div');
    wrapper.setAttribute('class', 'shadow-card-wrapper');

    const style = document.createElement('style');
    style.textContent = `
      .shadow-card-wrapper {
        background: #1e293b;
        border: 1px solid #3b82f6;
        border-radius: 8px;
        padding: 16px;
        color: #f8fafc;
        font-family: inherit;
        box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.1);
      }
      .shadow-title {
        font-size: 16px;
        font-weight: 600;
        color: #60a5fa;
        margin-bottom: 8px;
      }
      .shadow-desc {
        font-size: 14px;
        color: #94a3b8;
        line-height: 1.5;
      }
      .shadow-code {
        background: #0f172a;
        padding: 4px 8px;
        border-radius: 4px;
        font-family: monospace;
        font-size: 12px;
        color: #38bdf8;
      }
    `;

    const title = document.createElement('div');
    title.setAttribute('class', 'shadow-title');
    title.textContent = 'Shadow DOM Encapsulated Component';

    const desc = document.createElement('div');
    desc.setAttribute('class', 'shadow-desc');
    desc.textContent = 'This text is encapsulated inside a ShadowRoot v1 boundary. Translation engines must decide whether to traverse shadow roots.';

    const codeSpan = document.createElement('span');
    codeSpan.setAttribute('class', 'shadow-code notranslate');
    codeSpan.textContent = 'crypto.subtle.digest("SHA-256")';

    wrapper.appendChild(title);
    wrapper.appendChild(desc);
    wrapper.appendChild(document.createElement('br'));
    wrapper.appendChild(codeSpan);

    shadow.appendChild(style);
    shadow.appendChild(wrapper);
  }
}
customElements.define('nexus-shadow-card', NexusShadowCard);

// 2. Real-Time Mutation Observer Stress Generator
let mutationInterval = null;
let mutationCount = 0;

function toggleMutationStream() {
  const container = document.getElementById('dynamic-mutation-container');
  const btn = document.getElementById('btn-toggle-mutations');
  if (!container) return;

  if (mutationInterval) {
    clearInterval(mutationInterval);
    mutationInterval = null;
    if (btn) btn.textContent = 'Resume Dynamic Injections';
  } else {
    mutationInterval = setInterval(() => {
      mutationCount++;
      const item = document.createElement('div');
      item.className = 'mutation-stream-item';
      item.style.cssText = 'padding: 8px 12px; margin-top: 8px; background: #0f172a; border-radius: 6px; font-size: 13px; display: flex; justify-content: space-between; border-left: 3px solid #10b981;';
      
      const textSpan = document.createElement('span');
      textSpan.textContent = `Live Telemetry Event #${mutationCount}: Data packet synchronized securely across edge clusters.`;
      
      const tsSpan = document.createElement('span');
      tsSpan.className = 'notranslate';
      tsSpan.style.color = '#64748b';
      tsSpan.textContent = new Date().toLocaleTimeString();

      item.appendChild(textSpan);
      item.appendChild(tsSpan);

      container.insertBefore(item, container.firstChild);

      // Keep max 5 items
      while (container.children.length > 5) {
        container.removeChild(container.lastChild);
      }
    }, 2500);

    if (btn) btn.textContent = 'Pause Dynamic Injections';
  }
}

// 3. Dynamic Currency & Number Formatter Calculator
function updatePriceCalculator() {
  const quantityInput = document.getElementById('calc-quantity');
  const currencySelect = document.getElementById('calc-currency');
  const displayTotal = document.getElementById('calc-total-display');

  if (!quantityInput || !currencySelect || !displayTotal) return;

  const basePriceUSD = 49.99;
  const rates = { USD: 1.0, EUR: 0.92, GBP: 0.79, JPY: 154.5, INR: 84.4 };
  const symbols = { USD: '$', EUR: '€', GBP: '£', JPY: '¥', INR: '₹' };

  const qty = parseInt(quantityInput.value, 10) || 1;
  const currency = currencySelect.value;
  const rate = rates[currency] || 1.0;
  const total = (qty * basePriceUSD * rate).toFixed(2);

  displayTotal.textContent = `${symbols[currency] || ''}${total} ${currency}`;
}

// Global initialization
document.addEventListener('DOMContentLoaded', () => {
  const calcQty = document.getElementById('calc-quantity');
  const calcCurr = document.getElementById('calc-currency');
  if (calcQty) calcQty.addEventListener('input', updatePriceCalculator);
  if (calcCurr) calcCurr.addEventListener('change', updatePriceCalculator);
});
