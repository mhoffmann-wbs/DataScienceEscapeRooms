// Runs a command as a room's user on a fresh copy of the room's machine (v86 in Node) and prints what
// it printed: for trying things out while writing a shell room. Only hash-answer's runs count.
//
//   npm run vm:run -- <roomId> 'cd eelgrass && git log --oneline'
import { readFileSync } from 'node:fs';
import { manifestSchema } from '../../src/rooms/manifest.ts';
import { nodeShell } from '../../src/vm/nodeGuest.ts';

const [roomId, command] = process.argv.slice(2);
if (!roomId || !command) {
  console.error("usage: npm run vm:run -- <roomId> 'command'");
  process.exit(2);
}
const dir = `content/rooms/${roomId}`;
const { machine } = manifestSchema.parse(JSON.parse(readFileSync(`${dir}/manifest.json`, 'utf8')));
if (!machine) {
  console.error(`${roomId} has no machine`);
  process.exit(2);
}
const shell = await nodeShell();
if (!shell) {
  console.error('No guest in vendor/vm/. Run npm run vm:build, then npm run vm:state.');
  process.exit(1);
}
const out = await shell.run({ ...machine, setup: readFileSync(`${dir}/data/${machine.setup}`, 'utf8') }, command);
console.log(out.output);
console.log(`--- exit ${out.exit}`);
await shell.close();
process.exit(0);
