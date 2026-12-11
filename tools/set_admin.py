"""Set the admin password: python tools/set_admin.py <new-password> [email]
Rewrites the admin hash in assets/js/config.js."""
import hashlib, re, sys, os
p = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'assets', 'js', 'config.js')
if len(sys.argv) < 2: sys.exit(__doc__)
h = hashlib.sha256(('prepify:' + sys.argv[1]).encode()).hexdigest()
s = open(p, encoding='utf-8').read()
s = re.sub(r'hash: "[0-9a-f]{64}"', 'hash: "%s"' % h, s)
if len(sys.argv) > 2: s = re.sub(r'(admin: \{[^}]*?email: )"[^"]*"', r'\1"%s"' % sys.argv[2], s)
open(p, 'w', encoding='utf-8').write(s); print('admin updated')
