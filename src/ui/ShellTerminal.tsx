import { FitAddon } from '@xterm/addon-fit';
import { Terminal as XTerm } from '@xterm/xterm';
import '@xterm/xterm/css/xterm.css';
import { useEffect, useRef, useState } from 'react';
import { useTranslation } from 'react-i18next';
import type { RoomMachine } from '../vm/machine';

/** The terminal's scrollback and screen as plain text: rows that wrapped are joined, trailing blank lines dropped. */
function screenText(term: XTerm): string {
  const buffer = term.buffer.active;
  const lines: string[] = [];
  for (let i = 0; i < buffer.length; i++) {
    const line = buffer.getLine(i);
    const text = line?.translateToString(true) ?? '';
    if (line?.isWrapped && lines.length) lines[lines.length - 1] += text;
    else lines.push(text);
  }
  return lines.join('\n').trimEnd();
}

interface Props {
  machine: RoomMachine;
  label: string;
  /** Called (throttled by the caller) with the terminal's text whenever it changes, for the team's live view. */
  onText?: (text: string) => void;
}

/**
 * xterm.js wired to the room machine's console: a real bash session (ported from ../LE-010_prep's
 * Terminal). The machine outlives the dialog, so a new terminal first replays what was printed.
 *
 * For screen readers, xterm's screen-reader mode announces new output, Shift+Esc leaves the
 * terminal (Tab belongs to bash), and "Show terminal text" shows everything printed so far.
 */
export default function ShellTerminal({ machine, label, onText }: Props) {
  const { t } = useTranslation();
  const container = useRef<HTMLDivElement>(null);
  const mirrorButton = useRef<HTMLButtonElement>(null);
  const [mirror, setMirror] = useState<string | null>(null);
  // Read by the output handler, so the text updates only while it is shown.
  const mirrorOpen = useRef(false);
  const readMirror = useRef<() => void>(() => {});
  const onTextRef = useRef(onText);
  useEffect(() => {
    onTextRef.current = onText;
  }, [onText]);

  useEffect(() => {
    const term = new XTerm({
      cursorBlink: true,
      fontFamily: 'ui-monospace, SFMono-Regular, Menlo, Consolas, monospace',
      fontSize: 13,
      screenReaderMode: true,
      scrollback: 2000,
      theme: { background: '#0d1117', foreground: '#e6edf3', cursor: '#f5b800' },
    });
    const fit = new FitAddon();
    term.loadAddon(fit);
    term.open(container.current!);
    term.attachCustomKeyEventHandler((e) => {
      if (e.type === 'keydown' && e.key === 'Escape' && e.shiftKey) {
        mirrorButton.current?.focus();
        return false;
      }
      return true;
    });
    const fitNow = () => {
      fit.fit();
      machine.resize(term.cols, term.rows);
    };
    fitNow();
    const observer = new ResizeObserver(() => fitNow());
    observer.observe(container.current!);

    const written = () => {
      if (mirrorOpen.current) readMirror.current();
      onTextRef.current?.(screenText(term));
    };
    readMirror.current = () => setMirror(screenText(term));
    for (const chunk of machine.history()) term.write(chunk);
    term.write(new Uint8Array(), written);
    const offs = [
      machine.events.on('output', (bytes) => term.write(bytes, written)),
      machine.events.on('reset', () => term.reset()),
    ];
    const typing = term.onData((data) => machine.send(data));

    return () => {
      offs.forEach((off) => off());
      typing.dispose();
      observer.disconnect();
      readMirror.current = () => {};
      term.dispose();
    };
  }, [machine]);

  const toggleMirror = () => {
    mirrorOpen.current = !mirrorOpen.current;
    if (mirrorOpen.current) readMirror.current();
    else setMirror(null);
  };

  return (
    <div className="shell">
      <div ref={container} role="region" aria-label={label} className="shell-terminal" />
      <p className="shell-help muted">
        {t('shell.leave')}{' '}
        <button ref={mirrorButton} type="button" className="link" onClick={toggleMirror} aria-expanded={mirror !== null}>
          {mirror === null ? t('shell.showText') : t('shell.hideText')}
        </button>
      </p>
      {mirror !== null && (
        <pre tabIndex={0} aria-label={t('shell.textLabel')} className="output shell-mirror">
          {mirror || t('shell.noText')}
        </pre>
      )}
    </div>
  );
}
