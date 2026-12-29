/* Courbes de vitesse mesurées sur des montages professionnels.
 * Formules reprises de motionmaxxing (runtime/motion.js), © Tejash Makwana, licence Apache-2.0 :
 * https://github.com/Tejashmakwana/motionmaxxing — seules les courbes utiles ici sont gardées. */
window.MVT = (function () {
  function g(f) { return function (t) { return t <= 0 ? 0 : t >= 1 ? 1 : f(t); }; }
  var d = 1 - Math.exp(-3.41), n = .942 * (1 - Math.exp(-1 / .118)) + .058;
  return {
    pose:   g(function (t) { return (1 - Math.exp(-3.41 * t)) / d; }),                       // softLand : textes, cartes, barres
    claque: g(function (t) { return (.942 * (1 - Math.exp(-t / .118)) + .058 * t) / n; }),   // snapSettle : l'élément fort de la scène
    glisse: g(function (t) { return 1 - Math.pow(1 - t, 1.7); }),                            // glide : courbes, mouvements moyens
    file:   g(function (t) { return t; }),                                                   // cruise : dérive de caméra
    fuit:   g(function (t) { return Math.pow(t, 2.6); })                                     // accelExit : sortie vers la coupe
  };
})();
