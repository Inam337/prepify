/* Prepify site settings – edit this file to publish tests to students.
 * current: chapter numbers (of 9th Physics) that students can see right now.
 * admin:   the admin account. Change the password with:  python tools/set_admin.py
 * NOTE: this is a static site, so these checks run in the browser. They stop
 * casual access but are not server-side security. */
window.PREPIFY_CONFIG = {
  admin: { name: "Prepify Admin", email: "admin@prepify.pk", hash: "5fe37714bf7d6f776c6b1dabb0319114f822b3d5475641eed3b93dbc0eba9f4b" },
  // built-in student accounts (in addition to students who sign up)
  students: [
    { name: "Demo Student", email: "student@prepify.pk", school: "Demo School", klass: "9th", hash: "ab3be80c5d251e1cbcff5e4aa35214985d9556788b0ce0e02449475abf363c8e" }
  ],
  // show these logins at the bottom of the login page. Set show:false before going public.
  demo: { show: true, student: { email: "student@prepify.pk", password: "Student@Demo26" }, admin: { email: "admin@prepify.pk", password: "Prepify@Admin26" } },
  // public contact details shown on the Contact page. Leave a value empty to hide that channel.
  // whatsapp: digits only with country code, e.g. "923001234567"
  contact: { email: "", whatsapp: "", city: "Rawalpindi, Pakistan" },
  current: { "9-physics": [1], "9-maths": [1] }
};
