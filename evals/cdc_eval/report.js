(() => {
  const controls = document.querySelectorAll("select[data-filter]");
  const apply = () => {
    const want = {};
    controls.forEach((control) => { want[control.dataset.filter] = control.value; });
    document.querySelectorAll("[data-variant]").forEach((section) => {
      section.hidden = Boolean(want.variant) && section.dataset.variant !== want.variant;
    });
    document.querySelectorAll("tr[data-grader]").forEach((row) => {
      row.hidden = (Boolean(want.grader) && row.dataset.grader !== want.grader)
        || (Boolean(want.verdict) && row.dataset.verdict !== want.verdict);
    });
  };
  controls.forEach((control) => control.addEventListener("change", apply));
})();
