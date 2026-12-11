/* Tailwind (Play CDN) theme for Prepify.
 * Preflight is OFF so Tailwind utilities sit on top of assets/css/style.css without resetting it. */
(function () {
  if (typeof tailwind === "undefined") return; // CDN not reachable: the site still works with style.css
  tailwind.config = {
    corePlugins: { preflight: false, container: false },
    theme: {
      extend: {
        colors: {
          navy: { DEFAULT: "#111111", 2: "#262626" },
          brand: { DEFAULT: "#262626", 2: "#000000" },
          gold: { DEFAULT: "#e5e5e5" }
        },
        boxShadow: { glow: "0 10px 40px -10px rgba(20,120,240,.45)", pop: "0 18px 50px -12px rgba(10,34,89,.35)" },
        keyframes: {
          fadeUp: { "0%": { opacity: 0, transform: "translateY(18px)" }, "100%": { opacity: 1, transform: "none" } },
          floaty: { "0%,100%": { transform: "translateY(0)" }, "50%": { transform: "translateY(-8px)" } },
          shimmer: { "0%": { backgroundPosition: "-200% 0" }, "100%": { backgroundPosition: "200% 0" } },
          popIn: { "0%": { opacity: 0, transform: "scale(.96) translateY(-6px)" }, "100%": { opacity: 1, transform: "none" } },
          gradientX: { "0%,100%": { backgroundPosition: "0% 50%" }, "50%": { backgroundPosition: "100% 50%" } }
        },
        animation: {
          "fade-up": "fadeUp .7s cubic-bezier(.2,.8,.2,1) both",
          floaty: "floaty 4s ease-in-out infinite",
          shimmer: "shimmer 3s linear infinite",
          "pop-in": "popIn .18s ease-out both",
          "gradient-x": "gradientX 8s ease infinite"
        }
      }
    }
  };
})();
