/* Progressive enhancement: all records and their metadata are readable in the initial HTML. */
"use strict";
(() => {
  const form = document.getElementById("search-form");
  if (!form) return;
  const query = form.elements.q;
  const category = form.elements.category;
  const kind = form.elements.kind;
  const rows = Array.from(document.querySelectorAll("[data-record]"));
  const panel = form.querySelector(".content-panel");
  const contentControls = Array.from(form.querySelectorAll("select[data-content-filter]"));
  let reader = null;
  let stateNames = new Map();
  try {
    const profile = document.getElementById("content-profile");
    if (panel && profile && window.MechContentFacets) {
      stateNames = new Map(Object.entries(JSON.parse(profile.dataset.stateLabels)));
      reader = window.MechContentFacets.create(JSON.parse(profile.textContent));
    }
  } catch {
    // The static signed rows and the native catalogue controls remain available.
  }
  const nativeControls = [category, kind].filter(Boolean);
  if (!reader) {
    if (panel) panel.hidden = true;
    document.getElementById("content-unavailable").hidden = false;
  }

  function apply() {
    const term = query.value.trim().toLocaleLowerCase();
    for (const option of form.querySelectorAll("option[data-empty-bookmark]:not(:checked)")) option.remove();
    const selection = Object.fromEntries(contentControls.map(control => [control.dataset.contentFilter, control.value]));
    const matchesContent = reader ? reader.matching(selection) : () => true;
    let count = 0;
    for (const row of rows) {
      const matches = row.dataset.search.toLocaleLowerCase().includes(term)
        && (!category || !category.value || row.dataset.categories.split("|").includes(category.value))
        && (!kind || !kind.value || row.dataset.kind === kind.value)
        && matchesContent(row.dataset.contentVector);
      row.hidden = !matches;
      count += Number(matches);
    }
    document.getElementById("result-count").textContent = `Showing ${count} of ${rows.length} records.`;
    document.getElementById("no-results").hidden = count !== 0;
  }
  function updateUrl(clearContent = false) {
    const url = new URL(location.href);
    for (const control of [query, ...nativeControls, ...(reader || clearContent ? contentControls : [])]) {
      if (control.value) url.searchParams.set(control.name, control.value);
      else url.searchParams.delete(control.name);
    }
    if (url.href === location.href) return;
    try {
      history.replaceState(history.state, "", url);
    } catch {
      // Some contexts disable history writes; local filtering still works.
    }
  }
  function update() {
    apply();
    updateUrl();
  }
  function restore() {
    const params = new URLSearchParams(location.search);
    query.value = params.get("q") || "";
    for (const control of [...nativeControls, ...(reader ? contentControls : [])]) {
      const value = params.get(control.name) || "";
      if (control.dataset.contentFilter && stateNames.has(value) &&
          !Array.from(control.options).some(option => option.value === value)) {
        // A previously bookmarked state can legitimately have an empty cohort.
        const option = new Option(stateNames.get(value) + " (0)", value);
        option.dataset.emptyBookmark = "";
        control.add(option);
      }
      control.value = value;
      if (control.selectedIndex < 0) control.selectedIndex = 0;
      if (panel && control.dataset.contentFilter && control.value) panel.open = true;
    }
    apply();
  }
  form.addEventListener("submit", event => { event.preventDefault(); update(); });
  form.addEventListener("change", update);
  query.addEventListener("input", update);
  form.addEventListener("reset", event => {
    event.preventDefault();
    query.value = "";
    for (const control of [...nativeControls, ...contentControls]) control.value = "";
    apply();
    updateUrl(true);
    query.focus();
  });
  window.addEventListener("popstate", restore);
  restore();
  document.getElementById("controls").hidden = false;
})();
