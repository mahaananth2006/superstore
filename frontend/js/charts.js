/**
 * Chart.js rendering and lifecycle management for all dashboard visualizations.
 */
const chartRegistry = {};

const formatCurrency = (val) =>
  new Intl.NumberFormat("en-US", {
    style: "currency",
    currency: "USD",
    maximumFractionDigits: 0,
  }).format(val);

function renderOrReplaceChart(canvasId, config) {
  const canvas = document.getElementById(canvasId);
  if (!canvas || typeof Chart === "undefined") return;

  if (chartRegistry[canvasId]) {
    chartRegistry[canvasId].destroy();
  }
  chartRegistry[canvasId] = new Chart(canvas.getContext("2d"), config);
}

function currencyTooltipCallback(ctx) {
  const label = ctx.dataset.label || "";
  const val = ctx.parsed.y ?? ctx.parsed.x ?? ctx.parsed;
  if (label.includes("%") || label.includes("Rate") || label.includes("Margin")) {
    return `${label}: ${Number(val).toFixed(2)}%`;
  }
  return `${label}: ${formatCurrency(val)}`;
}

export function renderAllCharts(summary) {
  renderCategoryChart(summary.categories || []);
  renderSubCategoryChart(summary.sub_categories || []);
  renderRegionChart(summary.regions || []);
  renderStateHighlightsChart(summary.state_highlights || {});
  renderDiscountTierChart(summary.discount_tiers || []);
  renderSegmentChart(summary.segments || []);
  renderShipModeChart(summary.ship_modes || []);
}

function renderCategoryChart(categories) {
  renderOrReplaceChart("chart-category", {
    type: "bar",
    data: {
      labels: categories.map((c) => c.category),
      datasets: [
        {
          label: "Total Sales",
          data: categories.map((c) => c.total_sales),
          backgroundColor: "#2563eb",
          borderRadius: 6,
        },
        {
          label: "Total Profit",
          data: categories.map((c) => c.total_profit),
          backgroundColor: "#059669",
          borderRadius: 6,
        },
      ],
    },
    options: {
      responsive: true,
      maintainAspectRatio: false,
      plugins: { tooltip: { callbacks: { label: currencyTooltipCallback } } },
      scales: { y: { ticks: { callback: (v) => formatCurrency(v) } } },
    },
  });
}

function renderSubCategoryChart(subCategories) {
  const sorted = [...subCategories].sort((a, b) => b.total_profit - a.total_profit);
  renderOrReplaceChart("chart-subcategory", {
    type: "bar",
    data: {
      labels: sorted.map((s) => s.sub_category),
      datasets: [
        {
          label: "Total Profit",
          data: sorted.map((s) => s.total_profit),
          backgroundColor: sorted.map((s) => (s.total_profit >= 0 ? "#059669" : "#dc2626")),
          borderRadius: 4,
        },
      ],
    },
    options: {
      indexAxis: "y",
      responsive: true,
      maintainAspectRatio: false,
      plugins: {
        legend: { display: false },
        tooltip: {
          callbacks: {
            label: (ctx) => {
              const row = sorted[ctx.dataIndex];
              return `Profit: ${formatCurrency(row.total_profit)} | Margin: ${row.profit_margin_pct}%`;
            },
          },
        },
      },
      scales: { x: { ticks: { callback: (v) => formatCurrency(v) } } },
    },
  });
}

function renderRegionChart(regions) {
  renderOrReplaceChart("chart-region", {
    type: "bar",
    data: {
      labels: regions.map((r) => r.region),
      datasets: [
        {
          label: "Total Sales",
          data: regions.map((r) => r.total_sales),
          backgroundColor: "#3b82f6",
          borderRadius: 6,
        },
        {
          label: "Total Profit",
          data: regions.map((r) => r.total_profit),
          backgroundColor: "#10b981",
          borderRadius: 6,
        },
      ],
    },
    options: {
      responsive: true,
      maintainAspectRatio: false,
      plugins: { tooltip: { callbacks: { label: currencyTooltipCallback } } },
      scales: { y: { ticks: { callback: (v) => formatCurrency(v) } } },
    },
  });
}

