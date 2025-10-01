(function () {
    // In-memory set of notified reminder IDs for this page load
    const notifiedKey = 'reminders_notified_ids_v1';
    function loadNotified() {
        try { return new Set(JSON.parse(localStorage.getItem(notifiedKey) || '[]')); } catch { return new Set(); }
    }
    function saveNotified(set) {
        localStorage.setItem(notifiedKey, JSON.stringify(Array.from(set)));
    }

    const notified = loadNotified();

    function canNotify() {
        return 'Notification' in window && Notification.permission === 'granted';
    }

    function ensurePermission() {
        if ('Notification' in window && Notification.permission === 'default') {
            Notification.requestPermission();
        }
    }

    function parseWhen(iso) {
        const d = new Date(iso);
        if (isNaN(d.getTime())) return null;
        return d;
    }

    function maybeNotify(reminder) {
        if (!canNotify()) return;
        if (notified.has(reminder.id)) return;
        const when = parseWhen(reminder.when);
        if (!when) return;
        const now = new Date();
        // Allow a 60-second window around the scheduled time
        const diffMs = now.getTime() - when.getTime();
        if (diffMs >= 0 && diffMs < 60000) {
            const body = reminder.description ? reminder.description : 'Reminder time!';
            try {
                new Notification(reminder.title, { body });
                notified.add(reminder.id);
                saveNotified(notified);
            } catch (e) {
                // Ignore notification errors
            }
        }
    }

    function tick() {
        const list = Array.isArray(window.REMINDERS) ? window.REMINDERS : [];
        for (const r of list) {
            maybeNotify(r);
        }
    }

    document.addEventListener('visibilitychange', ensurePermission);
    ensurePermission();
    setInterval(tick, 15000);
    // initial tick after load
    setTimeout(tick, 1000);
})();
