// Progress + "my courses", saved in this browser via localStorage. Nothing leaves the browser.
//   <input type="checkbox" data-progress="lesson:item">          a completable item
//   <a data-progress-mark="lesson:item">                         gets .is-done when that item is done
//   <div data-progress-group="lesson" data-progress-total="10">  shows "n / total done"
//   <button data-course-toggle="course-id">                      adds/removes a course from "my courses"
//   <a data-course="course-id">                                  gets .is-mine when the course is selected
//   [data-progress-ring]                                         home ring: modules done in my courses
//   [data-my-courses]                                            home: one collapsible panel per selected course
(function () {
  const PREFIX = "aos-progress:";
  const MINE_KEY = "aos-my-courses";

  // ---------- course catalog ----------
  // A lesson that is built is [progress group, number of items, title]; one that isn't built yet is null.
  // A module is done when every lesson in it is built and finished.
  // A module can set `num` when its displayed number isn't its position (e.g. a skipped chapter).
  // Update this when courses, modules or lessons are added or built.
  const soon = (n) => Array.from({ length: n }, () => null);
  const unitModules = (names, built = {}) => names.map((name, i) => ({ name, lessons: built[i + 1] || soon(1) }));

  const COURSES = [
    { id: "data-analytics", name: "Data Analytics", href: "topics/data-analytics/index.html", modules: [
      { name: "Working with Data", lessons: [["pandas-nyc311", 10, "NYC 311 pandas"], ["pandas-movies", 10, "Cleaning Movies"], ["sql-moneyball", 10, "Moneyball SQL"]] },
      { name: "Visualizing Data", lessons: [["viz-moneyball", 10, "Moneyball Charts"], null, null] },
      { name: "Statistics & Inference", lessons: soon(3) },
      { name: "Prediction & Projects", lessons: soon(3) },
    ] },
    { id: "ap-statistics", name: "AP Statistics", href: "topics/ap-statistics/index.html", modules: unitModules([
      "Exploring One-Variable Data", "Exploring Two-Variable Data", "Collecting Data",
      "Probability, Random Variables, and Probability Distributions", "Sampling Distributions",
      "Inference for Categorical Data: Proportions", "Inference for Quantitative Data: Means",
      "Inference for Categorical Data: Chi-Square", "Inference for Quantitative Data: Slopes",
    ], {
      1: [["apstat-1-1", 10, "Graphing & Describing Data"], ["apstat-1-2", 10, "Summary Statistics & Comparing Groups"],
        ["apstat-1-3", 10, "The Normal Distribution"]],
    }) },
    { id: "ap-physics", name: "AP Physics 1", href: "topics/ap-physics/index.html", modules: unitModules([
      "Kinematics", "Force and Translational Dynamics", "Work, Energy, and Power", "Linear Momentum",
      "Torque and Rotational Dynamics", "Energy and Momentum of Rotating Systems", "Oscillations", "Fluids",
    ]) },
    { id: "ap-calculus", name: "AP Calculus", href: "topics/ap-calculus/index.html", modules: unitModules([
      "Limits and Continuity", "Differentiation: Definition and Fundamental Properties",
      "Differentiation: Composite, Implicit, and Inverse Functions", "Contextual Applications of Differentiation",
      "Analytical Applications of Differentiation", "Integration and Accumulation of Change",
      "Differential Equations", "Applications of Integration",
      "Parametric Equations, Polar Coordinates, and Vector-Valued Functions", "Infinite Sequences and Series",
    ]) },
    { id: "ap-biology", name: "AP Biology", href: "topics/ap-biology/index.html", modules: unitModules([
      "Chemistry of Life", "Cell Structure and Function", "Cellular Energetics", "Cell Communication and Cell Cycle",
      "Heredity", "Gene Expression and Regulation", "Natural Selection", "Ecology",
    ]) },
    // chapters are the modules; each section (1.1, 1.2, …) is a lesson
    { id: "maisa-statistics", name: "Maisa Statistics", href: "topics/maisa-statistics/index.html", modules: [
      { name: "The Nature of Probability and Statistics", lessons: [["maisa-1-1", 8, "Descriptive and Inferential Statistics"],
        ["maisa-1-2", 8, "Variables and Types of Data"], ["maisa-1-3", 8, "Data Collection and Sampling Techniques"],
        ["maisa-1-4", 8, "Experimental Design"]] },
      { name: "Frequency Distributions and Graphs", lessons: [["maisa-2-1", 8, "Organizing Data"],
        ["maisa-2-2", 8, "Histograms, Frequency Polygons, and Ogives"], ["maisa-2-3", 8, "Other Types of Graphs"]] },
      { name: "Data Description", lessons: [["maisa-3-1", 8, "Measures of Central Tendency"],
        ["maisa-3-2", 8, "Measures of Variation"], ["maisa-3-3", 8, "Measures of Position"],
        ["maisa-3-4", 8, "Exploratory Data Analysis"]] },
      { name: "Probability and Counting Rules", lessons: [["maisa-4-1", 8, "Sample Spaces and Probability"],
        ["maisa-4-2", 8, "The Addition Rules for Probability"], ["maisa-4-3", 8, "The Multiplication Rules and Conditional Probability"],
        ["maisa-4-4", 8, "Counting Rules"], ["maisa-4-5", 8, "Probability and Counting Rules"]] },
      { name: "Discrete Probability Distributions", lessons: [["maisa-5-1", 8, "Probability Distributions"],
        ["maisa-5-2", 8, "Mean, Variance, Standard Deviation, and Expectation"], ["maisa-5-3", 8, "The Binomial Distribution"]] },
      { name: "Normal Distribution", lessons: [["maisa-6-1", 8, "Normal Distributions"],
        ["maisa-6-2", 8, "Applications of the Normal Distribution"], ["maisa-6-3", 8, "The Central Limit Theorem"]] },
      { name: "Confidence Intervals and Sample Size", lessons: [["maisa-7-1", 8, "Confidence Intervals"],
        ["maisa-7-2", 8, "Confidence Intervals for the Mean When σ Is Known"], ["maisa-7-3", 8, "Confidence Intervals for the Mean When σ Is Unknown"],
        ["maisa-7-4", 8, "Confidence Intervals and Sample Size for Proportions"]] },
      { name: "Hypothesis Testing", lessons: [["maisa-8-1", 8, "Steps in Hypothesis Testing"], ["maisa-8-2", 8, "z Test for a Mean"],
        ["maisa-8-3", 8, "t Test for a Mean"], ["maisa-8-4", 8, "z Test for a Proportion"]] },
      { num: 10, name: "Correlation and Regression", lessons: [["maisa-10-1", 8, "Correlation"], ["maisa-10-2", 8, "Regression"]] }, // the outline has no Chapter 9
    ] },
  ];

  // ---------- storage ----------
  function get(key) {
    try { return localStorage.getItem(PREFIX + key) === "1"; } catch (e) { return false; }
  }
  function set(key, done) {
    try { done ? localStorage.setItem(PREFIX + key, "1") : localStorage.removeItem(PREFIX + key); } catch (e) {}
  }
  function countDone(group) {
    let n = 0;
    try {
      for (let i = 0; i < localStorage.length; i++) {
        if (localStorage.key(i).startsWith(PREFIX + group + ":")) n++;
      }
    } catch (e) {}
    return n;
  }
  function getMine() {
    try {
      const ids = JSON.parse(localStorage.getItem(MINE_KEY) || "[]");
      return COURSES.map((c) => c.id).filter((id) => ids.includes(id));
    } catch (e) { return []; }
  }
  function setMine(ids) {
    try { localStorage.setItem(MINE_KEY, JSON.stringify(ids)); } catch (e) {}
  }
  function toggleMine(id) {
    const mine = getMine();
    setMine(mine.includes(id) ? mine.filter((x) => x !== id) : mine.concat(id));
    render();
  }

  // ---------- course math ----------
  const lessonDone = (l) => l !== null && countDone(l[0]) >= l[1];
  const moduleDone = (m) => m.lessons.every(lessonDone);
  function courseStats(course) {
    const built = course.modules.flatMap((m) => m.lessons).filter(Boolean);
    return {
      modsDone: course.modules.filter(moduleDone).length,
      modsTotal: course.modules.length,
      lessonsDone: built.filter(lessonDone).length,
      lessonsReady: built.length,
    };
  }

  // tiny DOM helper
  function el(tag, attrs, ...kids) {
    const n = document.createElement(tag);
    Object.entries(attrs || {}).forEach(([k, v]) => {
      if (k === "class") n.className = v;
      else if (k === "text") n.textContent = v;
      else n.setAttribute(k, v);
    });
    kids.forEach((k) => k && n.append(k));
    return n;
  }
  function bar(fraction) {
    const fill = el("span");
    fill.style.width = Math.round(fraction * 100) + "%";
    return el("span", { class: "progress-bar" }, fill);
  }

  // ---------- home: ring ----------
  function renderRing(root, mine) {
    const courses = COURSES.filter((c) => mine.includes(c.id));
    let modsDone = 0, modsTotal = 0, lessonsDone = 0, lessonsReady = 0;
    courses.forEach((c) => {
      const s = courseStats(c);
      modsDone += s.modsDone; modsTotal += s.modsTotal;
      lessonsDone += s.lessonsDone; lessonsReady += s.lessonsReady;
    });

    const fill = root.querySelector(".ring-fill");
    if (fill) {
      const c = 2 * Math.PI * fill.r.baseVal.value;
      fill.style.strokeDasharray = (modsTotal ? (c * modsDone) / modsTotal : 0) + " " + c;
      fill.style.visibility = modsDone ? "visible" : "hidden"; // round caps draw a dot at 0
    }
    const count = root.querySelector(".ring-count");
    if (count) count.textContent = modsDone + " / " + modsTotal;
    const summary = root.querySelector(".ring-lessons");
    if (summary) {
      summary.textContent = courses.length
        ? "Tracking " + courses.length + (courses.length === 1 ? " course" : " courses") +
          " · " + lessonsDone + " of " + lessonsReady + " available lessons finished"
        : "You haven't picked any courses yet. Add the ones you want to learn and your progress shows up here.";
    }
  }

  // ---------- home: collapsible course panels ----------
  function renderMyCourses(root, mine) {
    const openIds = new Set([...root.querySelectorAll("details[open]")].map((d) => d.dataset.id));
    root.innerHTML = "";
    const courses = COURSES.filter((c) => mine.includes(c.id));

    if (!courses.length) {
      root.append(el("div", { class: "empty-state" },
        el("p", { text: "No courses selected yet." }),
        el("a", { class: "btn btn-primary", href: "courses.html", text: "Browse available courses" })));
      return;
    }

    courses.forEach((course) => {
      const s = courseStats(course);
      const summary = el("summary", {},
        el("span", { class: "cp-name", text: course.name }),
        el("span", { class: "progress" }, bar(s.modsDone / s.modsTotal),
          el("span", { class: "progress-text", text: s.modsDone + " / " + s.modsTotal + " modules" })));

      const list = el("ol", { class: "cp-modules" });
      course.modules.forEach((m, i) => {
        const built = m.lessons.filter(Boolean);
        let status, cls;
        if (moduleDone(m)) { status = "Done ✓"; cls = "is-done"; }
        else if (built.length) {
          const done = built.filter(lessonDone).length;
          status = done + " of " + built.length + (built.length === 1 ? " lesson" : " lessons") + " done" +
            (built.length < m.lessons.length ? " · more coming" : "");
          cls = done ? "is-started" : "is-ready";
        } else { status = "Coming soon"; cls = "is-soon"; }
        list.append(el("li", { class: cls },
          el("span", { class: "cp-num", text: String(m.num || i + 1) }),
          el("span", { class: "cp-mod", text: m.name }),
          el("span", { class: "cp-status", text: status })));
      });

      const remove = el("button", { class: "linklike", type: "button", text: "Remove from my courses" });
      remove.addEventListener("click", () => toggleMine(course.id));

      const details = el("details", { class: "course-panel", "data-id": course.id }, summary,
        el("div", { class: "cp-body" }, list,
          el("div", { class: "cp-actions" },
            el("a", { class: "btn btn-primary", href: course.href, text: "Open course →" }), remove)));
      if (openIds.has(course.id)) details.open = true;
      root.append(details);
    });
  }

  // ---------- render everything ----------
  function render() {
    const mine = getMine();

    document.querySelectorAll("[data-progress-mark]").forEach((n) => {
      n.classList.toggle("is-done", get(n.dataset.progressMark));
    });
    document.querySelectorAll("[data-progress-group]").forEach((n) => {
      const total = Number(n.dataset.progressTotal);
      const done = Math.min(countDone(n.dataset.progressGroup), total);
      const fill = n.querySelector(".progress-bar span");
      const text = n.querySelector(".progress-text");
      if (fill) fill.style.width = (100 * done) / total + "%";
      if (text) text.textContent = done === total ? "All " + total + " done ✓" : done + " / " + total + " done";
    });
    document.querySelectorAll("[data-course]").forEach((n) => {
      n.classList.toggle("is-mine", mine.includes(n.dataset.course));
    });
    document.querySelectorAll("[data-course-toggle]").forEach((b) => {
      const on = mine.includes(b.dataset.courseToggle);
      b.classList.toggle("is-mine", on);
      b.textContent = on ? "✓ In my courses" : "+ Add to my courses";
      b.title = on ? "Click to remove from my courses" : "";
    });
    document.querySelectorAll("[data-progress-ring]").forEach((n) => renderRing(n, mine));
    document.querySelectorAll("[data-my-courses]").forEach((n) => renderMyCourses(n, mine));
  }

  // ---------- events ----------
  document.querySelectorAll("[data-progress]").forEach((box) => {
    box.checked = get(box.dataset.progress);
    box.addEventListener("change", () => {
      set(box.dataset.progress, box.checked);
      render();
    });
  });
  document.querySelectorAll("[data-course-toggle]").forEach((b) => {
    b.addEventListener("click", (e) => {
      e.preventDefault();
      e.stopPropagation();
      toggleMine(b.dataset.courseToggle);
    });
  });

  // close the "Available Courses" dropdown on outside click or Escape
  document.addEventListener("click", (e) => {
    document.querySelectorAll(".nav-menu[open]").forEach((d) => { if (!d.contains(e.target)) d.open = false; });
  });
  document.addEventListener("keydown", (e) => {
    if (e.key === "Escape") document.querySelectorAll(".nav-menu[open]").forEach((d) => { d.open = false; });
  });

  render();
})();
