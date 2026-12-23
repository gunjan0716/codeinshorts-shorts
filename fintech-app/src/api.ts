// Fake server. Replace this file with real HTTPS calls to your backend.
const DEMO = { phone: '9876543210', pin: '1234' };
const wait = (ms: number) => new Promise((done) => setTimeout(done, ms));

export async function loginApi(phone: string, pin: string) {
  await wait(700);
  if (phone !== DEMO.phone || pin !== DEMO.pin) {
    throw new Error('Wrong number or PIN');
  }
  return 'demo-token-' + Date.now();
}
