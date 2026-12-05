'use client';

import { useEffect } from 'react';

export function KeyboardWatcher() {
  useEffect(() => {
    const viewport = window.visualViewport;
    const baselineHeight = window.innerHeight;
    const baselineScale = viewport?.scale ?? 1;
    const update = () => {
      const current = window.visualViewport;
      const keyboardOpen = current
        ? current.height < window.innerHeight - 100 || Math.abs(current.scale - baselineScale) >= 0.2
        : window.innerHeight < baselineHeight - 140;
      document.body.classList.toggle('keyboard-open', keyboardOpen);
    };
    update();
    if (viewport) {
      viewport.addEventListener('resize', update);
      viewport.addEventListener('scroll', update);
    } else {
      window.addEventListener('resize', update);
    }
    return () => {
      if (viewport) {
        viewport.removeEventListener('resize', update);
        viewport.removeEventListener('scroll', update);
      } else {
        window.removeEventListener('resize', update);
      }
      document.body.classList.remove('keyboard-open');
    };
  }, []);

  return null;
}
