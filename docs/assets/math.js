window.MathJax = {
  tex: { inlineMath: [['\\(', '\\)']], displayMath: [['\\[', '\\]']] },
  startup: {
    ready() {
      MathJax.startup.defaultReady();
      window.document$?.subscribe(() => MathJax.startup.promise.then(() => {
        MathJax.typesetClear();
        return MathJax.typesetPromise([document.querySelector('article')]);
      }));
    }
  }
};
