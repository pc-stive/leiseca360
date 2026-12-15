// Sincronização do site próprio: login com Google e Firestore (Firebase).
// Sem firebase-config.js preenchido, o app continua salvando só no aparelho.
import { FB_CONFIG } from './firebase-config.js';

const V = '13.5.1';
const B = 'https://www.gstatic.com/firebasejs/' + V + '/';

export async function start(app) {
  if (!FB_CONFIG || !FB_CONFIG.apiKey) { app.setAuth(null); return; }
  const [{ initializeApp }, A, F] = await Promise.all([
    import(B + 'firebase-app.js'), import(B + 'firebase-auth.js'), import(B + 'firebase-firestore.js')
  ]);
  const fa = initializeApp(FB_CONFIG);
  const auth = A.getAuth(fa);
  const db = F.initializeFirestore(fa, { ignoreUndefinedProperties: true });
  let unsub = null;
  app.setAuth({
    signIn: () => A.signInWithPopup(auth, new A.GoogleAuthProvider())
      .catch(e => app.toast('Não foi possível entrar (' + (e.code || e.message) + ')')),
    signOut: () => A.signOut(auth)
  });
  A.onAuthStateChanged(auth, u => {
    if (unsub) { unsub(); unsub = null; }
    if (!u) { app.detach(); return; }
    const c = F.collection(db, 'users', u.uid, 'docs');
    const col = {
      doc: k => ({ set: v => F.setDoc(F.doc(c, k), v), delete: () => F.deleteDoc(F.doc(c, k)) }),
      onSnapshot: (cb, err) => {
        unsub = F.onSnapshot(c, { includeMetadataChanges: true }, s => cb({
          docs: s.docs.map(d => ({ id: d.id, data: () => d.data() })),
          metadata: { fromCache: s.metadata.fromCache }
        }), err);
      }
    };
    app.attach(col, (u.email || u.displayName || 'conta Google'));
  });
}
