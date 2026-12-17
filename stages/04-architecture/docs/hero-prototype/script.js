(() => {
  const hero = document.querySelector(".hero");
  const motionPreference = window.matchMedia(
    "(prefers-reduced-motion: reduce)",
  );
  const video = hero?.querySelector(".hero__video");
  const mediaControl = hero?.querySelector(".hero__media-control");
  const controlLabel = mediaControl?.querySelector("[data-control-label]");
  const action = hero?.querySelector(".hero__action");
  const currentArrow = action?.querySelector(".hero__arrow--current");
  const incomingArrow = action?.querySelector(".hero__arrow--incoming");
  let splitText;
  let pauseReason = null;
  let heroInView = false;

  if (!hero) return;

  function initArrowAnimation() {
    if (!window.gsap || !action || !currentArrow || !incomingArrow) return;

    document.documentElement.classList.add("gsap-ready");
    gsap.set(currentArrow, { xPercent: 0 });
    gsap.set(incomingArrow, { xPercent: -135 });

    function animateArrow(isActive) {
      if (action.dataset.active === String(isActive)) return;
      action.dataset.active = String(isActive);

      const positions = motionPreference.matches
        ? { current: 0, incoming: -135 }
        : { current: isActive ? 135 : 0, incoming: isActive ? 0 : -135 };
      const timing = motionPreference.matches
        ? { duration: 0 }
        : { duration: 0.28, ease: "power2.inOut", overwrite: "auto" };

      gsap.to(currentArrow, { ...timing, xPercent: positions.current });
      gsap.to(incomingArrow, { ...timing, xPercent: positions.incoming });
    }

    function syncArrow() {
      animateArrow(action.matches(":hover, :focus-within"));
    }

    action.addEventListener("pointerenter", (event) => {
      if (event.pointerType !== "touch") animateArrow(true);
    });
    action.addEventListener("pointerleave", syncArrow);
    action.addEventListener("focusin", () => animateArrow(true));
    action.addEventListener("focusout", () => requestAnimationFrame(syncArrow));

    return animateArrow;
  }

  function animateHeadline() {
    if (!splitText || motionPreference.matches || !window.gsap) return;

    gsap.killTweensOf(splitText.chars);
    gsap.set(splitText.chars, {
      clearProps: "transform,opacity,visibility",
    });
    gsap.from(splitText.chars, {
      duration: 0.75,
      z: 350,
      rotationX: 80,
      rotationY: -45,
      y: -60,
      autoAlpha: 0,
      transformOrigin: "50% 50%",
      stagger: 0.015,
      ease: "power3.out",
    });
  }

  function initHeadlineAnimation() {
    if (!window.gsap || !window.SplitText) return;

    gsap.registerPlugin(SplitText);

    document.fonts.ready.then(() => {
      splitText = SplitText.create(".split", {
        type: "words, chars",
        wordsClass: "word",
        charsClass: "char",
      });

      if (heroInView) animateHeadline();
    });
  }

  function setMediaControl(state) {
    if (!mediaControl || !controlLabel) return;

    if (motionPreference.matches) {
      mediaControl.hidden = true;
      return;
    }

    const labels = {
      playing: "Pausar animación",
      paused: pauseReason === "user" ? "Reanudar animación" : "Reproducir animación",
    };

    mediaControl.hidden = false;
    mediaControl.dataset.state = state;
    controlLabel.textContent = labels[state];
    mediaControl.setAttribute("aria-label", labels[state]);
  }

  function updateMediaControl() {
    if (!video || !mediaControl) return;

    if (motionPreference.matches || !heroInView || document.hidden || video.ended) {
      if (motionPreference.matches) hero.classList.add("hero--static");
      mediaControl.hidden = true;
      return;
    }

    if (video.paused) setMediaControl("paused");
    else setMediaControl("playing");
  }

  async function playVideo() {
    if (!video || motionPreference.matches || !heroInView) return;

    pauseReason = null;
    try {
      await video.play();
    } catch {
      updateMediaControl();
    }
  }

  function pauseForContext(reason) {
    if (!video || video.paused || video.ended) return;
    pauseReason = reason;
    video.pause();
  }

  function enterHero() {
    heroInView = true;
    animateHeadline();

    if (!video) return;

    if (motionPreference.matches) {
      hero.classList.add("hero--static");
      updateMediaControl();
      return;
    }

    hero.classList.remove("hero--static");

    if (pauseReason === "user") {
      updateMediaControl();
      return;
    }

    if ((video.ended || video.currentTime > 0) && video.readyState > 0) {
      video.currentTime = 0;
    }

    playVideo();
  }

  function leaveHero() {
    heroInView = false;
    if (mediaControl) mediaControl.hidden = true;
    hero.classList.remove("hero--video-playing");

    if (!video || pauseReason === "user") return;

    pauseReason = "viewport";
    video.pause();
    if (video.readyState > 0) video.currentTime = 0;
  }

  function initVideo() {
    if (!video || !mediaControl) return;

    video.addEventListener("playing", () => {
      hero.classList.remove("hero--static");
      hero.classList.add("hero--video-playing");
      pauseReason = null;
      updateMediaControl();
    });
    video.addEventListener("pause", updateMediaControl);
    video.addEventListener("ended", updateMediaControl);

    mediaControl.addEventListener("click", () => {
      if (video.paused) {
        if (video.ended) video.currentTime = 0;
        playVideo();
      } else {
        pauseReason = "user";
        video.pause();
        updateMediaControl();
      }
    });

    if ("IntersectionObserver" in window) {
      const observer = new IntersectionObserver(([entry]) => {
        const isVisible = entry.isIntersecting && entry.intersectionRatio >= 0.2;
        if (isVisible && !heroInView) enterHero();
        else if (!isVisible && heroInView) leaveHero();
      }, { threshold: [0, 0.2] });
      observer.observe(hero);
    } else {
      enterHero();
    }

    document.addEventListener("visibilitychange", () => {
      if (document.hidden) pauseForContext("visibility");
      else if (heroInView && pauseReason !== "user") enterHero();
    });

    if (motionPreference.matches) {
      hero.classList.add("hero--static");
      updateMediaControl();
    }
  }

  const animateArrow = initArrowAnimation();
  initHeadlineAnimation();
  initVideo();

  motionPreference.addEventListener("change", (event) => {
    if (event.matches) {
      if (splitText) {
        gsap.killTweensOf(splitText.chars);
        gsap.set(splitText.chars, {
          clearProps: "transform,opacity,visibility",
        });
      }

      if (video) {
        pauseReason = "reduced-motion";
        video.pause();
        hero.classList.remove("hero--video-playing");
        hero.classList.add("hero--static");
        if (video.readyState > 0) video.currentTime = 0;
      }

      if (mediaControl) mediaControl.hidden = true;
    } else {
      if (heroInView) enterHero();
      else {
        hero.classList.remove("hero--static");
        updateMediaControl();
      }
    }

    if (animateArrow && action) {
      gsap.killTweensOf([currentArrow, incomingArrow]);
      gsap.set(currentArrow, { xPercent: 0 });
      gsap.set(incomingArrow, { xPercent: -135 });
      action.dataset.active = "false";
      animateArrow(action.matches(":hover, :focus-within"));
    }
  });
})();