function renderStateHighlightsChart(stateHighlights) {
  const top = (stateHighlights.top_states_by_profit || []).slice(0, 6);
  const bottom = (stateHighlights.bottom_states_by_profit || []).slice(0, 6);
  const map = new Map();
  [...top, ...bottom].forEach((s) => map.set(s.state, s));
  const combined = Array.from(map.values()).sort((a, b) => b.total_profit - a.total_profit);

  renderOrReplaceChart("chart-states", {
    type: "bar",
    data: {
      labels: combined.map((s) => s.state),
      datasets: [
        {
          label: "Total Profit",
          data: combined.map((s) => s.total_profit),
          backgroundColor: combined.map((s) => (s.total_profit >= 0 ? "#059669" : "#dc2626")),
          borderRadius: 4,
        },
      ],
    },
    options: {
      indexAxis: "y",
      responsive: true,
      maintainAspectRatio: false,
      plugins: {
        legend: { display: false },
        tooltip: {
          callbacks: {
            label: (ctx) => {
              const row = combined[ctx.dataIndex];
              return `Profit: ${formatCurrency(row.total_profit)} | Avg Discount: ${row.avg_discount_pct}%`;
            },
          },
        },
      },
      scales: { x: { ticks: { callback: (v) => formatCurrency(v) } } },
    },
  });
}

function renderDiscountTierChart(tiers) {
  renderOrReplaceChart("chart-discount-tier", {
    type: "bar",
    data: {
      labels: tiers.map((t) => t.discount_tier),
      datasets: [
        {
          type: "bar",
          label: "Total Profit",
          data: tiers.map((t) => t.total_profit),
          backgroundColor: tiers.map((t) => (t.total_profit >= 0 ? "#059669" : "#dc2626")),
          borderRadius: 6,
          yAxisID: "yProfit",
        },
        {
          type: "line",
          label: "Loss Rate (%)",
          data: tiers.map((t) => t.loss_rate_pct),
          borderColor: "#d97706",
          backgroundColor: "#d97706",
          borderWidth: 2.5,
          tension: 0.25,
          yAxisID: "yLoss",
        },
      ],
    },
    options: {
      responsive: true,
      maintainAspectRatio: false,
      plugins: { tooltip: { callbacks: { label: currencyTooltipCallback } } },
      scales: {
        yProfit: {
          type: "linear",
          position: "left",
          ticks: { callback: (v) => formatCurrency(v) },
        },
        yLoss: {
          type: "linear",
          position: "right",
          min: 0,
          max: 105,
          grid: { drawOnChartArea: false },
          ticks: { callback: (v) => `${v}%` },
        },
      },
    },
  });
}

function renderSegmentChart(segments) {
  renderOrReplaceChart("chart-segment", {
    type: "doughnut",
    data: {
      labels: segments.map((s) => `${s.segment} (${s.profit_margin_pct}% margin)`),
      datasets: [
        {
          label: "Total Profit",
          data: segments.map((s) => Math.max(0, s.total_profit)),
          backgroundColor: ["#2563eb", "#059669", "#f59e0b"],
          borderWidth: 2,
          borderColor: "#ffffff",
        },
      ],
    },
    options: {
      responsive: true,
      maintainAspectRatio: false,
      plugins: {
        legend: { position: "bottom" },
        tooltip: {
          callbacks: {
            label: (ctx) => {
              const row = segments[ctx.dataIndex];
              return `${row.segment}: Profit ${formatCurrency(row.total_profit)} | Sales ${formatCurrency(row.total_sales)}`;
            },
          },
        },
      },
    },
  });
}

function renderShipModeChart(shipModes) {
  renderOrReplaceChart("chart-ship-mode", {
    type: "bar",
    data: {
      labels: shipModes.map((m) => m.ship_mode),
      datasets: [
        {
          label: "Total Sales",
          data: shipModes.map((m) => m.total_sales),
          backgroundColor: "#0284c7",
          borderRadius: 6,
        },
        {
          label: "Total Profit",
          data: shipModes.map((m) => m.total_profit),
          backgroundColor: "#0d9488",
          borderRadius: 6,
        },
      ],
    },
    options: {
      responsive: true,
      maintainAspectRatio: false,
      plugins: { tooltip: { callbacks: { label: currencyTooltipCallback } } },
      scales: { y: { ticks: { callback: (v) => formatCurrency(v) } } },
    },
  });
}

