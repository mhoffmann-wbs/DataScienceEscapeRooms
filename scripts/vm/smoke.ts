// Restores the saved guest in Node and checks what the shell puzzles rely on: a room's setup switches
// the console to its user and hostname, commands run as that user, checks run as root, a reset gives a
// fresh machine, and the guest has the tools rooms use. Add a check whenever the guest changes.
//
//   npm run vm:smoke
import { stripAnsi } from '../../src/vm/config.ts';
import { guestBuilt, restoreGuest } from '../../src/vm/nodeGuest.ts';

if (!guestBuilt()) {
  console.error('No guest in vendor/vm/. Run npm run vm:build, then npm run vm:state.');
  process.exit(1);
}

const started = Date.now();
const { emulator, runner } = await restoreGuest();
let console0 = '';
emulator.add_listener('serial0-output-byte', (byte: number) => (console0 += String.fromCharCode(byte)));
let failed = 0;

function expect(name: string, ok: boolean, detail = '') {
  console.log(`${ok ? '✓' : '✗'} ${name}${ok || !detail ? '' : `\n  ${detail.replace(/\n/g, '\n  ')}`}`);
  if (!ok) failed++;
}

const machine = { user: 'kim', hostname: 'smoke-test', setup: 'mkdir -p /home/kim/box\necho hello > /home/kim/box/note.txt\nchown -R kim:kim /home/kim/box' };
await runner.setup(machine);
await new Promise((r) => setTimeout(r, 1500));
expect('the console logs the room user in', stripAnsi(console0).includes('kim@smoke-test:~$'), stripAnsi(console0).slice(-300));
expect('the console shows no login banner', !stripAnsi(console0).split('kim@smoke-test')[1]?.includes('Debian'));

const who = await runner.asUser('whoami; pwd; cat box/note.txt; echo "$PATH" | grep -c /usr/bin', 'kim');
expect('commands run as the room user in their home', who.output === 'kim\n/home/kim\nhello\n1', who.output);

const check = await runner.asRoot('whoami; stat -c "%U %a" /home/kim/box/note.txt');
expect('checks run as root', check.output === 'root\nkim 644', check.output);

console0 = '';
emulator.serial0_send('touch typed.txt\n');
await new Promise((r) => setTimeout(r, 1000));
const typed = await runner.asRoot('ls /home/kim');
expect('typing in the console changes the machine', typed.output.includes('typed.txt'), typed.output);

const tools = await runner.asUser('for t in bash grep sed awk find less man nano tar gzip zip unzip tree ps pgrep kill sudo git file; do command -v $t > /dev/null || echo "missing $t"; done; git --version | cut -d" " -f1-2', 'kim');
expect('the guest has the tools rooms use', tools.output === 'git version', tools.output);

const failing = await runner.setup({ ...machine, setup: 'false\necho never' }).then(
  () => 'no error',
  (e: Error) => e.message,
);
expect('a failing setup line stops the setup', failing.includes('setup failed'), failing);

await runner.reset();
const fresh = await runner.asRoot('ls /home');
expect('a reset gives a fresh machine', fresh.output === 'guest', fresh.output);

const slow = await runner.asUser('sleep 30; echo done', 'guest');
expect('a runaway command is stopped', slow.exit === 124, `exit ${slow.exit}: ${slow.output}`);

console.log(`${failed ? `${failed} check(s) failed` : 'all good'} in ${((Date.now() - started) / 1000).toFixed(1)} s`);
await emulator.destroy();
process.exit(failed ? 1 : 0);
