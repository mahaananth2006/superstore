import { SuperstoreApi } from "./api.js";
import { renderAllCharts } from "./charts.js";
import { bindFilterListeners, populateFilterOptions } from "./filters.js";

const currencyFmt = new Intl.NumberFormat("en-US", {
  style: "currency",
  currency: "USD",
  maximumFractionDigits: 2,
});

const numberFmt = new Intl.NumberFormat("en-US");

function setApiStatus(isOnline, message) {
  const pill = document.getElementById("api-status-pill");
  const text = document.getElementById("api-status-text");
  if (!pill || !text) return;

  pill.classList.remove("is-online", "is-error");
  pill.classList.add(isOnline ? "is-online" : "is-error");
  text.textContent = message;
}

function showErrorBanner(message) {
  const banner = document.getElementById("error-banner");
  if (!banner) return;
  if (message) {
    banner.textContent = message;
    banner.classList.add("visible");
  } else {
    banner.textContent = "";
    banner.classList.remove("visible");
  }
}

function updateKpiCards(kpis, filteredRows) {
  const countBadge = document.getElementById("filtered-count-badge");
  if (countBadge) {
    countBadge.textContent = `${numberFmt.format(filteredRows)} matching records`;
  }

  document.getElementById("kpi-total-sales").textContent = currencyFmt.format(kpis.total_sales || 0);
  document.getElementById("kpi-avg-sales").textContent = `Avg ${currencyFmt.format(kpis.avg_sales_per_transaction || 0)} / order`;

  const profitEl = document.getElementById("kpi-total-profit");
  const profitVal = kpis.total_profit || 0;
  profitEl.textContent = currencyFmt.format(profitVal);
  profitEl.classList.toggle("positive", profitVal >= 0);
  profitEl.classList.toggle("negative", profitVal < 0);
  document.getElementById("kpi-avg-profit").textContent = `Avg ${currencyFmt.format(kpis.avg_profit_per_transaction || 0)} / order`;

  const marginEl = document.getElementById("kpi-profit-margin");
  const marginVal = kpis.profit_margin_pct || 0;
  marginEl.textContent = `${marginVal.toFixed(2)}%`;
  marginEl.classList.toggle("positive", marginVal >= 0);
  marginEl.classList.toggle("negative", marginVal < 0);
  document.getElementById("kpi-profitable-count").textContent = `${numberFmt.format(kpis.profitable_transactions || 0)} profitable orders`;

  document.getElementById("kpi-transactions").textContent = numberFmt.format(kpis.total_transactions || 0);
  document.getElementById("kpi-quantity").textContent = `${numberFmt.format(kpis.total_quantity || 0)} total units sold`;

  document.getElementById("kpi-avg-discount").textContent = `${(kpis.avg_discount_pct || 0).toFixed(2)}%`;
  document.getElementById("kpi-break-even").textContent = `${numberFmt.format(kpis.break_even_transactions || 0)} break-even orders`;

  document.getElementById("kpi-loss-rate").textContent = `${(kpis.loss_rate_pct || 0).toFixed(2)}%`;
  document.getElementById("kpi-loss-total").textContent = `${numberFmt.format(kpis.loss_transactions || 0)} orders (${currencyFmt.format(kpis.loss_amount_total || 0)})`;
}

function updateHotspotsTable(hotspots) {
  const tbody = document.getElementById("hotspots-table-body");
  if (!tbody) return;

  if (!hotspots || hotspots.length === 0) {
    tbody.innerHTML = '<tr><td colspan="7">No net-loss hotspots found for the current filter selection.</td></tr>';
    return;
  }

  tbody.innerHTML = hotspots
    .map(
      (row) => `
      <tr>
        <td>${row.region}</td>
        <td>${row.category}</td>
        <td>${row.sub_category}</td>
        <td>${row.discount_tier}</td>
        <td class="num">${numberFmt.format(row.transactions)}</td>
        <td class="num">${currencyFmt.format(row.total_sales)}</td>
        <td class="num badge-loss">${currencyFmt.format(row.total_profit)} (${row.profit_margin_pct}%)</td>
      </tr>`
    )
    .join("");
}

async function refreshDashboard(filters = {}) {
  try {
    showErrorBanner("");
    const resp = await SuperstoreApi.getOverview(filters);
    const summary = resp.data;
    updateKpiCards(summary.kpis, resp.filtered_rows);
    renderAllCharts(summary);
    updateHotspotsTable(summary.loss_hotspots || []);
  } catch (err) {
    showErrorBanner(`Failed to load analytical data: ${err.message}. Verify the Flask backend is running on http://127.0.0.1:5000.`);
  }
}

async function initDashboard() {
  try {
    const health = await SuperstoreApi.getHealth();
    setApiStatus(true, `API Connected (${numberFmt.format(health.rows)} rows)`);
    const filtersResp = await SuperstoreApi.getFilterOptions();
    populateFilterOptions(filtersResp.data);
    bindFilterListeners(refreshDashboard);
    await refreshDashboard({});
  } catch (err) {
    setApiStatus(false, "API Disconnected");
    showErrorBanner(`Unable to connect to Flask backend: ${err.message}`);
  }
}

document.addEventListener("DOMContentLoaded", initDashboard);

