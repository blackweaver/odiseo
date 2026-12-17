(() => {
  const links = [...document.querySelectorAll(".app-link")];
  const reduceMotion = window.matchMedia("(prefers-reduced-motion: reduce)");

  if (!links.length) return;

  const segment = (text) => {
    if ("Segmenter" in Intl) {
      return [...new Intl.Segmenter(document.documentElement.lang || "es", { granularity: "grapheme" }).segment(text)]
        .map((part) => part.segment);
    }
    return Array.from(text);
  };

  function placeCharacters(line, context) {
    const text = line.textContent;
    const characters = segment(text);
    const spans = [];
    let prefix = "";

    line.replaceChildren();
    context.fontKerning = "normal";

    for (const character of characters) {
      const span = document.createElement("span");
      span.className = "app-link__char";
      span.textContent = character;
      const x = prefix ? context.measureText(`${prefix}${character}`).width - context.measureText(character).width : 0;
      span.style.left = `${x}px`;
      line.append(span);
      spans.push(span);
      prefix += character;
    }

    const width = context.measureText(text).width;
    line.style.width = `${width}px`;
    return spans;
  }

  async function init() {
    if (document.fonts?.ready) await document.fonts.ready;

    const canvas = document.createElement("canvas");
    const context = canvas.getContext("2d");
    if (!context) return;

    const entries = links.map((link) => {
      const lines = [...link.querySelectorAll(".app-link__line")];
      const words = link.querySelector(".app-link__words");
      const style = getComputedStyle(lines[0]);
      context.font = `${style.fontStyle} ${style.fontWeight} ${style.fontSize} ${style.fontFamily}`;
      context.fontKerning = "normal";

      const first = placeCharacters(lines[0], context);
      const second = placeCharacters(lines[1], context);
      const width = context.measureText(lines[0].textContent).width;
      words.style.width = `${width}px`;

      return { link, first, second, all: [...first, ...second] };
    });

    if (!window.gsap) return;

    document.documentElement.classList.add("gsap-ready");

    const action = document.querySelector(".app-header__action");
    const currentArrow = action?.querySelector(".app-header__arrow--current");
    const incomingArrow = action?.querySelector(".app-header__arrow--incoming");

    if (action && currentArrow && incomingArrow) {
      gsap.set(currentArrow, { xPercent: 0 });
      gsap.set(incomingArrow, { xPercent: -135 });
    }

    for (const entry of entries) {
      gsap.set(entry.first, { yPercent: 0, scaleY: 1 });
      gsap.set(entry.second, {
        yPercent: 135,
        scaleY: 1.3,
        transformOrigin: "50% 0%",
      });
    }

    function animate(entry, active) {
      const { link, first, second, all } = entry;
      if (link.dataset.active === String(active)) return;
      link.dataset.active = String(active);

      if (reduceMotion.matches) {
        gsap.killTweensOf(all);
        gsap.set(first, { yPercent: 0, scaleY: 1 });
        gsap.set(second, { yPercent: 135, scaleY: 1.3 });
        return;
      }

      const timing = {
        duration: 0.22,
        ease: active ? "power2.out" : "power2.inOut",
        stagger: { each: 0.02, from: active ? "start" : "end" },
        overwrite: "auto",
      };

      gsap.to(first, { ...timing, yPercent: active ? -135 : 0, scaleY: 1 });
      gsap.to(second, {
        ...timing,
        yPercent: active ? 0 : 135,
        scaleY: active ? 1 : 1.3,
        transformOrigin: "50% 0%",
      });

    }

    function sync(entry) {
      const active = entry.link.matches(":hover, :focus-within");
      if (entry.link.dataset.active !== String(active)) animate(entry, active);
    }

    function animateAction(active) {
      if (!action || !currentArrow || !incomingArrow) return;
      if (action.dataset.active === String(active)) return;
      action.dataset.active = String(active);

      const destinations = reduceMotion.matches
        ? { current: 0, incoming: -135 }
        : { current: active ? 135 : 0, incoming: active ? 0 : -135 };
      const timing = reduceMotion.matches
        ? { duration: 0 }
        : { duration: 0.28, ease: "power2.inOut", overwrite: "auto" };

      gsap.to(currentArrow, { ...timing, xPercent: destinations.current });
      gsap.to(incomingArrow, { ...timing, xPercent: destinations.incoming });
    }

    function syncAction() {
      if (!action) return;
      animateAction(action.matches(":hover, :focus-within"));
    }

    if (action && currentArrow && incomingArrow) {
      action.addEventListener("pointerenter", (event) => {
        if (event.pointerType !== "touch") animateAction(true);
      });
      action.addEventListener("pointerleave", syncAction);
      action.addEventListener("focusin", () => animateAction(true));
      action.addEventListener("focusout", () => requestAnimationFrame(syncAction));
    }

    for (const entry of entries) {
      entry.link.addEventListener("pointerenter", (event) => {
        if (event.pointerType !== "touch") animate(entry, true);
      });
      entry.link.addEventListener("pointerleave", () => sync(entry));
      entry.link.addEventListener("focusin", () => animate(entry, true));
      entry.link.addEventListener("focusout", () => requestAnimationFrame(() => sync(entry)));
    }

    reduceMotion.addEventListener("change", () => {
      for (const entry of entries) {
        gsap.killTweensOf(entry.all);
        gsap.set(entry.first, { yPercent: 0, scaleY: 1 });
        gsap.set(entry.second, { yPercent: 135, scaleY: 1.3 });
        entry.link.dataset.active = "false";
        sync(entry);
      }

      if (action && currentArrow && incomingArrow) {
        gsap.killTweensOf([currentArrow, incomingArrow]);
        gsap.set(currentArrow, { xPercent: 0 });
        gsap.set(incomingArrow, { xPercent: -135 });
        action.dataset.active = "false";
        syncAction();
      }
    });
  }

  init();
})();
