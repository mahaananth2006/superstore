/**
 * Manages dynamic dashboard filter dropdowns and current filter state.
 */
const FILTER_DEFINITIONS = [
  { id: "filter-region", key: "region", optionKey: "regions" },
  { id: "filter-state", key: "state", optionKey: "states" },
  { id: "filter-category", key: "category", optionKey: "categories" },
  { id: "filter-sub-category", key: "sub_category", optionKey: "sub_categories" },
  { id: "filter-segment", key: "segment", optionKey: "segments" },
  { id: "filter-ship-mode", key: "ship_mode", optionKey: "ship_modes" },
  { id: "filter-discount-tier", key: "discount_tier", optionKey: "discount_tiers" },
  { id: "filter-profit-status", key: "profit_status", optionKey: "profit_statuses" },
];

export function populateFilterOptions(optionsData) {
  FILTER_DEFINITIONS.forEach(({ id, optionKey }) => {
    const select = document.getElementById(id);
    if (!select) return;

    const currentValue = select.value || "all";
    const values = optionsData[optionKey] || [];
    select.innerHTML = '<option value="all">All</option>';

    values.forEach((val) => {
      const opt = document.createElement("option");
      opt.value = val;
      opt.textContent = val;
      select.appendChild(opt);
    });

    if (values.includes(currentValue)) {
      select.value = currentValue;
    }
  });
}

export function getActiveFilters() {
  const active = {};
  FILTER_DEFINITIONS.forEach(({ id, key }) => {
    const select = document.getElementById(id);
    if (select && select.value && select.value !== "all") {
      active[key] = select.value;
    }
  });
  return active;
}

export function bindFilterListeners(onFilterChange) {
  FILTER_DEFINITIONS.forEach(({ id }) => {
    const select = document.getElementById(id);
    if (select) {
      select.addEventListener("change", () => onFilterChange(getActiveFilters()));
    }
  });

  const resetBtn = document.getElementById("reset-filters-btn");
  if (resetBtn) {
    resetBtn.addEventListener("click", () => {
      FILTER_DEFINITIONS.forEach(({ id }) => {
        const select = document.getElementById(id);
        if (select) select.value = "all";
      });
      onFilterChange(getActiveFilters());
    });
  }
}

