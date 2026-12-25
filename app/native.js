// The iPhone side: vibration, reminders, saving, calls and the status bar. In a browser all of this quietly does nothing.
const native = (() => {
  const C = globalThis.capacitorExports, on = !!C?.Capacitor?.isNativePlatform?.();
  const quiet = (p) => { try { return Promise.resolve(p()).catch(() => null); } catch (_) { return Promise.resolve(null); } };
  const plug = (n) => on ? C.registerPlugin(n) : null;
  const Haptics = plug('Haptics'), Notify = plug('LocalNotifications'), Store = plug('Preferences'), Bar = plug('StatusBar');
  const TYPE = 'checkin', AHEAD = 14; // reminders are booked two weeks ahead and renewed each time the app opens
  let queue = Promise.resolve();
  return {
    on,
    test: on, // test build: hold the word "Instead" on Today to skip ahead. Set to false before the App Store.
    tap: () => on && quiet(() => Haptics.impact({ style: 'LIGHT' })),
    land: () => on && quiet(() => Haptics.impact({ style: 'MEDIUM' })),
    full: () => on && quiet(() => Haptics.notification({ type: 'SUCCESS' })),
    tick: () => on && quiet(() => Haptics.selectionChanged()),
    bar: (light) => on && quiet(() => Bar.setStyle({ style: light ? 'DARK' : 'LIGHT' })),
    // The phone can clear a web page's storage when it runs low, so a second copy goes in the app's own
    keep: (key, value) => on && quiet(() => Store.set({ key, value })),
    recall: async (key) => on ? (await quiet(() => Store.get({ key })))?.value ?? null : null,
    call: (number) => { location.href = 'tel:' + number; },
    allow: async () => { if (!on) return true; const p = await quiet(() => Notify.requestPermissions()); return p?.display === 'granted'; },
    // plan: null, or { h (0-23), m, days: [Monday..Sunday], done: true if today is already logged }
    remind: (plan) => { if (!on) return; queue = queue.then(() => quiet(async () => {
      const old = await Notify.getPending(); if (old.notifications.length) await Notify.cancel({ notifications: old.notifications.map(({ id }) => ({ id })) });
      if (!plan || (await Notify.checkPermissions()).display !== 'granted') return;
      const list = [];
      for (let i = plan.done ? 1 : 0; i < AHEAD; i++) { const at = new Date(); at.setDate(at.getDate() + i); at.setHours(plan.h, plan.m, 0, 0); if (at > new Date() && plan.days[(at.getDay() + 6) % 7]) list.push({ id: 100 + i, title: 'How did today go?', body: 'It takes 3 seconds.', actionTypeId: TYPE, schedule: { at } }); }
      if (list.length) await Notify.schedule({ notifications: list });
    })); },
    onReminder: (fn) => { if (!on) return; quiet(() => Notify.registerActionTypes({ types: [{ id: TYPE, actions: [{ id: 'none', title: 'No drinks today', foreground: true }, { id: 'some', title: 'I had a drink', foreground: true }] }] })); quiet(() => Notify.addListener('localNotificationActionPerformed', (e) => fn(e.actionId))); },
  };
})();
