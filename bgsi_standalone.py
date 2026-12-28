"""BGSI Standalone — Sober / Linux X11 macro and hatch tracker.

CAMERA CAPTURE
  Gamescope uses a temporal median of multiple frames to reduce tearing.
  Both modes compare lightly smoothed scenery with robust row-band scoring.
  Existing shared references remain compatible.

MACRO MODES
  Choose Hatch, Claim chests, Route only or Repeat route. The selected
  mode is remembered and works on Desktop and Gamescope. All modes use the
  selected saved route, map teleport and shared camera alignment.
  Hatch runs the egg tracker after the route. Claim chests and Route only
  finish after replaying the route once; all chest interactions must be
  recorded in that route. No hatch calibration, egg OCR, auto-hatch or
  post-route anti-AFK runs in these modes. Sober stays open on completion.
  Select Repeat route to run the chosen route continuously.
  Each pass opens the map, scrolls down in batches until the centre label
  reads The Overworld, clicks Teleport, waits for loading, then replays
  the saved route with the usual shared camera check. The initial recorded
  map/teleport prefix is replaced, not executed twice. The repeat setting is
  remembered; hatch mode is unchanged. Adjust repeat scrolling/settle delay
  under Settings → Routes. Stop or Pause/Resume with the usual controls.
  If the main island cannot be verified after bounded scroll attempts,
  the macro stops without guessing a destination.
  The tracker shows route status and completed passes instead of hatch stats.
  CLI: --macro-mode hatch|claim-chests|route-only|repeat-route (default: hatch).
  Older --repeat-route commands remain supported.

MANUAL HATCH PAUSE
  Pause retreats from the egg using Step back (default 0.5 seconds).
  Resume replays the saved route from the initial teleport, including
  the shared camera alignment, then recalibrates and starts R.

SETTINGS
  Open Settings at the top of the launcher. Search by label or variable
  name. Hover over ? for help. Save applies to subsequent runs across
  routes. Restart Gamescope after display changes. Custom control keys
  override the defaults shown in these instructions. Preferences are in
  ~/.config/bgsi-hatcher/settings.json. Discord credentials stay separate.

QUICK START
  python3 bgsi_standalone.py
      Opens the dark-themed startup GUI. Select Main desktop or Gamescope,
      then choose a macro mode and select, create or rename a saved route.
      The selections are remembered.
  Launch Sober and Start: launch Sober, join BGSI, replay the selected route,
      then perform the selected mode. Disabled when Sober is already open
      on either display; use Start Macro with an existing Sober instance.
  Start Macro: use an already-open Sober instance; join BGSI if necessary,
      replay the selected route, then perform the selected mode. Does not launch Sober
      when it is initially closed.
  Open Sober only: open the selected display for manual play or route setup.
      This does not join BGSI automatically or start tracking. The startup
      GUI stays open, with controls temporarily disabled until Sober is ready.

ENVIRONMENT
  Use the normal Linux desktop terminal (X11). If a .venv directory exists
  beside this script, its Python interpreter is selected automatically for
  both the GUI and command-line modes.
  Python dependencies: NumPy, Pillow, MSS and Tkinter. System tools include
  Flatpak (Sober), Xdotool, Tesseract, Xprop and Xwininfo. Gamescope mode also
  requires Gamescope and FFmpeg. Inter is the preferred GUI font.
  --desktop and --gamescope bypass the startup GUI, NOT the local .venv.
  --version prints the current macro version; --help lists public options.

DISPLAY MODES AND GAMESCOPE INPUT LOCK
  Desktop: keep Sober focused and maximised, on the configured monitor.
      Do not change the game window or interfere with automated inputs.
  Gamescope: use --gamescope or select Gamescope virtual display in the GUI.
      The macro captures Sober and sends inputs through the inner X11 display;
      the statistics window remains on the host desktop. Keep the outer
      Gamescope window mapped (do not minimise it or move it to a hidden
      workspace). Close any ordinary desktop Sober instance first.
      Default inner resolution: 1366x768; outer output: 900x506.
  In either display mode, an optional desktop cursor helper draws a
      click-through fallback arrow over an unfocused game client when any
      other window is focused. It does not forward clicks, change game focus
      or send inputs. Normal cursor rendering resumes outside the game or
      when the game gains focus. It requires host X11 Shape and XFixes.
  The optional X11 input-lock helper attaches a Lock input / Unlock input
      overlay near the outer Gamescope title bar. It is not a native XFWM4
      title-bar button and does not modify the window manager.
      Click the button or press Ctrl+Shift+F12 to toggle external input.
      The lock is intended to block physical mouse clicks and take focus away
      from Gamescope while the macro keeps sending inputs to the inner display.
      Cursor release and focus behaviour depend on the host window manager.
      Unlock before manual play or route recording. The shield is removed
      when the helper exits. The helper can remain available when the macro
      is stopped, while the Gamescope window is still open.

RECORDING AND SAVING ROUTES
  Desktop and Gamescope share saved routes. Select or create a route
  before recording. Default is available in both modes.
  Open BGSI manually and start from a consistent in-game/menu state. Record
  a route that uses the map to teleport to a fixed location, then travels
  to your egg or other recorded destination. Include chest-claim clicks/keys
  in chest routes. Keep your camera angles, movement speed and game UI consistent.
  Record route (or --record) gives a 10-second countdown:
    * Hold and release movement and other supported keys normally.
    * Press [ to capture the current mouse position and perform a left click.
    * Press ] to finish and save the recording (maximum 180 seconds).
  Live route playback opens the map with automatic mouse protection off.
  It waits 1 second, presses M, then waits 0.5 seconds. It restores protection
  and rechecks the green button before clicking. Manual Gamescope lock is separate. The first
  recorded click after an optional M sets the green-button search area.
  If no opening click exists, the search centres on the game. The startup
  action replaces the recorded map prefix in memory only. Missing or
  ambiguous buttons stop playback. Test route uses this same startup.
  Editor draft tests replay the original draft. M is retried up to twice
  if the central game view stays unchanged and no new button appears.
  Confirmed cancelled route clicks pause for Retry click (F8 in route tests).
  Retry returns the cursor to the target for 0.35 seconds and verifies it.
  If keys were held, Retry route replays from the start. Never retry a click
  whose delivery is uncertain. Stop with ] as usual.
  Mouse clicks use 1366x768 reference coordinates. Stationary replay clicks
  include an additional 5-second mouse-settle delay and idle clicks may add
  2 seconds of UI loading time. These are separate from recorded timings.
  Test route (or --test-route) replays the saved route, sending actual game
  inputs, without starting the hatch tracker. Begin from the same starting
  state as the recording; press ] to cancel. There is no mandatory Hatch
  button check at either end of a recorded route.

OPTIONAL CAMERA ALIGNMENT
  Select a recorded route. Teleport manually to its starting location, close
  the map and face the route. No manual pitch setting is needed. Save
  camera view measures both tilt limits and checks the midpoint from both
  directions before saving. The midpoint is horizontal if the limits are
  symmetric. Recalibrate after changing sensitivity or resolution. One
  shared reference applies to all Desktop and Gamescope routes. Focus the game within 10 seconds of
  pressing OK. Press ] to cancel calibration. A reduced scenery crop is stored
  locally in ~/.config/bgsi-hatcher/camera-view.json. The first run copies
  the most recently modified route with a valid view if none is shared yet.
  Editing or recording routes does not change this shared reference.
  On replay, after teleport and before the first WASD input, the macro tries
  adaptive Left/Right taps and checks the saved view twice. Resume retries
  alignment from a fresh frame after a failed match. The latest attempt
  writes scores and turn timings to ~/.config/bgsi-hatcher/camera-alignment.log.
  Save a fresh view to enable vertical calibration. Capture
  and every alignment attempt hold I for three seconds to zoom fully in.
  After capture and each alignment attempt, O zooms back out for
  CAMERA_ZOOM_OUT_SECONDS before movement or a retry pause. Both motion and angle comparisons ignore the
  central 40% and bottom eight rows of the saved scenery crop. On mismatch, correct the view while paused and
  press Resume. Standalone tests stop on mismatch. For calibrated routes,
  ordinary Resume restarts the teleport route to align at the same location.
  Without a shared view, routes skip alignment.

GRAPHICAL ROUTE EDITOR
  Edit route opens a maximised, normal window with title bar and standard
  window controls. The startup GUI stays open, with conflicting controls
  disabled until the editor closes. Open Sober only also keeps the launcher
  open; actions that record, replay or start tracking still hide it.
  Edit, add, delete, drag and resize key holds; add/edit mouse clicks;
  adjust gaps, total length or the kept time range; zoom or fit the timeline.
  Undo/redo, save, switch, create and rename routes are supported.
  Test draft temporarily minimises the editor and replays the unsaved draft
  after a countdown. It does not save it. Save route writes the recording and
  keeps a backup of the previous saved route when applicable.
  The startup GUI refreshes route information when the editor closes.

HATCH TRACKER AND RECOVERY
  Verifies the My Pets egg count using OCR, checks the actual E-key batch
  size (1-12 eggs), and calibrates the auto-hatch rate. Estimates between
  successful readings are reconciled at synchronisation.
  The tracker shows session eggs, eggs/second, active hatching time, batch
  size, Discord status and recoveries. The tracker stays above other windows
  in both display modes. It opens at 320x290. Drag the title to move it.
  Keep it clear of desktop clicks and OCR. In desktop mode, losing Sober
  focus automatically suspends live tracking/replay inputs and requires
  the tracker Resume button; merely refocusing Sober does not resume.
  Held macro keys are released and the macro restarts route/calibration
  after Resume. Interrupted OCR readings are cancelled and retried on a
  fresh capture after Resume. In-game auto-hatch may continue independently;
  the next scan reconciles the actual count.
  Gamescope continues in the background. Startup/recovery recognition
  retains its stricter focus/verification safety rules.
  During route playback (including tests) and hatching, a host X11 input
  shield covers the game client between inputs. Every scripted keyboard
  action suspends this automatic shield through the last key release,
  including overlapping movement, camera adjustments, zoom and hatch keys.
  Physical mouse input can reach the game during these intervals.
  The manual Gamescope lock is independent. An active X11 pointer grab follows the
  shield only while the pointer is over it. The cursor is never confined.
  The final 0.35 seconds before each recorded click repeatedly return the
  pointer to its target. Gamescope routes reposition the inner cursor only.
  Manual clicks, drags and scrolling there
  are blocked. Tracker controls and other windows remain available.
  Pause releases the shield after the current action. Resume reinstalls it
  before playback. Release held mouse buttons before starting or resuming.
  If X11 reports the pointer already grabbed, the shield stays mapped
  and the helper retries in the background. A tracker warning means mouse
  protection is reduced. Desktop route clicks require pointer ownership.
  The tracker reports camera errors by stage. Brief mouse-grab conflicts
  and transient window changes retry automatically before any route click.
  The separate Gamescope manual lock remains independent. This is a mouse
  guard, not a lock on game-driven camera changes or keyboard controls.
  Pause/Resume preserves session stats;
  Stop tracker or ] requests a clean stop. Use Ctrl+C in the terminal as
  a fallback. These are session statistics, not permanent lifetime totals.
  With automatic recovery enabled, a confirmed disconnect first attempts
  the visible Leave button. If Roblox returns to the launcher, it rejoins;
  otherwise it restarts Sober, rejoins BGSI and replays the selected route.
  If hatches remain unchanged, it can retry the route (default 3 attempts)
  before stopping. Account restrictions and unverified launcher/game screens
  require manual attention rather than blind clicks or repeated restarts.
  A recovery screenshot, when generated, stays local.

DISCORD AND SAVED DATA
  python3 bgsi_standalone.py --configure
      Enter a Discord webhook URL at the hidden prompt; leave blank to disable.
      The macro updates one session status message and sends separate
      recovery/error notifications. An optional DISCORD_ALERT_USER_ID
      may be set below to mention a user in alerts.
  Routes, backups, remembered launcher selections, recovery diagnostics and
  the webhook setting live under ~/.config/bgsi-hatcher/.
  Shared default route: route.json. Legacy routes are imported without overwriting.
  Named routes: routes/shared/. Original legacy files are retained.
  Keep this directory and the adjacent .venv when replacing the Python file.
  The input-control helper uses a separate lock from the macro session.

COMMAND-LINE EXAMPLES
  python3 bgsi_standalone.py --version
  python3 bgsi_standalone.py --setup-recovery
  python3 bgsi_standalone.py --desktop --record
  python3 bgsi_standalone.py --gamescope --route "My egg" --record
  python3 bgsi_standalone.py --gamescope --route "My egg" --edit-route
  python3 bgsi_standalone.py --gamescope --route "My egg" --test-route
  python3 bgsi_standalone.py --gamescope --open-sober
  python3 bgsi_standalone.py --gamescope --route "My egg" --launch-and-start
  python3 bgsi_standalone.py --gamescope --route "My egg" --start-macro
  python3 bgsi_standalone.py --desktop --at-egg
  python3 bgsi_standalone.py --configure
  python3 bgsi_standalone.py --demo
  --route selects an existing named route (or Default) for the chosen display.
  --at-egg bypasses automatic joining and route replay; manually position
      Sober at the egg before starting. It is a CLI-only start option.
  --demo uses simulated stats without live hatching.
  --test-home / --test-launcher scans the current launcher (no game inputs).
  --test-rejoin tests rejoining from an already-open Sober launcher.
  --test-recovery waits for a real disconnect; it does not cause a disconnect.
  --test-relaunch intentionally restarts Sober. Use only when ready to restart.
  Recovery and replay tests require a valid saved route for the selected mode.
"""
import os, sys
from pathlib import Path


def use_local_venv():
    """Select this project's existing virtual environment without shell activation."""
    script = Path(__file__).resolve()
    venv = script.parent / ".venv"
    python = venv / "bin" / "python"
    if not venv.exists():
        return  # Also supports installations using system-wide dependencies.
    if Path(sys.prefix).resolve() == venv.resolve():
        return  # Already using the correct environment.
    if not python.is_file() or not os.access(python, os.X_OK):
        raise SystemExit(f"The local environment is not usable: {python}. Repair .venv before running BGSI.")
    # Do not keep restarting if a damaged environment starts system Python.
    if Path(os.path.abspath(sys.executable)) == python:
        raise SystemExit(f"Python did not recognise the local environment: {venv}")
    env = os.environ.copy()
    env["VIRTUAL_ENV"] = str(venv)
    env["PATH"] = str(python.parent) + os.pathsep + env.get("PATH", os.defpath)
    env.pop("PYTHONHOME", None)
    print(f"Using local environment: {venv}", flush=True)
    try:
        os.execve(str(python), [str(python), str(script), *sys.argv[1:]], env)
    except OSError as exc:
        raise SystemExit(f"Could not start the local Python environment: {exc}") from None


# Run this before non-standard imports, including NumPy and Pillow.
if __name__ == "__main__":
    use_local_venv()

import argparse, csv, fcntl, getpass, io, json, math, re, subprocess, uuid
import tempfile, threading, time, tkinter as tk, urllib.request
from dataclasses import dataclass, replace
from collections import deque
try:
    import numpy as np
    from PIL import Image, ImageOps
except ModuleNotFoundError as exc:
    if __name__ != "__main__":
        raise
    raise SystemExit(
        f"Missing Python dependency: {exc.name}. Keep your existing .venv beside this script "
        "with the BGSI dependencies installed, or install the missing dependencies into your Python environment."
    ) from None

SCRIPT_VERSION = "launch-controls-63"
# A mode changes the action after route playback, not the route file format.
MACRO_MODES = {
    "hatch": ("Hatch", "Replay the route, then auto-hatch and track eggs."),
    "claim-chests": ("Claim chests", "Replay the recorded chest-claim actions, then stop."),
    "repeat-route": ("Repeat route", "Return to The Overworld before each pass until stopped."),
    "route-only": ("Route only", "Replay any recorded route once, then stop."),
}
MACRO_MODE = "hatch"
COUNTDOWN = 10  # route recording and test modes
AT_EGG_COUNTDOWN = 5
CALIBRATION = 30
SYNC = 300
EARLY_SYNC = 30
EARLY_SYNC_DURATION = 180
BACKWARD_TIME = 0.5
FORWARD_TIME = 0.5
HATCH_SETTLE_TIME = 5.0
MENU_WAIT = 5.0
MENU_CLOSE_WAIT = 2.0
MENU_RETRIES = 5
MENU_EXTRA_BACKWARD_TIME = 0.5
HATCH_REPOSITION_FORWARD = 0.5
HATCH_REPOSITION_STEP = 0.25
HATCH_REPOSITION_MAX_STEPS = 6  # bounded extra forward movements
HATCH_MOTION_SECONDS = 1.0
HATCH_MOTION_SETTLE = 0.3
HATCH_MOTION_PIXEL_DELTA = 35
HATCH_MOTION_FRACTION = 0.18  # fraction of central pixels that change substantially
KEY_HOLD = 0.2
CAMERA_ZOOM_OUT_SECONDS = 1.0  # O hold after each camera check
SINGLE_BATCH_WAIT = 5.0
DISCORD_UPDATE_SECONDS = 60
DISCORD_STAGE_UPDATE_SECONDS = 10  # coalesce short stage changes
DISCORD_ALERT_RETRY_SECONDS = 5.0
DISCORD_ALERT_USER_ID = ""  # optional Discord user ID to ping on alerts only
ANTI_AFK_INTERVAL = 30
ANTI_AFK_KEY = "Alt_L"
ANTI_AFK_HOLD = 0.1
EXIT_KEY = "bracketright"  # ] on Linux/X11
CAPTURE_KEY = "bracketleft"  # [ records a mouse position and clicks
# X11 key names. Both bracket keys are reserved for route controls.
ROUTE_MODIFIERS = ("Shift_L", "Shift_R", "Control_L", "Control_R", "Alt_L", "Alt_R", "ISO_Level3_Shift")
ROUTE_KEYS = (
    *tuple("abcdefghijklmnopqrstuvwxyz0123456789"),
    "space", "Tab", "Return", "Escape", "BackSpace", "Delete",
    "Up", "Down", "Left", "Right", "Home", "End", "Page_Up", "Page_Down",
    "minus", "equal", "comma", "period", "slash", "semicolon", "apostrophe", "backslash", "grave",
    *ROUTE_MODIFIERS,
    *tuple(f"F{i}" for i in range(1,13)),
)
ROUTE_POLL_SECONDS = 0.01
ROUTE_CLICK_SETTLE = 2.0  # extra UI loading time after a recorded click while not moving
ROUTE_MOUSE_PRECLICK_WAIT = 5.0  # seconds AFTER moving the cursor, BEFORE pressing left mouse
MONITOR = 1
POSITION = "+10+40"
MAX_BATCH = 12
AUTO_RECOVERY = True
AUTO_JOIN_ON_START = True  # automatically join and replay your route before hatching
SOBER_APP = "org.vinegarhq.Sober"
GAMESCOPE_MODE = False          # enabled with --gamescope
GAMESCOPE_WIDTH, GAMESCOPE_HEIGHT = 1366,768
GAMESCOPE_OUTPUT_WIDTH, GAMESCOPE_OUTPUT_HEIGHT = 900,506
HOST_DISPLAY = os.environ.get("DISPLAY","")
TARGET_DISPLAY = None
TARGET_WINDOW = None
HEALTH_CHECK_INTERVAL = 15
DISCONNECT_TEST_TIMEOUT = 180  # maximum seconds to wait for a real popup in --test-recovery
LAUNCH_TIMEOUT = 90
LOAD_TIMEOUT = 120
RECOVERY_ATTEMPTS = 3
RECOVERY_RETRY_WAIT = 15
ROUTE_RETRY_ATTEMPTS = 3  # consecutive replays after confirmed zero hatch count
ROUTE_RETRY_WAIT = 2.0  # let delayed inputs/UI settle before replay
ROUTE_RETRY_HUD_TIMEOUT = 15.0  # wait for normal in-game HUD before replay
LEAVE_WAIT = 20
LEAVE_CONFIDENCE = 60
LAUNCHER_POLL = 0.25
LAUNCHER_MOUSE_SETTLE = 0.12
LAUNCHER_CLICK_HOLD = 0.12
RECENT_RETRY_DELAY = 1.5
RECENT_CLICK_RETRIES = 3  # extra clicks, only if Recently Visited is still open
# A single OCR thread avoids expensive thread contention on these small UI crops.
RECOVERY_OCR_ENV = dict(os.environ)
RECOVERY_OCR_ENV.setdefault("OMP_THREAD_LIMIT","1")
CONFIG = Path.home() / ".config" / "bgsi-hatcher"
SECRET = CONFIG / "webhook"
URL = r"https://discord\.com/api/(?:v\d+/)?webhooks/\d+/[\w.-]+"
clock = time.monotonic
stop = threading.Event()
exit_requested = threading.Event()
overlay_running = threading.Event()

import queue
tracker_clicks = queue.SimpleQueue()
click_retry=threading.Event()
click_retry_label=""


class RouteClickCancelled(RuntimeError):
    """Only for confirmed pre-click cancellations."""



def clear_tracker_click(x,y):
    if GAMESCOPE_MODE or not overlay_running.is_set():
        return
    done=threading.Event()
    result=[]
    tracker_clicks.put((x,y,done,result))
    if not done.wait(2) or not result or not result[0]:
        raise RouteClickCancelled("Move tracker away from target")
    wait(0)

cleanup = threading.Event()
pause_requested = threading.Event()
paused = threading.Event()
pause_focus_requested = threading.Event()
focus_paused = threading.Event()
state = dict(status="Starting", stage="Starting", eggs=0, start=None, stamp=None,
             rate=None, discord="Off", end=None, active=False, hatch_time=0.0, estimated=False,
             estimate_verified=False, batch=0, recoveries=0, completed_routes=0, focus_pause_started=None)


def configure():
    url = getpass.getpass("Discord webhook (hidden, blank disables): ").strip()
    if not url:
        SECRET.unlink(missing_ok=True)
        print("Discord disabled")
        return
    if not re.fullmatch(URL, url):
        raise SystemExit("Invalid Discord URL. Previous setting unchanged.")
    with tempfile.NamedTemporaryFile("w", dir=CONFIG, delete=False) as f:
        f.write(url)
    os.replace(f.name, SECRET)
    print("Webhook saved")


def duration(t):
    if state["focus_pause_started"] is not None:
        t=min(t,state["focus_pause_started"])
    start = state["start"]
    n = int(state["hatch_time"] + (max(0,t-start) if state["active"] and start is not None else 0))
    return f"{n//3600:02}:{n//60%60:02}:{n%60:02}"


class Discord:
    """One edited status message plus separate, queued recovery notifications."""
    def __init__(self):
        self.url = SECRET.read_text().strip() if SECRET.exists() else ""
        self.message = None
        self.condition = threading.Condition()
        self.pending = None
        self.alerts = deque()
        self.closing = False
        self.abandon = False
        self.next_request = 0.0
        self.sender = None
        if self.url:
            if not re.fullmatch(URL, self.url):
                raise RuntimeError("Check saved webhook")
            state["discord"] = "Ready"
            self.sender = threading.Thread(target=self.send_loop,daemon=True)
            self.sender.start()

    def publish(self, eggs, rate, stamp, batch, estimated=False):
        if not self.url:
            return False
        # Only the broad stage is sent, never the detailed window/input status.
        text = (f"**BGSI session**\nEggs: {eggs:,}{' (estimated)' if estimated else ''}\nEggs/sec: {rate:.2f}"
                f"\nTime: {duration(stamp)}\nBatch: {batch}"
                f"\nRecoveries: {state['recoveries']}"
                f"\nStage: **{state['stage']}**"
                f"\nUpdated <t:{int(time.time())}:R>")
        with self.condition:
            if self.closing:
                return False
            self.pending = text  # coalesce stats; do not queue stale edits
            self.condition.notify()
        return True

    def alert(self, title, detail):
        if not self.url:
            return
        user_id=str(DISCORD_ALERT_USER_ID).strip()
        mention=user_id if re.fullmatch(r"\d{17,20}",user_id) else None
        text=(f"**{title}**\n{detail}\nRoute: {ROUTE_NAME}"
              f"\nDetected <t:{int(time.time())}:R>")
        if mention:
            text=f"<@{mention}> "+text
        with self.condition:
            if not self.closing:
                self.alerts.append((clock(),text,mention,0))
                self.condition.notify()

    def request(self,text,alert=False,mention=None):
        # Alerts always make a new message. Their response IDs must never
        # replace the ID of the session status message.
        path = "?wait=true" if alert or not self.message else "/messages/"+self.message
        method = "POST" if alert or not self.message else "PATCH"
        mentions = {"parse":[]}
        if alert and mention:
            mentions["users"]=[mention]
        body = json.dumps({"content":text,"allowed_mentions":mentions})
        req = urllib.request.Request(self.url+path,data=body.encode(),
            headers={"Content-Type":"application/json","User-Agent":"BGSI/1.0"},method=method)
        with urllib.request.urlopen(req,timeout=8) as response:
            if not alert:
                self.message=str(json.load(response)["id"])

    def send_loop(self):
        while True:
            with self.condition:
                while True:
                    if self.abandon:
                        return
                    now=clock()
                    if self.closing and not self.alerts and self.pending is None:
                        return
                    if now<self.next_request:
                        self.condition.wait(self.next_request-now)
                        continue
                    if self.alerts and self.alerts[0][0]<=now:
                        _,text,mention,attempt=self.alerts.popleft()
                        is_alert=True
                        break
                    if self.pending is not None:
                        text=self.pending
                        self.pending=None
                        mention=None
                        attempt=0
                        is_alert=False
                        break
                    delay=max(0.0,self.alerts[0][0]-now) if self.alerts else None
                    self.condition.wait(delay)
            old_message=self.message
            try:
                self.request(text,is_alert,mention)
                state["discord"]="Sent"
            except Exception as e:
                code=getattr(e,"code",None)
                transient=(code is None or code in (408,429) or (isinstance(code,int) and code>=500))
                try:
                    retry_after=float(e.headers.get("Retry-After",1)) if code==429 and getattr(e,"headers",None) else 1.0
                except (ValueError,TypeError):
                    retry_after=1.0
                with self.condition:
                    if code==429:
                        self.next_request=max(self.next_request,clock()+max(1.0,retry_after))
                    if is_alert and transient and not self.abandon:
                        # If the game disconnected because of an internet
                        # outage, retry the queued notification when online.
                        delay=max(retry_after if code==429 else 0,
                                  min(60.0,DISCORD_ALERT_RETRY_SECONDS*2**min(attempt,4)))
                        self.alerts.appendleft((clock()+delay,text,mention,attempt+1))
                    elif not is_alert and code==404 and old_message:
                        # The status message was deleted; recreate it, not an alert.
                        self.message=None
                        if self.pending is None:
                            self.pending=text
                    elif not is_alert and code==429 and self.pending is None:
                        self.pending=text
                    self.condition.notify_all()
                state["discord"]=str(code or "Offline")
                if is_alert and (not transient or attempt==0):
                    print("Discord alert "+("queued for retry" if transient else "failed")+
                          f" ({code or type(e).__name__})",flush=True)

    def close(self,timeout=9):
        if self.sender is None:
            return
        with self.condition:
            self.closing=True
            self.condition.notify_all()
        self.sender.join(timeout)
        if self.sender.is_alive():
            with self.condition:
                self.abandon=True
                self.condition.notify_all()

_ocr_context=threading.local()


def run_game_ocr(cmd,data,timeout,env=None):
    game=getattr(_ocr_context,"game",None)
    if game is None or GAMESCOPE_MODE or not overlay_running.is_set():
        return subprocess.run(cmd,input=data,capture_output=True,check=True,
                              timeout=timeout,env=env).stdout
    process=subprocess.Popen(cmd,stdin=subprocess.PIPE,stdout=subprocess.PIPE,
                             stderr=subprocess.PIPE,env=env)
    deadline=clock()+timeout
    pending=data
    try:
        while True:
            wait(0)
            if active_window()!=game.window:
                process.kill()
                process.communicate()
                # Require manual Resume even if focus has already returned
                # during the cancellation. The old image must not be reused.
                game.wait_for_desktop_focus()
                raise OCRFocusInterrupted()
            remaining=deadline-clock()
            if remaining<=0:
                raise subprocess.TimeoutExpired(cmd,timeout)
            try:
                out,err=process.communicate(input=pending,timeout=min(.12,remaining))
            except subprocess.TimeoutExpired:
                pending=None
                continue
            if active_window()!=game.window:
                game.wait_for_desktop_focus()
                raise OCRFocusInterrupted()
            if process.returncode:
                raise subprocess.CalledProcessError(process.returncode,cmd,out,err)
            return out
    finally:
        if process.poll() is None:
            process.kill()
            process.communicate()


def ocr(image, box, digits=False):
    x,y,r,b = box
    crop = image.crop((round(x*image.width/1366), round(y*image.height/768),
                       round(r*image.width/1366), round(b*image.height/768)))
    k = 5 if digits else 4
    crop = crop.resize((crop.width*k,crop.height*k), Image.Resampling.BICUBIC)
    mask = np.where(np.asarray(crop).min(axis=2)>175,0,255).astype("uint8")
    buf = io.BytesIO()
    Image.fromarray(mask).save(buf,format="PNG")
    cmd = ["tesseract","stdin","stdout","--psm","7"]
    if digits:
        cmd += ["-c","tessedit_char_whitelist=0123456789,"]
    return run_game_ocr(cmd,buf.getvalue(),6).decode().strip()


def visible(im):
    if GAMESCOPE_MODE:
        return gamescope_counter_box(im) is not None
    return "mypets" in re.sub("[^a-z]","",ocr(im,(672,145,879,203)).lower())


def number(im):
    box=gamescope_counter_box(im) if GAMESCOPE_MODE else (538,144,673,175)
    if box is None:
        return None
    s = ocr(im,box,True)
    if re.fullmatch(r"(?:0|[1-9]\d{0,2}(?:,\d{3})*)",s):
        return int(s.replace(",",""))


def wait(seconds):
    if cleanup.is_set():
        time.sleep(max(0,seconds))
        return
    if stop.wait(max(0,seconds)):
        raise InterruptedError


def display_number(name):
    return (name or "").split(".",1)[0]


def x_tree(display):
    if not display:
        return ""
    try:
        return subprocess.check_output(["xwininfo","-root","-tree"],
            env=dict(os.environ,DISPLAY=display),text=True,
            stderr=subprocess.DEVNULL,timeout=3)
    except (OSError,subprocess.SubprocessError):
        return ""


def sober_ids(tree):
    # Only match the real Flatpak class, never the outer gamescope window
    # whose *title* is also Sober.
    ids=[]
    for line in tree.splitlines():
        m=re.search(r'^\s*(0x[0-9a-fA-F]+)\s+.*"org\.vinegarhq\.Sober"',line)
        if m:
            ids.append(str(int(m.group(1),16)))
    return list(dict.fromkeys(ids))


def sober_is_running():
    """Read-only detection on the host and nested X11 displays."""
    # Detect the Flatpak even while its window is still opening or minimised.
    try:
        apps=subprocess.check_output(["flatpak","ps","--columns=application"],
                                    text=True,stderr=subprocess.DEVNULL,timeout=3)
        if SOBER_APP in apps.split():
            return True
    except (OSError,subprocess.SubprocessError):
        pass
    if sober_ids(x_tree(HOST_DISPLAY)):
        return True
    for socket in sorted(Path("/tmp/.X11-unix").glob("X*")):
        if not socket.name[1:].isdigit():
            continue
        display=":"+socket.name[1:]
        if display_number(display)==display_number(HOST_DISPLAY):
            continue
        tree=x_tree(display)
        if "steamcompmgr" in tree.lower() and sober_ids(tree):
            return True
    return False


def discover_gamescope():
    global TARGET_DISPLAY,TARGET_WINDOW
    found=[]
    for socket in sorted(Path("/tmp/.X11-unix").glob("X*")):
        if not socket.name[1:].isdigit():
            continue
        display=":"+socket.name[1:]
        if display_number(display)==display_number(HOST_DISPLAY):
            continue
        tree=x_tree(display)
        if "steamcompmgr" in tree.lower() and sober_ids(tree):
            found.append((display,sober_ids(tree)))
    if len(found)>1:
        raise RuntimeError("Multiple Gamescope Sober displays; close extra clients first")
    if not found:
        TARGET_DISPLAY=TARGET_WINDOW=None
        return []
    display,ids=found[0]
    if TARGET_DISPLAY!=display:
        print(f"Discovered Sober inside Gamescope display {display}",flush=True)
        TARGET_WINDOW=None
    TARGET_DISPLAY=display
    return ids


def game_env():
    if not GAMESCOPE_MODE:
        return os.environ.copy()
    if not TARGET_DISPLAY or display_number(TARGET_DISPLAY)==display_number(HOST_DISPLAY):
        raise RecoveryNeeded("No verified Gamescope display; refusing to send input to the desktop")
    return dict(os.environ,DISPLAY=TARGET_DISPLAY)


_input_keys=set()


def xdo(*args,**kwargs):
    """Keyboard input is serialized on the macro worker."""
    if not args or args[0] not in ("keydown","keyup","key"):
        return _send_xdo(*args,**kwargs)
    down=args[0]=="keydown" and "keyup" not in args
    up=args[0]=="keyup"
    proc=_camera_process
    if proc is not None and not _input_keys:
        if stop.is_set():
            unlock_camera()
        else:
            camera_command(["suspend",0,0],b"FREE")
            wait(MOUSE_UNLOCK_LEAD_SECONDS)
    failed=False
    if down:
        _input_keys.add(args[1])
    try:
        return _send_xdo(*args,**kwargs)
    except BaseException:
        failed=True
        if down:
            _input_keys.discard(args[1])
            try:
                _send_xdo("keyup",args[1],check=False,timeout=2)
            except Exception:
                pass
        raise
    finally:
        if up:
            _input_keys.difference_update(args[1:])
        if not _input_keys and proc is not None and proc is _camera_process:
            if stop.is_set() or failed:
                unlock_camera()
            else:
                camera_command(["resume",0,0],b"READY")


def _send_xdo(*args,**kwargs):
    try:
        return subprocess.run(["xdotool",*map(str,args)],env=game_env(),**kwargs)
    except subprocess.SubprocessError as e:
        if GAMESCOPE_MODE and (not TARGET_WINDOW or not window_present(TARGET_WINDOW)):
            raise RecoveryNeeded("Gamescope Sober window closed while sending input") from e
        raise


def window_geometry(window):
    raw=query("getwindowgeometry","--shell",window)
    fields=dict(line.split("=",1) for line in raw.splitlines() if "=" in line)
    return dict(left=int(fields.get("X",0)),top=int(fields.get("Y",0)),
                width=int(fields["WIDTH"]),height=int(fields["HEIGHT"]))


class GamescopeCapture:
    """Capture the inner Sober drawable, not the black Xwayland root."""
    def __init__(self):
        self.monitors=[None,dict(left=0,top=0,width=GAMESCOPE_WIDTH,
                                 height=GAMESCOPE_HEIGHT)]
    def __enter__(self):
        return self
    def __exit__(self,*args):
        pass
    def frame(self):
        window=focus()
        try:
            m=window_geometry(window)
        except (subprocess.SubprocessError,KeyError,ValueError) as e:
            raise RecoveryNeeded("Gamescope Sober window disappeared") from e
        width,height=m["width"],m["height"]
        if not 100<=width<=3840 or not 100<=height<=2160:
            raise RecoveryNeeded("Invalid Sober drawable size")
        env=game_env()
        cmd=["ffmpeg","-nostdin","-loglevel","error","-f","x11grab",
             "-draw_mouse","0","-framerate","15","-window_id",hex(int(window)),
             "-video_size",f"{width}x{height}","-i",TARGET_DISPLAY,
             "-frames:v","1","-pix_fmt","rgb24","-threads","1","-f","rawvideo","pipe:1"]
        try:
            result=subprocess.run(cmd,env=env,capture_output=True,timeout=8)
        except subprocess.TimeoutExpired as e:
            raise RecoveryNeeded("Gamescope window capture timed out") from e
        if result.returncode or len(result.stdout)!=width*height*3:
            detail=result.stderr.decode(errors="replace").strip()[-300:]
            raise RecoveryNeeded(f"Gamescope window capture failed: {detail}")
        self.monitors[MONITOR]=m
        return Image.frombytes("RGB",(width,height),result.stdout)


def capture_context():
    if GAMESCOPE_MODE:
        return GamescopeCapture()
    import mss
    return mss.MSS() if hasattr(mss,"MSS") else mss.mss()


def focus():
    if GAMESCOPE_MODE:
        # Gamescope may not publish _NET_ACTIVE_WINDOW and --onlyvisible
        # misses its redirected client. Use its verified drawable ID.
        window=active_window()
        if not window:
            window=choose_game_window()
            if window:
                activate_game_window(window)
        if not window:
            raise RecoveryNeeded("Sober not found inside Gamescope")
        return window
    window=query("getactivewindow")
    if not is_game_window(window):
        raise RuntimeError("Focus Sober or Roblox")
    return window


# ----- Recovery / recorded route (X11, no additional Python packages) -----
class RecoveryNeeded(RuntimeError):
    pass


class FocusRestartNeeded(RuntimeError):
    """Focus was lost with keys held: replay from the saved route."""


class OCRFocusInterrupted(RuntimeError):
    """Discard the old screenshot and retry the current OCR reading."""


class RouteRetryNeeded(RuntimeError):
    """Retry the selected route if hatching cannot be established reliably."""
    pass


class PetMenuOpenFailed(RuntimeError):
    """The five verified F-key opening attempts did not open My Pets."""
    pass


class Disconnected(RecoveryNeeded):
    def __init__(self,window,message="Disconnected from Roblox"):
        super().__init__(message)
        self.window=window


def query(*args):
    return subprocess.check_output(["xdotool", *map(str,args)], text=True,
                                   timeout=3, stderr=subprocess.DEVNULL,env=game_env()).strip()


def window_class(window):
    try:
        raw=subprocess.check_output(["xprop","-id",str(window),"WM_CLASS"],text=True,
                                    timeout=2,stderr=subprocess.DEVNULL,env=game_env())
        return raw.partition("=")[2].strip()
    except (OSError,subprocess.SubprocessError):
        return ""


def is_game_window(window):
    try:
        title=query("getwindowname",window).strip()
    except subprocess.SubprocessError:
        return False
    # The common Sober title is fast to recognise, including when recording.
    if title.lower() in ("sober","roblox"):
        return True
    cls=window_class(window)
    if re.search(r"(?i)\b(sober|roblox)\b",cls):
        return True
    # Do not mistake a browser/terminal with a Roblox-related title for Sober.
    if re.search(r"(?i)(terminal|konsole|alacritty|kitty|firefox|brave|chrom|browser)",cls):
        return False
    return bool(re.search(r"(?i)^(sober|roblox)(\b|$)|\s[-–—]\s*(sober|roblox)$",title))


def active_window():
    if GAMESCOPE_MODE:
        if TARGET_WINDOW and TARGET_DISPLAY and window_present(TARGET_WINDOW):
            return TARGET_WINDOW
        return None
    try:
        return query("getactivewindow")
    except subprocess.SubprocessError:
        return None


def managed_windows():
    # The window manager's client list is more reliable than a search for one
    # exact title. It also avoids duplicate child windows.
    for prop in ("_NET_CLIENT_LIST_STACKING","_NET_CLIENT_LIST"):
        try:
            raw=subprocess.check_output(["xprop","-root",prop],text=True,
                                        timeout=2,stderr=subprocess.DEVNULL,env=game_env())
            ids=re.findall(r"0x[0-9a-fA-F]+",raw)
            if ids:
                return [str(int(w,16)) for w in reversed(ids)]
        except (OSError,subprocess.SubprocessError):
            break
    return []


def game_windows():
    if GAMESCOPE_MODE:
        return discover_gamescope()
    candidates=[]
    active=active_window()
    if active:
        candidates.append(active)
    clients=managed_windows()
    candidates.extend(clients)
    if not clients:
        # Fallback for desktops without EWMH/xprop, including alternate titles.
        for flag in ("--name","--class","--classname"):
            try:
                candidates.extend(query("search","--onlyvisible",flag,
                                        "[Ss][Oo][Bb][Ee][Rr]|[Rr][Oo][Bb][Ll][Oo][Xx]").splitlines())
            except subprocess.SubprocessError:
                pass
    return [w for w in dict.fromkeys(candidates) if w and is_game_window(w)]


def window_present(window):
    try:
        query("getwindowgeometry",window)
        return not GAMESCOPE_MODE or "org.vinegarhq.Sober" in window_class(window)
    except (subprocess.SubprocessError,RecoveryNeeded):
        return False


def recovery_error(error,window=None):
    """Distinguish a lost game window from an ordinary/safety-related error."""
    if isinstance(error,InterruptedError) or stop.is_set():
        return None
    if isinstance(error,RecoveryNeeded):
        return error
    if window is not None and not window_present(window):
        return RecoveryNeeded(f"Sober window closed during {type(error).__name__}: {error}")
    return None


def verify_game_focus(window,message="Focus changed; stopped without restarting"):
    if not window_present(window):
        raise RecoveryNeeded("Sober window closed")
    try:
        if focus()!=window:
            raise RuntimeError(message)
    except (RuntimeError,subprocess.SubprocessError) as error:
        loss=recovery_error(error,window)
        if loss is not None and loss is not error:
            raise loss from error
        raise


def choose_game_window():
    windows=game_windows()
    if not windows:
        return None
    active=active_window()
    if active in windows:
        return active
    if len(windows)==1:
        return windows[0]
    # Prefer the main Sober window over small settings or startup dialogs.
    sizes=[]
    for w in windows:
        try:
            raw=query("getwindowgeometry","--shell",w)
            fields=dict(line.split("=",1) for line in raw.splitlines() if "=" in line)
            sizes.append((int(fields["WIDTH"])*int(fields["HEIGHT"]),w))
        except (subprocess.SubprocessError,KeyError,ValueError):
            continue
    sizes.sort(reverse=True)
    if sizes and (len(sizes)==1 or sizes[0][0]>sizes[1][0]):
        return sizes[0][1]
    raise RuntimeError("Multiple Sober windows; focus the main game window and try again")


def recovery_status(message):
    state.update(status=message)
    print(message,flush=True)


# ----- Optional host-side Gamescope input lock (X11 only) -----
# The shield is an InputOnly X11 window. It is invisible, consumes physical
# clicks over the outer Gamescope frame, and disappears automatically if this
# helper exits. It never changes the inner display, Sober or a WM property.
_gamescope_lock_process = None


def ensure_gamescope_input_control():
    global _gamescope_lock_process
    if not GAMESCOPE_MODE or not HOST_DISPLAY:
        return
    if _gamescope_lock_process is not None and _gamescope_lock_process.poll() is None:
        return
    try:
        _gamescope_lock_process = subprocess.Popen(
            [sys.executable, str(Path(__file__).resolve()), "--gamescope-input-control"],
            env=dict(os.environ, DISPLAY=HOST_DISPLAY), stdin=subprocess.DEVNULL,
            stdout=subprocess.DEVNULL, stderr=None, start_new_session=True, close_fds=True)
    except OSError as exc:
        print(f"Optional Gamescope input control unavailable: {exc}", flush=True)


def find_outer_gamescope():
    """Identify only the host Gamescope client belonging to Sober."""
    env = dict(os.environ, DISPLAY=HOST_DISPLAY)
    try:
        result = subprocess.check_output(["xprop", "-root", "_NET_CLIENT_LIST"],
                                         env=env, text=True, timeout=2, stderr=subprocess.DEVNULL)
    except (OSError, subprocess.SubprocessError):
        return None
    matches = []
    for raw_id in re.findall(r"0x[0-9a-fA-F]+", result):
        try:
            props = subprocess.check_output(
                ["xprop", "-id", raw_id, "WM_CLASS", "_NET_WM_PID", "_NET_WM_NAME", "WM_NAME"],
                env=env, text=True, timeout=1, stderr=subprocess.DEVNULL)
            cls = next((line for line in props.splitlines() if line.startswith("WM_CLASS")), "")
            pid = re.search(r"_NET_WM_PID[^=]*=\s*(\d+)", props)
            is_sober_process = False
            if pid:
                try:
                    parts = Path("/proc", pid[1], "cmdline").read_bytes().split(b"\0")
                    is_sober_process = bool(parts and b"gamescope" in os.path.basename(parts[0]).lower()
                                            and SOBER_APP.encode() in parts)
                except OSError:
                    pass
            name = "\n".join(line for line in props.splitlines()
                             if line.startswith(("_NET_WM_NAME", "WM_NAME")))
            # Some SDL builds omit a trustworthy PID. Only accept the fallback
            # for a Gamescope class with a Sober/Roblox title, not other games.
            named_sober = ("gamescope" in cls.lower() and
                           bool(re.search(r'(?i)\b(?:sober|roblox)\b', name)))
            if is_sober_process or named_sober:
                matches.append(int(raw_id, 16))
        except (OSError, subprocess.SubprocessError):
            continue
    return matches[0] if len(matches) == 1 else None


class HostInputShield:
    """Minimal Xlib wrapper, opened on the real desktop, never TARGET_DISPLAY."""
    def __init__(self):
        import ctypes as C
        import ctypes.util
        self.c = C
        self.x = C.CDLL(ctypes.util.find_library("X11") or "libX11.so.6")
        P, U, I, L = C.c_void_p, C.c_ulong, C.c_int, C.c_long

        class WindowChanges(C.Structure):
            _fields_ = [("x",I),("y",I),("width",I),("height",I),("border_width",I),
                        ("sibling",U),("stack_mode",I)]

        class WindowAttributes(C.Structure):
            _fields_ = [("x",I),("y",I),("width",I),("height",I),("border_width",I),
                        ("depth",I),("visual",P),("root",U),("class_",I),("bit_gravity",I),
                        ("win_gravity",I),("backing_store",I),("backing_planes",U),
                        ("backing_pixel",U),("save_under",I),("colormap",U),
                        ("map_installed",I),("map_state",I),("all_event_masks",L),
                        ("your_event_mask",L),("do_not_propagate_mask",L),
                        ("override_redirect",I),("screen",P)]

        class SetWindowAttributes(C.Structure):
            _fields_ = [("background_pixmap",U),("background_pixel",U),("border_pixmap",U),
                        ("border_pixel",U),("bit_gravity",I),("win_gravity",I),
                        ("backing_store",I),("backing_planes",U),("backing_pixel",U),
                        ("save_under",I),("event_mask",L),("do_not_propagate_mask",L),
                        ("override_redirect",I),("colormap",U),("cursor",U)]

        self.changes, self.attributes, self.set_attributes = WindowChanges, WindowAttributes, SetWindowAttributes
        def bind(name, result, *args):
            fn = getattr(self.x, name)
            fn.restype, fn.argtypes = result, args
        bind("XOpenDisplay", P, C.c_char_p)
        bind("XCloseDisplay", I, P)
        bind("XDefaultRootWindow", U, P)
        bind("XQueryTree", I, P,U,C.POINTER(U),C.POINTER(U),C.POINTER(C.POINTER(U)),C.POINTER(C.c_uint))
        bind("XFree", I, P)
        bind("XGetWindowAttributes", I,P,U,C.POINTER(WindowAttributes))
        bind("XTranslateCoordinates", I,P,U,U,I,I,C.POINTER(I),C.POINTER(I),C.POINTER(U))
        bind("XCreateWindow", U,P,U,I,I,C.c_uint,C.c_uint,C.c_uint,I,C.c_uint,P,U,C.POINTER(SetWindowAttributes))
        bind("XConfigureWindow", I,P,U,C.c_uint,C.POINTER(WindowChanges))
        bind("XMapWindow", I,P,U)
        bind("XUnmapWindow", I,P,U)
        bind("XDestroyWindow", I,P,U)
        bind("XCreateFontCursor", U,P,C.c_uint)
        bind("XFreeCursor", I,P,U)
        bind("XStoreName", I,P,U,C.c_char_p)
        bind("XGetInputFocus", I,P,C.POINTER(U),C.POINTER(I))
        bind("XSetInputFocus", I,P,U,I,U)
        bind("XQueryKeymap", I,P,C.POINTER(C.c_char))
        bind("XStringToKeysym", U,C.c_char_p)
        bind("XKeysymToKeycode", C.c_ubyte,P,U)
        bind("XSync", I,P,I)
        bind("XPending", I,P)
        bind("XNextEvent", I,P,P)
        # The game can disappear between any pair of X calls. Handle X errors
        # on our connection without terminating the helper (or Tk).
        handler_type = C.CFUNCTYPE(I,P,P)
        self._error_handler = handler_type(lambda _d,_e: 0)
        bind("XSetErrorHandler", P,handler_type)
        self.d = self.x.XOpenDisplay(HOST_DISPLAY.encode())
        if not self.d:
            raise RuntimeError("No host X11 display")
        self.x.XSetErrorHandler(self._error_handler)
        self.root = self.x.XDefaultRootWindow(self.d)
        self.shield = 0
        self.shield_cursor = 0
        self.mapped = False
        self.keycodes = [[self.x.XKeysymToKeycode(self.d,self.x.XStringToKeysym(k.encode()))
                          for k in group] for group in
                         (("Control_L","Control_R"),("Shift_L","Shift_R"),("F12",))]

    def frame(self, window):
        """Find the root-level WM frame containing an X11 client."""
        C = self.c
        if not window or window in (1,self.root):
            return None
        for _ in range(24):
            root, parent, children, count = C.c_ulong(),C.c_ulong(),C.POINTER(C.c_ulong)(),C.c_uint()
            ok = self.x.XQueryTree(self.d,window,C.byref(root),C.byref(parent),C.byref(children),C.byref(count))
            if children:
                self.x.XFree(children)
            if not ok or not parent.value:
                return None
            if parent.value == self.root:
                return window
            window = parent.value
        return None

    def rect(self, window):
        C = self.c
        a = self.attributes()
        if not self.x.XGetWindowAttributes(self.d,window,C.byref(a)) or a.map_state != 2:
            return None
        x,y,child = C.c_int(),C.c_int(),C.c_ulong()
        if not self.x.XTranslateCoordinates(self.d,window,self.root,0,0,
                                             C.byref(x),C.byref(y),C.byref(child)):
            return None
        b = a.border_width
        return (x.value-b,y.value-b,a.width+2*b,a.height+2*b)

    def focus(self):
        C = self.c
        window, revert = C.c_ulong(),C.c_int()
        self.x.XGetInputFocus(self.d,C.byref(window),C.byref(revert))
        return window.value

    def defocus_game(self, frame, previous_focus):
        if self.frame(self.focus()) != frame:
            return
        # A FocusOut releases SDL's normal pointer grab. Restore the previous
        # focused desktop window if it still exists, otherwise focus the root.
        old_frame = self.frame(previous_focus)
        target = previous_focus if old_frame and old_frame != frame and self.rect(previous_focus) else self.root
        self.x.XSetInputFocus(self.d,target,1,0)
        self.x.XSync(self.d,0)
        if self.frame(self.focus()) == frame:
            self.x.XSetInputFocus(self.d,self.root,1,0)
            self.x.XSync(self.d,0)

    def shortcut_down(self):
        buf = self.c.create_string_buffer(32)
        self.x.XQueryKeymap(self.d,buf)
        keys = buf.raw
        return all(any(k and keys[k//8] & (1 << (k%8)) for k in group)
                   for group in self.keycodes)

    def position(self, frame, rect, button_frame, locked):
        C = self.c
        # CWX | CWY | CWWidth | CWHeight | CWSibling | CWStackMode.
        # Keep the shield just above Gamescope, not globally always-on-top;
        # windows placed above Gamescope remain fully interactive.
        if locked:
            if not self.shield:
                attrs = self.set_attributes()
                attrs.override_redirect = 1
                attrs.event_mask = (1 << 2) | (1 << 3)  # ButtonPress/Release
                attrs.do_not_propagate_mask = attrs.event_mask
                self.shield_cursor=self.x.XCreateFontCursor(self.d,68)  # XC_left_ptr
                attrs.cursor=self.shield_cursor
                mask=(1<<9)|(1<<11)|(1<<12)
                if self.shield_cursor:
                    mask|=(1<<14)  # CWCursor: explicit visible host arrow
                self.shield = self.x.XCreateWindow(self.d,self.root,0,0,1,1,0,0,2,None,
                                                    mask,C.byref(attrs))
                if not self.shield:
                    raise RuntimeError("Could not create X11 input shield")
                self.x.XStoreName(self.d,self.shield,b"BGSI Gamescope input shield")
            x,y,w,h = rect
            # Map only after arranging the shield, to avoid intercepting a
            # different window during a resize.
            changes = self.changes(x,y,max(1,w),max(1,h),0,frame,0)
            self.x.XConfigureWindow(self.d,self.shield,0x6f,C.byref(changes))
            if not self.mapped:
                self.x.XMapWindow(self.d,self.shield)
                self.x.XSync(self.d,0)
                attrs = self.attributes()
                if not self.x.XGetWindowAttributes(self.d,self.shield,C.byref(attrs)) or attrs.class_ != 2 or attrs.map_state != 2:
                    raise RuntimeError("X11 did not map the input shield; input remains unlocked")
                self.mapped = True
            sibling = self.shield
        else:
            self.hide()
            sibling = frame
        if button_frame and button_frame != sibling:
            changes = self.changes(0,0,0,0,0,sibling,0)
            self.x.XConfigureWindow(self.d,button_frame,0x60,C.byref(changes))
        self.x.XSync(self.d,0)
        event = (C.c_long*24)()
        while self.x.XPending(self.d):
            self.x.XNextEvent(self.d,C.byref(event))

    def hide(self):
        if self.shield and self.mapped:
            self.x.XUnmapWindow(self.d,self.shield)
            self.x.XSync(self.d,0)
            self.mapped = False

    def close(self):
        if self.shield:
            self.x.XDestroyWindow(self.d,self.shield)
        if self.shield_cursor:
            self.x.XFreeCursor(self.d,self.shield_cursor)
        self.x.XCloseDisplay(self.d)


def gamescope_input_control():
    """Detached UI: remains usable if Open Sober only returns to the launcher."""
    import signal
    # One helper per host display, independent of the macro's running.lock.
    suffix = re.sub(r"[^a-zA-Z0-9_.-]", "_", HOST_DISPLAY)
    with (CONFIG/f"input-control-{suffix}.lock").open("a") as singleton:
        try:
            fcntl.flock(singleton,fcntl.LOCK_EX|fcntl.LOCK_NB)
        except BlockingIOError:
            return
        root = tk.Tk(screenName=HOST_DISPLAY)
        root.withdraw()
        host = None
        try:
            host = HostInputShield()
            root.overrideredirect(True)
            root.configure(bg="#10141b")
            button = tk.Label(root,text="Lock input",font=("Inter",9,"bold"),bg="#293342",
                              fg="#e9edf4",padx=9,pady=3,cursor="hand2",takefocus=0)
            button.pack(fill="both",expand=True)
            target = None
            frame = None
            locked = False
            previous_focus = 0
            visible = False
            last_geometry = None
            last_scan = 0.0
            missing_since = clock()
            shortcut_was_down = host.shortcut_down()

            def appearance():
                button.configure(text="Unlock input" if locked else "Lock input",
                                 bg="#2dd4bf" if locked else "#293342",
                                 fg="#092a29" if locked else "#e9edf4")

            def toggle(_event=None):
                nonlocal locked
                if not target or not frame or not host.rect(frame):
                    return
                locked = not locked
                if locked:
                    host.defocus_game(frame,previous_focus)
                else:
                    host.hide()
                appearance()

            def hide():
                nonlocal visible,last_geometry
                host.hide()
                if visible:
                    root.withdraw()
                    visible = False
                last_geometry = None

            def tick():
                nonlocal target,frame,previous_focus,visible,last_geometry,last_scan,missing_since,shortcut_was_down
                try:
                    now = clock()
                    if target is not None and not host.frame(target):
                        target,frame = None,None
                        missing_since = now
                        hide()
                    if target is None and now-last_scan >= 1.0:
                        last_scan = now
                        target = find_outer_gamescope()
                    if target is None:
                        hide()
                        # Keep the lock preference briefly across recovery.
                        if now-missing_since > 120:
                            root.destroy()
                            return
                    else:
                        frame = host.frame(target)
                        rect = host.rect(frame) if frame else None
                        client = host.rect(target)
                        current_focus = host.focus()
                        focus_frame = host.frame(current_focus)
                        if focus_frame and focus_frame != frame and focus_frame != host.frame(root.winfo_id()):
                            previous_focus = current_focus
                        down = host.shortcut_down()
                        if down and not shortcut_was_down and rect and client:
                            toggle()
                        shortcut_was_down = down
                        if not rect or not client:
                            hide()  # iconified, unmapped or on another workspace
                        else:
                            x,y,w,h = rect
                            title_height = client[1]-y
                            root.update_idletasks()
                            bw = max(94,button.winfo_reqwidth())
                            bh = max(24,button.winfo_reqheight())
                            # Prefer the right-hand title-bar area, clear of
                            # the standard minimise/maximise/close buttons.
                            bx = max(x+4,x+w-bw-115)
                            by = y+max(0,(title_height-bh)//2)
                            geometry = (bx,by,bw,bh)
                            if geometry != last_geometry:
                                root.geometry(f"{bw}x{bh}{bx:+d}{by:+d}")
                                last_geometry = geometry
                            if not visible:
                                root.deiconify()
                                visible = True
                            root.update_idletasks()
                            if locked:
                                host.defocus_game(frame,previous_focus)
                            host.position(frame,rect,host.frame(root.winfo_id()),locked)
                    root.after(80,tick)
                except (OSError,RuntimeError,tk.TclError) as exc:
                    print(f"Gamescope input control stopped: {exc}",file=sys.stderr,flush=True)
                    root.destroy()

            button.bind("<ButtonRelease-1>",toggle)
            button.bind("<Enter>",lambda e: button.configure(bg="#66dac8" if locked else "#354357"))
            button.bind("<Leave>",lambda e: appearance())
            root.protocol("WM_DELETE_WINDOW",root.destroy)
            signal.signal(signal.SIGTERM,lambda *_: root.after(0,root.destroy))
            print("Gamescope input control: click the title-bar button or press Ctrl+Shift+F12.",flush=True)
            root.after(0,tick)
            root.mainloop()
        finally:
            if host is not None:
                host.close()
            try:
                root.destroy()
            except tk.TclError:
                pass


# ----- Session-only physical camera input guard -----
def camera_guard_helper(gamescope):
    """Run on a separate X connection. Parent pipe EOF removes the shield."""
    import select
    host=HostInputShield()
    C,x,d=host.c,host.x,host.d
    U,I,P=C.c_ulong,C.c_int,C.c_void_p
    x.XQueryPointer.argtypes=[P,U,C.POINTER(U),C.POINTER(U),C.POINTER(I),
                              C.POINTER(I),C.POINTER(I),C.POINTER(I),C.POINTER(C.c_uint)]
    x.XGrabServer.argtypes=x.XUngrabServer.argtypes=[P]
    x.XGrabPointer.argtypes=[P,U,I,C.c_uint,I,I,U,U,U]
    x.XUngrabPointer.argtypes=[P,U]
    x.XWarpPointer.argtypes=[P,U,U,I,I,C.c_uint,C.c_uint,I,I]
    grabbed=False
    retry_at=0.
    limited=False
    marker=CONFIG/f"camera-busy-{os.getpid()}"
    marker.unlink(missing_ok=True)
    def set_limited(value):
        nonlocal limited
        if limited==value:
            return
        if value:
            marker.touch(mode=0o600)
        else:
            marker.unlink(missing_ok=True)
        limited=value
    def protect():
        nonlocal grabbed,retry_at
        if suspended:
            return
        child,_,_,mask=pointer()
        if child!=host.shield:
            if grabbed and not mask & 0x700:
                x.XUngrabPointer(d,0)
                x.XSync(d,0)
                grabbed=False
            return
        if grabbed or clock()<retry_at:
            return
        code=x.XGrabPointer(d,host.shield,0,4|8|64,1,1,0,host.shield_cursor,0)
        if code==0:
            grabbed=True
            set_limited(False)
        elif code==1:
            # AlreadyGrabbed: do not stall keyboard commands or force a
            # focus change. Keep the mapped shield and retry on later ticks.
            set_limited(True)
            retry_at=clock()+.15
        else:
            reason={2:"Invalid grab time",3:"Shield not visible",4:"Pointer frozen"}
            raise RuntimeError(reason.get(code,f"X11 error {code}"))
    def warp(px,py):
        if host.frame(host.focus())!=frame:
            raise RuntimeError("Sober lost focus before the route click")
        left,top,width,height=rect
        if not (left<=px<left+width and top<=py<top+height):
            raise RuntimeError("Recorded click is outside Sober")
        x.XWarpPointer(d,0,host.root,0,0,0,0,px,py)
        x.XSync(d,0)
    def pointer():
        root,child=U(),U()
        px,py,a,b,mask=I(),I(),I(),I(),C.c_uint()
        if not x.XQueryPointer(d,host.root,*map(C.byref,(root,child,px,py,a,b,mask))):
            raise RuntimeError("Could not verify game pointer")
        return child.value,px.value,py.value,mask.value
    try:
        raw=sys.stdin.buffer.readline()
        if not raw:
            return
        target=json.loads(raw)
        if gamescope:
            target=find_outer_gamescope()
            if not target:
                time.sleep(.25)
                target=find_outer_gamescope()
        else:
            test=C.CDLL("libXtst.so.6")
            test.XTestFakeButtonEvent.argtypes=[P,C.c_uint,I,U]
        if not target:
            raise RuntimeError("Cannot identify game window for camera lock")
        deadline=clock()+2
        while pointer()[3] & 0x700:
            if clock()>=deadline:
                raise RuntimeError("Release mouse buttons and retry")
            time.sleep(.05)
        first=True
        suspended=False
        while True:
            frame=host.frame(target)
            rect=host.rect(target)
            if not frame or not rect:
                for _ in range(12):
                    time.sleep(.05)
                    frame,rect=host.frame(target),host.rect(target)
                    if frame and rect:
                        break
                else:
                    raise RuntimeError("Restore the game window and retry")
            if not suspended:
                if gamescope:
                    host.defocus_game(frame,0)
                host.position(frame,rect,None,True)
                if host.rect(host.shield)!=rect:
                    time.sleep(.05)
                    rect=host.rect(target)
                    if not rect:
                        raise RuntimeError("Game disappeared while sizing shield")
                    host.position(frame,rect,None,True)
                    if host.rect(host.shield)!=rect:
                        raise RuntimeError("Shield does not cover game window")
                protect()
                if first:
                    child,mx,my,mask=pointer()
                    if child==frame and rect[0]<=mx<rect[0]+rect[2] and rect[1]<=my<rect[1]+rect[3]:
                        raise RuntimeError("Camera shield is behind the game")
                    print("READY",flush=True)
                    first=False
            if not select.select([sys.stdin],[],[],.016)[0]:
                continue
            line=sys.stdin.buffer.readline()
            if not line:
                return
            action,px,py=json.loads(line)
            if action=="suspend":
                suspended=True
                retry_at=0.
                set_limited(False)
                x.XUngrabPointer(d,0)
                grabbed=False
                host.hide()
                x.XSync(d,0)
                print("FREE",flush=True)
                continue
            if action=="resume":
                suspended=False
                first=True
                continue
            if gamescope:
                raise RuntimeError("Unexpected host click in Gamescope")
            if action=="move":
                warp(px,py)
                protect()
                print("MOVED",flush=True)
                continue
            if action!="click":
                raise RuntimeError("Unexpected camera command")
            # Finish all slow work before this short X11 transaction. Verify
            # both the shield and the actual underlying client at click time.
            warp(px,py)
            protect()
            deadline=clock()+2.
            while not suspended and not grabbed:
                if clock()>=deadline:
                    raise RuntimeError("Pointer busy. Route click cancelled.")
                time.sleep(.05)
                warp(px,py)
                protect()
            x.XGrabServer(d)
            try:
                warp(px,py)
                child,mx,my,mask=pointer()
                if child!=(frame if suspended else host.shield) or (mx,my)!=(px,py) or mask & 0x700:
                    raise RuntimeError("Route click obstructed or mouse button held")
                x.XUngrabPointer(d,0)
                grabbed=False
                x.XUnmapWindow(d,host.shield)
                try:
                    child,mx,my,mask=pointer()
                    if child!=frame or (mx,my)!=(px,py) or mask & 0x700:
                        raise RuntimeError("Route click would miss Sober")
                    test.XTestFakeButtonEvent(d,1,1,0)
                    test.XTestFakeButtonEvent(d,1,0,0)
                finally:
                    if not suspended:
                        x.XMapWindow(d,host.shield)
                    x.XSync(d,0)
            finally:
                x.XUngrabServer(d)
                x.XSync(d,0)
            # Let the game process the synthetic release before retrying
            # pointer ownership. Never replay a click to recover a grab.
            try:
                protect()
            except RuntimeError as exc:
                raise RuntimeError(f"Click sent once. Re-lock failed — {exc}") from exc
            print("CLICKED",flush=True)
    finally:
        host.close()
        marker.unlink(missing_ok=True)


_camera_process=None
_camera_window=None


def unlock_camera():
    global _camera_process,_camera_window
    proc=_camera_process
    _camera_process=_camera_window=None
    if proc is not None:
        proc.stdin.close()
        try:
            proc.wait(timeout=.5)
        except subprocess.TimeoutExpired:
            proc.kill()
            proc.wait()
        proc.stdout.close()
        (CONFIG/f"camera-busy-{proc.pid}").unlink(missing_ok=True)


def camera_failure(proc,stage,line=b""):
    import select
    if not line and proc is not None and not proc.stdout.closed:
        if select.select([proc.stdout],[],[],.15)[0]:
            line=proc.stdout.readline().strip()
    reason=line.decode(errors="replace").removeprefix("ERROR ").strip()
    if not reason:
        code=proc.poll() if proc is not None else None
        reason=f"Helper exited ({code})" if code is not None else "No helper response"
    unlock_camera()
    if stage=="click" and reason in ("Pointer busy. Route click cancelled.",
            "Route click obstructed or mouse button held","Route click would miss Sober"):
        raise RouteClickCancelled(reason)
    raise RuntimeError(f"Camera {stage} — {reason}")


def camera_command(value,expected):
    import select
    proc=_camera_process
    stage={b"FREE":"release",b"READY":"setup",b"MOVED":"position",b"CLICKED":"click"}[expected]
    if proc is None or proc.poll() is not None:
        camera_failure(proc,stage)
    try:
        proc.stdin.write(json.dumps(value).encode()+b"\n")
        proc.stdin.flush()
        deadline=clock()+(15 if expected==b"READY" else 4)
        while clock()<deadline:
            wait(0)
            if not select.select([proc.stdout],[],[],.1)[0]:
                continue
            line=proc.stdout.readline().strip()
            if line==expected:
                return
            if not line or line.startswith(b"ERROR "):
                camera_failure(proc,stage,line)
            # Ignore informational startup output from the .venv bootstrap.
    except InterruptedError:
        raise
    except OSError:
        camera_failure(proc,stage)
    camera_failure(proc,stage,b"Helper timed out")


def lock_camera(game):
    global _camera_process,_camera_window
    wait(0)
    if _camera_process is not None and _camera_window==game.window:
        if _camera_process.poll() is None:
            return
        camera_failure(_camera_process,"restart")
    unlock_camera()
    _camera_process=subprocess.Popen(
        [sys.executable,str(Path(__file__).resolve()),"--camera-guard",
         *(["--gamescope"] if GAMESCOPE_MODE else [])],
        env=dict(os.environ,DISPLAY=HOST_DISPLAY),stdin=subprocess.PIPE,
        stdout=subprocess.PIPE,bufsize=0,close_fds=True)
    _camera_window=game.window
    camera_command(int(game.window),b"READY")
    if _input_keys:
        camera_command(["suspend",0,0],b"FREE")
    wait(0)


# ----- Inactive-game cursor fallback (desktop AND Gamescope) -----
# Some clients hide the X11 cursor even when another host window has focus.
# Draw a tiny click-through cursor on the HOST display only while the pointer
# is over an unfocused, verified game client. No game input, focus changes or
# modifications of the game's own cursor are needed.
_host_cursor_process = None


def ensure_host_cursor_control():
    global _host_cursor_process
    if not HOST_DISPLAY:
        return
    if _host_cursor_process is not None and _host_cursor_process.poll() is None:
        return
    try:
        _host_cursor_process=subprocess.Popen(
            [sys.executable,str(Path(__file__).resolve()),"--host-cursor-control"],
            env=dict(os.environ,DISPLAY=HOST_DISPLAY),stdin=subprocess.DEVNULL,
            stdout=subprocess.DEVNULL,stderr=None,start_new_session=True,close_fds=True)
    except OSError as exc:
        print(f"Optional desktop cursor control unavailable: {exc}",flush=True)


def host_game_clients():
    """Only verified Sober clients and its outer Gamescope window."""
    result=set(map(int,sober_ids(x_tree(HOST_DISPLAY))))
    outer=find_outer_gamescope()
    if outer:
        result.add(outer)
    return result


def cursor_target(pointer,focus_frame,game_rects,overlay_window=0,shield_frame=None):
    """True only over the content of an unfocused, visible game window."""
    if pointer is None:
        return False
    x,y,child=pointer
    for frame,(left,top,width,height) in game_rects.items():
        if frame==focus_frame:
            continue
        if child!=frame and not (overlay_window and child==overlay_window) and shield_frame!=frame:
            continue
        if left<=x<left+width and top<=y<top+height:
            return True
    return False


class HostCursorFallback:
    """A shaped, input-transparent arrow; native cursor hide is balanced."""
    def __init__(self, host):
        import ctypes.util
        from PIL import ImageDraw
        self.host=host
        C=host.c
        self.c=C
        self.x=host.x
        self.d=host.d
        P,U,I=C.c_void_p,C.c_ulong,C.c_int
        self.shape=C.CDLL(ctypes.util.find_library("Xext") or "libXext.so.6")
        self.fixes=C.CDLL(ctypes.util.find_library("Xfixes") or "libXfixes.so.3")
        self.window=0
        self.gc=None
        self.visible=False
        self.native_hidden=False

        class XRectangle(C.Structure):
            _fields_=[("x",C.c_short),("y",C.c_short),
                      ("width",C.c_ushort),("height",C.c_ushort)]
        self.rectangle=XRectangle
        def bind(lib,name,result,*args):
            fn=getattr(lib,name)
            fn.restype,fn.argtypes=result,args
        bind(self.shape,"XShapeQueryVersion",I,P,C.POINTER(I),C.POINTER(I))
        bind(self.shape,"XShapeCombineRectangles",None,P,U,I,I,I,C.POINTER(XRectangle),I,I,I)
        bind(self.shape,"XShapeGetRectangles",C.POINTER(XRectangle),P,U,I,C.POINTER(I),C.POINTER(I))
        bind(self.fixes,"XFixesQueryVersion",I,P,C.POINTER(I),C.POINTER(I))
        bind(self.fixes,"XFixesHideCursor",None,P,U)
        bind(self.fixes,"XFixesShowCursor",None,P,U)
        bind(self.x,"XQueryPointer",I,P,U,C.POINTER(U),C.POINTER(U),C.POINTER(I),
             C.POINTER(I),C.POINTER(I),C.POINTER(I),C.POINTER(C.c_uint))
        bind(self.x,"XDefaultScreen",I,P)
        bind(self.x,"XBlackPixel",U,P,I)
        bind(self.x,"XWhitePixel",U,P,I)
        bind(self.x,"XCreateGC",P,P,U,U,P)
        bind(self.x,"XFreeGC",I,P,P)
        bind(self.x,"XSetForeground",I,P,P,U)
        bind(self.x,"XFillRectangles",I,P,U,P,C.POINTER(XRectangle),I)
        bind(self.x,"XMoveWindow",I,P,U,I,I)
        bind(self.x,"XMapRaised",I,P,U)
        bind(self.x,"XRaiseWindow",I,P,U)
        bind(self.x,"XFetchName",I,P,U,C.POINTER(P))
        a,b=I(1),I(1)
        if not self.shape.XShapeQueryVersion(self.d,C.byref(a),C.byref(b)) or (a.value,b.value)<(1,1):
            raise RuntimeError("X11 input shaping is unavailable")
        a,b=I(5),I(0)
        if not self.fixes.XFixesQueryVersion(self.d,C.byref(a),C.byref(b)) or a.value<4:
            raise RuntimeError("XFixes cursor visibility support is unavailable")
        # Standard high-contrast pointer, rendered as horizontal pixel runs.
        # Only these pixels are visible; the entire input region is empty.
        self.width,self.height=17,24
        cursor=Image.new("RGBA",(self.width,self.height),(0,0,0,0))
        draw=ImageDraw.Draw(cursor)
        draw.polygon([(0,0),(0,18),(5,13),(9,22),(12,21),(8,12),(15,12)],
                     fill=(0,0,0,255))
        draw.polygon([(1,2),(1,15),(5,11),(10,20),(10,19),(6,11),(12,11)],
                     fill=(255,255,255,255))
        def runs(predicate):
            rects=[]
            for y in range(self.height):
                start=None
                for x in range(self.width+1):
                    include=x<self.width and predicate(cursor.getpixel((x,y)))
                    if include and start is None:
                        start=x
                    elif not include and start is not None:
                        rects.append(XRectangle(start,y,x-start,1))
                        start=None
            return (XRectangle*len(rects))(*rects)
        outline=runs(lambda px:px[3]>0)
        self.black_runs=runs(lambda px:px[3]>0 and px[0]==0)
        self.white_runs=runs(lambda px:px[3]>0 and px[0]>0)
        screen=self.x.XDefaultScreen(self.d)
        self.black=self.x.XBlackPixel(self.d,screen)
        self.white=self.x.XWhitePixel(self.d,screen)
        attrs=host.set_attributes()
        attrs.override_redirect=1
        attrs.background_pixel=self.black
        try:
            self.window=self.x.XCreateWindow(self.d,host.root,0,0,self.width,self.height,
                        0,0,1,None,(1<<1)|(1<<9),C.byref(attrs))
            if not self.window:
                raise RuntimeError("Could not create fallback cursor window")
            # ShapeBounding=0; ShapeInput=2; ShapeSet=0; Unsorted=0.
            self.shape.XShapeCombineRectangles(self.d,self.window,0,0,0,outline,len(outline),0,0)
            self.shape.XShapeCombineRectangles(self.d,self.window,2,0,0,None,0,0,0)
            self.x.XSync(self.d,0)
            count,ordering=I(-1),I()
            rectangles=self.shape.XShapeGetRectangles(self.d,self.window,2,C.byref(count),C.byref(ordering))
            if rectangles:
                self.x.XFree(rectangles)
            if count.value!=0:
                raise RuntimeError("Could not make fallback cursor click-through")
            self.gc=self.x.XCreateGC(self.d,self.window,0,None)
            if not self.gc:
                raise RuntimeError("Could not draw fallback cursor")
        except Exception:
            self.close()
            raise

    def pointer(self):
        C=self.c
        root,child=C.c_ulong(),C.c_ulong()
        x,y,wx,wy=C.c_int(),C.c_int(),C.c_int(),C.c_int()
        mask=C.c_uint()
        if not self.x.XQueryPointer(self.d,self.host.root,C.byref(root),C.byref(child),
                    C.byref(x),C.byref(y),C.byref(wx),C.byref(wy),C.byref(mask)):
            return None
        return x.value,y.value,child.value

    def shield_frame(self, child, game_frames):
        """Recognise the manual input lock without changing its behaviour."""
        if not child or child in game_frames:
            return None
        C=self.c
        attrs=self.host.attributes()
        if not self.x.XGetWindowAttributes(self.d,child,C.byref(attrs)) or attrs.class_!=2:
            return None
        rect=self.host.rect(child)
        if not rect:
            return None
        # The Gamescope shield is an InputOnly root sibling, the exact size
        # of its game frame. Older helpers have no identifying window name.
        name=C.c_void_p()
        named=False
        if self.x.XFetchName(self.d,child,C.byref(name)) and name.value:
            named=C.string_at(name.value)==b"BGSI Gamescope input shield"
            self.x.XFree(name)
        for frame in game_frames:
            if rect==self.host.rect(frame) and (named or attrs.override_redirect):
                return frame
        return None

    def show(self,x,y):
        self.x.XMoveWindow(self.d,self.window,x,y)
        if not self.visible:
            self.x.XMapRaised(self.d,self.window)
            self.visible=True
            # Take exactly one host-side hide reference so a visible native
            # arrow and the fallback never appear simultaneously. Closing
            # this X connection also releases our own hide reference.
            self.fixes.XFixesHideCursor(self.d,self.host.root)
            self.native_hidden=True
        else:
            self.x.XRaiseWindow(self.d,self.window)
        for pixel,rects in ((self.black,self.black_runs),(self.white,self.white_runs)):
            self.x.XSetForeground(self.d,self.gc,pixel)
            self.x.XFillRectangles(self.d,self.window,self.gc,rects,len(rects))
        self.x.XSync(self.d,0)

    def hide(self):
        if not self.native_hidden and not self.visible:
            return
        if self.native_hidden:
            self.fixes.XFixesShowCursor(self.d,self.host.root)
            self.native_hidden=False
        if self.visible:
            self.x.XUnmapWindow(self.d,self.window)
            self.visible=False
        self.x.XSync(self.d,0)

    def close(self):
        if self.window:
            self.hide()
        if self.gc:
            self.x.XFreeGC(self.d,self.gc)
            self.gc=None
        if self.window:
            self.x.XDestroyWindow(self.d,self.window)
            self.window=0


def host_cursor_control():
    """Detached and singleton; active whenever any other host window has focus."""
    suffix=re.sub(r"[^a-zA-Z0-9_.-]","_",HOST_DISPLAY)
    with (CONFIG/f"cursor-control-{suffix}.lock").open("a") as singleton:
        try:
            fcntl.flock(singleton,fcntl.LOCK_EX|fcntl.LOCK_NB)
        except BlockingIOError:
            return
        host=HostInputShield()
        cursor=None
        try:
            cursor=HostCursorFallback(host)
            games=set()
            last_scan=0.
            missing_since=clock()
            while True:
                now=clock()
                # Keep discovery out of the fast cursor-motion path; avoid
                # blocking on xprop while the native cursor is hidden.
                games={w for w in games if host.frame(w)}
                if not games and now-last_scan>=1.0:
                    cursor.hide()
                    last_scan=now
                    games=host_game_clients()
                    if games:
                        missing_since=now
                if not games:
                    cursor.hide()
                    if now-missing_since>120:
                        return
                    time.sleep(.15)
                    continue
                missing_since=now
                rects={}
                for game in games:
                    frame=host.frame(game)
                    rect=host.rect(game)
                    if frame and rect:
                        rects[frame]=rect
                focus_frame=host.frame(host.focus())
                pointer=cursor.pointer()
                shield=cursor.shield_frame(pointer[2],rects) if pointer else None
                if cursor_target(pointer,focus_frame,rects,cursor.window,shield):
                    cursor.show(pointer[0],pointer[1])
                    time.sleep(.016)  # roughly 60 Hz; no game input is sent
                else:
                    cursor.hide()
                    time.sleep(.035)
        finally:
            if cursor:
                cursor.close()
            host.close()


def activate_game_window(window):
    global TARGET_WINDOW
    ensure_host_cursor_control()
    if GAMESCOPE_MODE:
        # Keep inputs on the inner X server. Never activate the outer window.
        if not TARGET_DISPLAY or window not in sober_ids(x_tree(TARGET_DISPLAY)):
            raise RecoveryNeeded("Gamescope target window disappeared")
        TARGET_WINDOW=window
        ensure_gamescope_input_control()
        print(f"Using Gamescope Sober window {window} on {TARGET_DISPLAY}",flush=True)
        return
    recovery_status(f"Activating Sober window {window}")
    if active_window()!=window:
        try:
            xdo("windowactivate","--sync",window,check=True,timeout=5)
        except subprocess.SubprocessError as e:
            loss=recovery_error(e,window)
            if loss is not None:
                raise loss from e
            if active_window()!=window:
                raise RuntimeError("Could not activate Sober; click the open game window") from e
    verify_game_focus(window,"Sober is not focused; click its window")


def shot(sct):
    if GAMESCOPE_MODE:
        return sct.frame()
    if MONITOR>=len(sct.monitors):
        raise RuntimeError("Desktop monitor unavailable. Check Settings → General.")
    screen = sct.grab(sct.monitors[MONITOR])
    return Image.frombytes("RGB",screen.size,screen.rgb)


def box_crop(im, box):
    return im.crop(tuple(round(v * (im.width/1366 if i%2==0 else im.height/768))
                         for i,v in enumerate(box)))


def read_text(im, box, psm=6, white=False):
    crop=box_crop(im,box)
    crop=crop.resize((crop.width*2,crop.height*2),Image.Resampling.BICUBIC)
    if white:
        a=np.asarray(crop)
        crop=Image.fromarray(np.where(a.min(axis=2)>175,0,255).astype("uint8"))
    else:
        crop=ImageOps.autocontrast(crop.convert("L"))
    buf=io.BytesIO()
    crop.save(buf,format="PNG")
    return run_game_ocr(["tesseract","stdin","stdout","--psm",str(psm)],
                        buf.getvalue(),8,RECOVERY_OCR_ENV).decode().lower()


def compact(text):
    return re.sub(r"[^a-z0-9]","",text.lower())


def game_title(text):
    t=compact(text)
    return "bubblegum" in t and "simulator" in t and "infinity" in t


def home_screen(im):
    """Return the recognised Search label's centre in reference coordinates.

    Search further across the top of the actual screenshot instead of
    requiring the old 1366x768 search-bar position. Accept dark/light UI,
    integer scale changes, and the OCR artefact from an I-beam cursor.
    A search dialog with Cancel/Recently Visited isn't the home screen.
    """
    box=(190,0 if GAMESCOPE_MODE else 25,1295,210)
    source=box_crop(im,box).convert("L")
    for scale,psm in ((2,6),(3,11),(4,11)):
        crop=ImageOps.autocontrast(source.resize((source.width*scale,source.height*scale),
                                                Image.Resampling.BICUBIC))
        buf=io.BytesIO()
        crop.save(buf,format="PNG")
        raw=subprocess.run(["tesseract","stdin","stdout","--psm",str(psm),"tsv"],
                           input=buf.getvalue(),capture_output=True,check=True,timeout=8,env=RECOVERY_OCR_ENV).stdout.decode()
        words=list(csv.DictReader(io.StringIO(raw),delimiter="\t"))
        text=compact(" ".join(w.get("text","") for w in words))
        if "cancel" in text or "recentlyvisited" in text:
            return None
        candidates=[]
        for w in words:
            word=compact(w.get("text",""))
            if not re.fullmatch(r"search[li1]{0,2}",word):
                continue
            if float(w["conf"])<35:
                continue
            x=int(w["left"])+int(w["width"])/2
            y=int(w["top"])+int(w["height"])/2
            pos=(round(box[0]+x/crop.width*(box[2]-box[0])),
                 round(box[1]+y/crop.height*(box[3]-box[1])))
            candidates.append(pos)
        if len(candidates)==1:
            return candidates[0]
    return None


def save_recovery_debug(im,label):
    # Keep only one image, locally. No screenshots are uploaded automatically.
    path=CONFIG/"recovery_screen.png"
    try:
        CONFIG.mkdir(mode=0o700,parents=True,exist_ok=True)
        im.save(path)
        path.chmod(0o600)
        print(f"{label}: screenshot saved to {path}",flush=True)
    except OSError as e:
        print("Could not save recovery screenshot:",e,flush=True)


def test_home_only():
    """Read the real monitor without clicking, pressing keys or restarting."""
    import mss
    print("Launcher diagnostic: no game inputs will be sent.",flush=True)
    print("Capture Gamescope launcher or My Pets." if GAMESCOPE_MODE else "Focus the Roblox launcher during the countdown.",flush=True)
    for i in range(5,0,-1):
        print(f"Scanning in {i}s",flush=True)
        wait(1)
    with capture_context() as sct:
        im=shot(sct)
        save_recovery_debug(im,"Captured home-screen diagnostic")
        print(f"Captured monitor {MONITOR}: {im.width} × {im.height}",flush=True)
        print("Available monitors:",sct.monitors[1:],flush=True)
        if GAMESCOPE_MODE and visible(im):
            print("My Pets detected. Counter:",number(im),"Crop:",gamescope_counter_box(im),flush=True)
            return
        action=launcher_action(im)
        if action:
            page,pos=action
            print("Detected page:",page,flush=True)
            if pos:
                px,py=reference_pixels(sct,pos)
                print(f"Target: X={px}, Y={py}",flush=True)
        else:
            print("Launcher page not recognised; send recovery_screen.png.",flush=True)


def ocr_lines(im,box,scale=2,psm=11,white=False):
    """OCR text lines and their rectangle in 1366x768 reference coordinates."""
    crop=box_crop(im,box)
    crop=crop.resize((crop.width*scale,crop.height*scale),Image.Resampling.BICUBIC)
    if white:
        crop=Image.fromarray(np.where(np.asarray(crop).min(axis=2)>175,0,255).astype("uint8"))
    else:
        crop=ImageOps.autocontrast(crop.convert("L"))
    buf=io.BytesIO()
    crop.save(buf,format="PNG")
    raw=subprocess.run(["tesseract","stdin","stdout","--psm",str(psm),"tsv"],
                       input=buf.getvalue(),capture_output=True,check=True,
                       timeout=8,env=RECOVERY_OCR_ENV).stdout.decode()
    groups={}
    for w in csv.DictReader(io.StringIO(raw),delimiter="\t"):
        if (w.get("text") or "").strip():
            key=tuple(w[k] for k in ("block_num","par_num","line_num"))
            groups.setdefault(key,[]).append(w)
    for words in groups.values():
        l=min(int(w["left"]) for w in words)
        t=min(int(w["top"]) for w in words)
        r=max(int(w["left"])+int(w["width"]) for w in words)
        b=max(int(w["top"])+int(w["height"]) for w in words)
        bounds=tuple(round(box[i%2]+v/(crop.width if i%2==0 else crop.height)*
                           (box[i%2+2]-box[i%2])) for i,v in enumerate((l,t,r,b)))
        yield " ".join(w["text"] for w in words),bounds


def gamescope_counter_box(im):
    """Find My Pets in the native window and anchor the egg count to it."""
    cache_key="_bgsi_counter_box"
    if cache_key in im.info:
        return im.info[cache_key]
    for white in (True,False):
        for text,(x,y,r,b) in ocr_lines(im,(670,45,1030,290),3,11,white):
            if "mypets" not in compact(text):
                continue
            scale=(r-x)/185
            if not .65<=scale<=1.5:
                continue
            # Reference header: title starts near (685,154), eggs immediately
            # to its left above the bubbles stat.
            box=(round(x-147*scale),round(y-10*scale),
                 round(x-12*scale),round(y+21*scale))
            if 0<=box[0]<box[2] and 0<=box[1]<box[3]:
                im.info[cache_key]=box
                return box
    im.info[cache_key]=None
    return None


def recent_screen(im,lines=None):
    """Locate the first recent tile without OCR of its game title."""
    if lines is None:
        # Small heading crop for the common layout; wider fallback for shifts.
        lines=list(ocr_lines(im,(200,35 if GAMESCOPE_MODE else 65,1140,205)))
        if not any("recentlyvisited" in compact(text) for text,_ in lines):
            lines=list(ocr_lines(im,(55,0 if GAMESCOPE_MODE else 35,1310,245)))
    cancel=any(compact(text)=="cancel" for text,_ in lines)
    for text,(x,y,r,b) in lines:
        label=compact(text)
        if "recentlyvisited" in label:
            scale=(r-x)/156
        elif cancel and label.endswith("entlyvisited"):
            scale=(b-y)/19
            x=round(r-156*scale)
        else:
            continue
        if not .65<=scale<=1.6:
            continue
        def pos(dx,dy):
            return round(x+dx*scale),round(y+dy*scale)
        # Do not click an empty loading placeholder. The thumbnail must have
        # some visible detail, but its title is not checked at this stage.
        x0,y0=pos(42,76)
        x1,y1=pos(120,153)
        thumbnail=np.asarray(box_crop(im,(x0,y0,x1,y1)).convert("L"))
        if thumbnail.size and float(thumbnail.std())>12:
            return pos(81,116)
    return None


def join_screen(im,lines=None):
    """Find BGSI's title then locate the actual blue Join/Play button below."""
    a=np.asarray(im.resize((1366,768)),dtype=np.int16)
    rch,gch,bch=a.transpose(2,0,1)
    blue=(bch>150)&(bch-rch>75)&(bch-gch>45)
    if lines is None:
        lines=ocr_lines(im,(250,65,1350,295))
    for text,(x,y,r,b) in lines:
        if not game_title(text):
            continue
        scale=(r-x)/560
        if not .55<=scale<=1.8:
            continue
        left=max(0,round(x-15*scale))
        right=min(1366,round(x+305*scale))
        top=max(0,round(y+55*scale))
        bottom=min(768,round(y+181*scale))
        if right<=left or bottom<=top:
            continue
        area=blue[top:bottom,left:right]
        rows=np.flatnonzero(area.sum(1)>=105*scale)
        groups=np.split(rows,np.where(np.diff(rows)>2)[0]+1)
        for ys in sorted(groups,key=len,reverse=True):
            if len(ys)<19*scale or len(ys)>75*scale:
                continue
            block=area[ys[0]:ys[-1]+1]
            cols=np.flatnonzero(block.mean(0)>.65)
            if not len(cols):
                continue
            x0,x1=left+int(cols[0]),left+int(cols[-1])+1
            y0,y1=top+int(ys[0]),top+int(ys[-1])+1
            width,height=x1-x0,y1-y0
            if (110*scale<=width<=300*scale and 2.5<=width/height<=9
                    and abs(x0-x)<=30*scale and blue[y0:y1,x0:x1].mean()>.70):
                return (round((x0+x1)/2),round((y0+y1)/2))
    return None


def green_play(im):
    # Search vertically rather than assuming the loading button's Y position.
    a=np.asarray(im.resize((1366,768)),dtype=np.int16)
    r,g,b=a.transpose(2,0,1)
    mask=(g>165)&(g-r>20)&(g-b>100)&(b<115)
    left,right=500,866
    rows=np.flatnonzero(mask[120:650,left:right].sum(1)>75)+120
    groups=np.split(rows,np.where(np.diff(rows)>4)[0]+1)
    for ys in sorted(groups,key=len,reverse=True):
        if len(ys)<24 or ys[-1]-ys[0]>135:
            continue
        top,bottom=int(ys[0]),int(ys[-1])+1
        cols=np.flatnonzero(mask[top:bottom,left:right].sum(0)>len(ys)*.35)+left
        if not len(cols):
            continue
        x0,x1=int(cols[0]),int(cols[-1])+1
        if not 110<=x1-x0<=300 or abs((x0+x1)/2-683)>75:
            continue
        if "play" in compact(read_text(im,(x0,top,x1,bottom),7,white=True)):
            return (round((x0+x1)/2),round((top+bottom)/2))
    return None


def spawned(im):
    # In-game HUD, not the join/start page. Two distinct labels required.
    if GAMESCOPE_MODE:
        words=compact(read_text(im,(0,335,280,413),11,white=True))
    else:
        words=compact(ocr(im,(0,365,250,390)))
    return sum(x in words for x in ("rewards","quests","trading","settings"))>=2


def disconnect_reason(im):
    # Central Roblox disconnect dialog. Repeated confirmation is required
    # before restarting, and account/moderation errors are not retried.
    t=compact(read_text(im,(290,190,1076,585),6))
    if any(s in t for s in ("accountbanned","accountrestricted","moderation",
                            "errorcode267","errorcode268","errorcode273",
                            "errorcode264","kickedfromthisexperience")):
        return "manual"
    if ("disconnected" in t and ("reconnect" in t or "leave" in t or "errorcode" in t)
        or any(s in t for s in ("errorcode277","errorcode279","lostconnection",
                                "connectionfailed","failedtoconnect"))):
        return "disconnect"
    return None


def leave_button(im):
    """Locate the actual Leave label, not a fixed screen coordinate."""
    box=(345,250,1021,630)
    crop=box_crop(im,box)
    crop=crop.resize((crop.width*3,crop.height*3),Image.Resampling.BICUBIC)
    grey=ImageOps.autocontrast(crop.convert("L"))
    white=Image.fromarray(np.where(np.asarray(crop).min(axis=2)>175,0,255).astype("uint8"))
    for variant in (grey,white):
        buf=io.BytesIO()
        variant.save(buf,format="PNG")
        raw=subprocess.run(["tesseract","stdin","stdout","--psm","11","tsv"],
                           input=buf.getvalue(),capture_output=True,check=True,
                           timeout=8).stdout.decode()
        lines={}
        for row in csv.DictReader(io.StringIO(raw),delimiter="\t"):
            word=(row.get("text") or "").strip()
            if word:
                key=tuple(row[k] for k in ("block_num","par_num","line_num"))
                lines.setdefault(key,[]).append(row)
        candidates=[]
        for words in lines.values():
            label=compact(" ".join(w["text"] for w in words))
            # Reject prose containing "leave"; only accept button labels.
            if label not in ("leave","leavegame","leaveexperience","leavereconnect",
                             "reconnectleave","leavegamereconnect","reconnectleavegame",
                             "leaveexperiencereconnect","reconnectleaveexperience"):
                continue
            for w in words:
                if compact(w["text"])!="leave" or float(w["conf"])<LEAVE_CONFIDENCE:
                    continue
                x=int(w["left"])+int(w["width"])/2
                y=int(w["top"])+int(w["height"])/2
                candidates.append((round(box[0]+x/variant.width*(box[2]-box[0])),
                                   round(box[1]+y/variant.height*(box[3]-box[1]))))
        if len(candidates)==1:
            return candidates[0]
        if len(candidates)>1:
            return None
    return None


def leave_to_launcher(sct,window):
    """Click a confirmed disconnect's Leave button, then wait for Roblox."""
    state.update(status="Looking for Leave button")
    if not window_present(window):
        return None
    verify_game_focus(window,"Focus changed during recovery; stopped")
    im=shot(sct)
    reason=disconnect_reason(im)
    if reason=="manual":
        raise RuntimeError("Account or server restriction; check manually")
    if reason!="disconnect":
        return None
    pos=leave_button(im)
    if pos is None:
        print("Leave button not confirmed; using full restart",flush=True)
        return None
    wait(.4)
    if not window_present(window):
        return None
    verify_game_focus(window,"Focus changed during recovery; stopped")
    im=shot(sct)
    reason=disconnect_reason(im)
    if reason=="manual":
        raise RuntimeError("Account or server restriction; check manually")
    second=leave_button(im) if reason=="disconnect" else None
    if not second or max(abs(a-b) for a,b in zip(pos,second))>20:
        print("Leave button moved or disappeared; using full restart",flush=True)
        return None
    state.update(status="Clicking Leave")
    print("Disconnect confirmed; clicking Leave",second,flush=True)
    click_reference(sct,window,second)
    state.update(status="Waiting after Leave")
    deadline=clock()+LEAVE_WAIT
    while clock()<deadline:
        wait(0)
        if not window_present(window):
            return None
        verify_game_focus(window,"Focus changed during recovery; stopped")
        im=shot(sct)
        reason=disconnect_reason(im)
        if reason=="manual":
            raise RuntimeError("Account or server restriction; check manually")
        if reason=="disconnect":
            wait(1)
            continue
        action=launcher_action(im)
        if action and action[0] in ("home","recent","join"):
            return action
        wait(LAUNCHER_POLL)
    print("Leave did not return to Roblox; using full restart",flush=True)
    return None


def reference_pixels(sct,pos):
    if MONITOR>=len(sct.monitors):
        raise RuntimeError("Desktop monitor unavailable. Check Settings → General.")
    m=sct.monitors[MONITOR]
    x,y=pos
    px=m["left"]+min(m["width"]-1,max(0,round(x*m["width"]/1366)))
    py=m["top"]+min(m["height"]-1,max(0,round(y*m["height"]/768)))
    return px,py


def click_reference(sct,window,pos):
    unlock_camera()
    wait(MOUSE_UNLOCK_LEAD_SECONDS)
    verify_game_focus(window,"Focus changed during recovery; stopped")
    px,py=reference_pixels(sct,pos)
    clear_tracker_click(px,py)
    verify_game_focus(window)
    xdo("mousemove",str(px),str(py),"click","1",
                   check=True,timeout=3)


def click_launcher(sct,window,pos):
    unlock_camera()
    wait(MOUSE_UNLOCK_LEAD_SECONDS)
    verify_game_focus(window,"Focus changed during recovery; stopped")
    px,py=reference_pixels(sct,pos)
    clear_tracker_click(px,py)
    verify_game_focus(window)
    print(f"Launcher click: X={px}, Y={py}",flush=True)
    # Give Sober a chance to receive the new pointer position and the button
    # down event. One Xdotool invocation avoids process overhead.
    xdo("mousemove",str(px),str(py),
                    "sleep",str(LAUNCHER_MOUSE_SETTLE),
                    "mousedown","1","sleep",str(LAUNCHER_CLICK_HOLD),
                    "mouseup","1",check=True,timeout=3)


def pointer_pixels():
    raw=query("getmouselocation","--shell")
    values=dict(line.split("=",1) for line in raw.splitlines() if "=" in line)
    try:
        return int(values["X"]),int(values["Y"])
    except (KeyError,ValueError):
        raise RuntimeError("Could not read mouse position") from None


def return_route_pointer(expected):
    wait(0)
    if _camera_process is None or _camera_process.poll() is not None:
        camera_failure(_camera_process,"position")
    if GAMESCOPE_MODE:
        xdo("mousemove",*expected,check=True,timeout=3)
    else:
        camera_command(["move",*expected],b"MOVED")


def press_route_mouse(game,expected):
    game.check()
    clear_tracker_click(*expected)
    verify_game_focus(game.window)
    wait(0)
    proc=_camera_process
    own_suspend=proc is not None and not _input_keys
    try:
        if own_suspend:
            camera_command(["suspend",0,0],b"FREE")
        wait(MOUSE_UNLOCK_LEAD_SECONDS)
        game.check()
        verify_game_focus(game.window)
        if GAMESCOPE_MODE:
            xdo("mousemove",*expected,"click","1",check=True,timeout=3)
        else:
            camera_command(["click",*expected],b"CLICKED")
    finally:
        if own_suspend and proc is _camera_process and not stop.is_set():
            camera_command(["resume",0,0],b"READY")


def retryable_click(game,expected,anchor=None,original=None,verify_destination=None):
    global click_retry_label
    retrying=False
    while True:
        try:
            if anchor is not None:
                if verify_destination is not None and not game.ocr_frame(verify_destination):
                    raise RouteClickCancelled("Restore The Overworld on the map")
                confirmed=nearby_green_button(game.frame(),anchor)
                if confirmed is None or math.dist(confirmed,original)>12:
                    raise RouteClickCancelled("Green button moved. Restore map.")
                expected=reference_pixels(game.sct,confirmed)
            if retrying:
                state.update(status="Repositioning cursor")
                deadline=clock()+POINTER_SNAP_SECONDS
                while clock()<deadline:
                    game.check()
                    return_route_pointer(expected)
                    wait(.025)
                if anchor is not None:
                    fresh=nearby_green_button(game.frame(),anchor)
                    if fresh is None or math.dist(fresh,original)>12:
                        raise RouteClickCancelled("Restore the green map button")
                    expected=reference_pixels(game.sct,fresh)
            return_route_pointer(expected)
            if retrying and max(abs(a-b) for a,b in zip(pointer_pixels(),expected))>3:
                raise RouteClickCancelled("Cursor missed target. Release mouse.")
            press_route_mouse(game,expected)
            if retrying:
                state.update(stage=previous[0],status=previous[1])
            return
        except RouteClickCancelled as error:
            reason=str(error)
        retrying=True
        previous=state["stage"],state["status"]
        restart=bool(game.route_held)
        unlock_camera()
        for key in sorted(game.route_held,key=lambda k:(k in ROUTE_MODIFIERS,k)):
            xdo("keyup",key,check=True,timeout=3)
        game.route_held.clear()
        pause_requested.clear()
        pause_focus_requested.clear()
        click_retry.clear()
        paused.set()
        click_retry_label="Retry route" if restart else "Retry click"
        state.update(stage="Paused",status=reason)
        try:
            if overlay_running.is_set():
                while not click_retry.is_set():
                    wait(.08)
            else:
                print(f"{reason} Press F8 to {click_retry_label.lower()} or {key_label(EXIT_KEY)} to stop.",flush=True)
                with KeyState(("F8",),display_name=HOST_DISPLAY) as keys:
                    while "F8" in keys.pressed():
                        wait(.05)
                    while "F8" not in keys.pressed():
                        wait(.05)
            wait(0)
            activate_game_window(game.window)
            verify_game_focus(game.window)
            lock_camera(game)
            wait(.2)
        finally:
            click_retry_label=""
            click_retry.clear()
            paused.clear()
        state.update(stage=previous[0],status=previous[1])
        if restart:
            raise FocusRestartNeeded("Restarting interrupted movement")


def await_screen(sct,window,detector,label,timeout,retry_recent=False):
    state.update(status=label)
    print(label,flush=True)
    deadline=clock()+timeout
    next_check=clock()
    debug_saved=False
    next_retry=clock()+RECENT_RETRY_DELAY
    retry_count=0
    while clock()<deadline:
        wait(0)
        if not window_present(window):
            raise RecoveryNeeded("Sober closed during recovery")
        verify_game_focus(window,"Focus changed during recovery; stopped")
        im=shot(sct)
        if label in ("Waiting for green PLAY","Waiting for in-game HUD") and clock()>=next_check:
            reason=disconnect_reason(im)
            if reason:
                wait(.7)
                if disconnect_reason(shot(sct))==reason:
                    if reason=="manual":
                        raise RuntimeError("Account or server restriction; check manually")
                    raise Disconnected(window,"Disconnected while joining")
            next_check=clock()+HEALTH_CHECK_INTERVAL
        result=detector(im)
        if result:
            return result
        if retry_recent and retry_count<RECENT_CLICK_RETRIES and clock()>=next_retry:
            # Only retry if the same dialog is STILL visible. Never send
            # the old tile click to the game details or loading page.
            pos=recent_screen(im)
            if pos:
                retry_count+=1
                print(f"Blue Join not visible; clicking first recent tile again ({retry_count}/{RECENT_CLICK_RETRIES})",flush=True)
                click_launcher(sct,window,pos)
                next_retry=clock()+RECENT_RETRY_DELAY
                wait(LAUNCHER_POLL)
                continue
            next_retry=clock()+RECENT_RETRY_DELAY
        if not debug_saved and label in ("Looking for Search label","Checking first recent game","Waiting for BGSI join button","Waiting for green PLAY","Waiting for in-game HUD"):
            save_recovery_debug(im,label)
            debug_saved=True
        wait(LAUNCHER_POLL)
    save_recovery_debug(im,label+" timed out")
    if label in ("Looking for Search label","Checking first recent game","Waiting for BGSI join button"):
        raise RuntimeError(label+" timed out; stopped without restarting. Send recovery_screen.png.")
    raise RecoveryNeeded(label+" timed out")


ROUTE_LIMIT=180
ROUTE_FILE=CONFIG/"route.json"
ROUTE_NAME="Default"
DEFAULT_ROUTE="Default"
ROUTE_DRAFT={"version":2,"duration":0,"events":[],"clicks":[],"draft":True}


def migrate_shared_routes():
    """Import legacy recordings once, preserving originals and name conflicts."""
    import shutil
    folder=CONFIG/"routes"/"shared"
    marker=folder/".imported-v61"
    if marker.exists():
        return
    folder.mkdir(mode=0o700,parents=True,exist_ok=True)
    default=CONFIG/"route.json"
    legacy_default=CONFIG/"route_gamescope.json"
    if legacy_default.is_file() and not default.exists():
        shutil.copy2(legacy_default,default)
    sources=[]
    if legacy_default.is_file():
        sources.append((legacy_default,"Default - Gamescope","Gamescope"))
    for mode in ("desktop","gamescope"):
        for path in sorted((CONFIG/"routes"/mode).glob("*.json")):
            if path.is_file():
                sources.append((path,path.stem,mode.title()))
    for source,name,mode in sources:
        payload=source.read_bytes()
        if source==legacy_default and default.exists() and default.read_bytes()==payload:
            continue
        base=name[:60]
        n=0
        while True:
            suffix="" if n==0 else " - "+mode+(" "+str(n) if n>1 else "")
            candidate=base[:60-len(suffix)]+suffix
            existing=next((p for p in folder.glob("*.json") if p.stem.casefold()==candidate.casefold()),None)
            if existing is not None:
                if existing.read_bytes()==payload:
                    break
            elif candidate.casefold()!=DEFAULT_ROUTE.casefold():
                try:
                    with (folder/(candidate+".json")).open("xb") as f:
                        f.write(payload)
                    break
                except FileExistsError:
                    continue
            n+=1
    marker.touch()


def route_folder(gamescope):
    migrate_shared_routes()
    return CONFIG/"routes"/"shared"


def valid_route_name(name):
    name=name.strip()
    if not re.fullmatch(r"[\w][\w -]{0,59}",name,re.UNICODE):
        raise ValueError("Use 1–60 letters, numbers, underscores, spaces or hyphens.")
    return name


def route_names(gamescope):
    folder=route_folder(gamescope)
    names=sorted((p.stem for p in folder.glob("*.json") if p.is_file() and
                  p.stem.casefold()!=DEFAULT_ROUTE.casefold()),key=str.casefold)
    return [DEFAULT_ROUTE,*names]


def route_path(gamescope,name):
    name=valid_route_name(name)
    if name.casefold()==DEFAULT_ROUTE.casefold():
        migrate_shared_routes()
        return CONFIG/"route.json"
    for existing in route_names(gamescope):
        if existing.casefold()==name.casefold():
            return route_folder(gamescope)/(existing+".json")
    raise ValueError("Route not found: "+name)


def select_route(name):
    global ROUTE_FILE, ROUTE_NAME
    path=route_path(GAMESCOPE_MODE,name)
    ROUTE_FILE=path
    ROUTE_NAME=DEFAULT_ROUTE if path==route_path(GAMESCOPE_MODE,DEFAULT_ROUTE) else path.stem


def create_named_route(gamescope,name):
    name=valid_route_name(name)
    if any(n.casefold()==name.casefold() for n in route_names(gamescope)):
        raise ValueError("A route with that name already exists.")
    folder=route_folder(gamescope)
    folder.mkdir(mode=0o700,parents=True,exist_ok=True)
    # Exclusive creation prevents an existing recording being overwritten.
    with (folder/(name+".json")).open("x",encoding="utf-8") as f:
        json.dump(ROUTE_DRAFT,f,indent=2)
    return name


def rename_saved_route(gamescope,old,new):
    """Rename a route without changing its data or overwriting another route."""
    new=valid_route_name(new)
    source=route_path(gamescope,old)
    if old==new:
        return new
    if new.casefold()==DEFAULT_ROUTE.casefold():
        if old.casefold()==DEFAULT_ROUTE.casefold():
            return DEFAULT_ROUTE
        raise ValueError("Default is reserved. Choose a different route name.")
    for name in route_names(gamescope):
        if name.casefold()==new.casefold() and name.casefold()!=old.casefold():
            raise ValueError("A route with that name already exists.")
    folder=route_folder(gamescope)
    folder.mkdir(mode=0o700,parents=True,exist_ok=True)
    target=folder/(new+".json")
    if target==source:
        return new
    if not source.exists():
        if old.casefold()==DEFAULT_ROUTE.casefold():
            return create_named_route(gamescope,new)
        raise ValueError("The original route file no longer exists.")
    # Both are under the same config filesystem. link() exclusively creates
    # the new name without clobbering a pre-existing file.
    os.link(source,target)
    try:
        source.unlink()
    except OSError:
        target.unlink()
        raise
    return new


def route_name_dialog(root, title, prompt, action, initial="", button_text="Create route"):
    from tkinter import font
    family = "Inter" if "Inter" in font.families(root) else "DejaVu Sans"
    dialog = tk.Toplevel(root)
    dialog.title(title)
    dialog.configure(bg="#10141b")
    dialog.transient(root)
    dialog.resizable(False, False)
    result = None
    panel = tk.Frame(dialog, bg="#191f29", padx=12, pady=10)
    panel.pack(fill="both", expand=True, padx=4, pady=4)
    tk.Label(panel, text=title, bg="#191f29", fg="#e9edf4", font=(family, 14, "bold")).pack(anchor="w")
    tk.Label(panel, text=prompt, bg="#191f29", fg="#929eaf", font=(family, 11)).pack(anchor="w", pady=(3,9))
    value = tk.StringVar(dialog, value=initial)
    entry = tk.Entry(panel, textvariable=value, width=25, font=(family, 11), bg="#252e3c", fg="#e9edf4", insertbackground="#e9edf4", selectbackground="#2b4148", selectforeground="#e9edf4", relief="flat", highlightthickness=1, highlightbackground="#465366", highlightcolor="#2dd4bf")
    entry.pack(fill="x", ipady=4)
    error = tk.Label(panel, text="", bg="#191f29", fg="#f0a5a5", font=(family, 10), wraplength=280, justify="left")

    def submit(event=None):
        nonlocal result
        try:
            result = action(value.get())
        except (ValueError, OSError) as exc:
            error.configure(text=str(exc))
            error.pack(anchor="w", pady=(5,0), before=buttons)
            entry.focus_set()
            return
        dialog.destroy()
    buttons = tk.Frame(panel, bg="#191f29")
    buttons.pack(fill="x", pady=(10,0))
    for label, command, bg, fg, hover in (("Cancel", dialog.destroy, "#293342", "#e9edf4", "#354355"), (button_text, submit, "#2dd4bf", "#092a29", "#5ee0cf")):
        button = tk.Button(buttons, text=label, command=command, bg=bg, fg=fg, activebackground=hover, activeforeground=fg, relief="flat", bd=0, font=(family, 11, "bold"), padx=9, pady=5, cursor="hand2")
        button.pack(side="left", fill="x", expand=True, padx=(0,8) if label=="Cancel" else 0)
        button.bind("<Enter>", lambda e, w=button, c=hover: w.configure(bg=c))
        button.bind("<Leave>", lambda e, w=button, c=bg: w.configure(bg=c))
    dialog.bind("<Return>", submit)
    dialog.bind("<Escape>", lambda e: dialog.destroy())
    dialog.update_idletasks()
    x = root.winfo_rootx() + (root.winfo_width()-dialog.winfo_reqwidth())//2
    y = root.winfo_rooty() + (root.winfo_height()-dialog.winfo_reqheight())//2
    dialog.geometry(f"+{max(0,x)}+{max(0,y)}")
    dialog.wait_visibility()
    dialog.grab_set()
    entry.focus_set()
    entry.selection_range(0, "end")
    root.wait_window(dialog)
    return result


def ask_rename_route(root,gamescope,old):
    return route_name_dialog(root, "Rename route", "Enter a new name for this route.",
                             lambda name: rename_saved_route(gamescope,old,name), old, "Rename route")


def is_route_draft(path):
    try:
        return json.loads(path.read_text())==ROUTE_DRAFT
    except (OSError,ValueError):
        return False


def optional_route(path=None):
    path=ROUTE_FILE if path is None else path
    return load_route(path) if path.exists() and not is_route_draft(path) else None


def ask_new_route(root,gamescope):
    return route_name_dialog(root, "New route", "Enter a name for your new route.",
                             lambda name: create_named_route(gamescope,name))


def save_route(events,duration,clicks=None,view=None):
    data={"version":2,"duration":duration,"events":events,"clicks":clicks or []}
    if view is not None:
        data["camera_view"]=view.tolist()
        if ROUTE_FILE.exists():
            saved=json.loads(ROUTE_FILE.read_text())
            pitch=saved.get("camera_pitch")
            if "camera_span" in saved:
                data["camera_span"]=saved["camera_span"]
            if pitch is not None:
                data["camera_pitch"]=pitch
    ROUTE_FILE.parent.mkdir(mode=0o700,parents=True,exist_ok=True)
    with tempfile.NamedTemporaryFile("w",dir=ROUTE_FILE.parent,delete=False) as f:
        json.dump(data,f,indent=2)
    os.replace(f.name,ROUTE_FILE)


def load_route(path=None):
    path=ROUTE_FILE if path is None else path
    try:
        data=json.loads(path.read_text())
        if data==ROUTE_DRAFT:
            raise RuntimeError("This route is empty; record it or add actions using the editor first.")
        duration=float(data["duration"])
        events=[]
        last=0.
        if data["version"] not in (1,2) or not 0<duration<=ROUTE_LIMIT or not 1<=len(data["events"])<=12000:
            raise ValueError
        for t,keys in data["events"]:
            t=float(t)
            if not last<=t<=duration or not isinstance(keys,list) or not set(keys)<=set(ROUTE_KEYS):
                raise ValueError
            events.append((t,set(keys)))
            last=t
        clicks=[]
        last=0.
        raw_clicks=data.get("clicks",[]) if data["version"]==2 else []
        if not isinstance(raw_clicks,list) or len(raw_clicks)>12000:
            raise ValueError
        for t,x,y in raw_clicks:
            t,x,y=float(t),float(x),float(y)
            if not last<=t<=duration or not 0<=x<1366 or not 0<=y<768:
                raise ValueError
            clicks.append((t,(x,y)))
            last=t
        if not clicks and not any(keys for _,keys in events):
            raise ValueError
        return events,duration,clicks
    except FileNotFoundError:
        raise RuntimeError("No recorded route; run --record first") from None
    except (ValueError,TypeError,KeyError,OverflowError):
        raise RuntimeError("Invalid route file; record it again") from None


def capture_mouse_position(game):
    """Convert the current pointer to the same scaled coordinates used for recovery."""
    game.check()
    x,y=pointer_pixels()
    m=game.sct.monitors[MONITOR]
    x-=m["left"]
    y-=m["top"]
    if not (0<=x<m["width"] and 0<=y<m["height"]):
        raise RuntimeError("Move the mouse onto the game monitor before capturing")
    return round(x*1366/m["width"],4),round(y*768/m["height"],4)


def write_camera_data(data,initial=False):
    target=CONFIG/"camera-view.json"
    with tempfile.NamedTemporaryFile("w",dir=CONFIG,delete=False) as f:
        json.dump(data,f)
    try:
        if initial:
            try:
                os.link(f.name,target)
            except FileExistsError:
                pass
        else:
            os.replace(f.name,target)
    finally:
        Path(f.name).unlink(missing_ok=True)


def camera_array(data):
    arr=np.asarray(data["camera_view"],dtype=np.float32)
    if arr.shape!=(56,160) or not np.isfinite(arr).all():
        raise ValueError("Invalid scenery")
    return arr


def migrate_camera_view():
    if (CONFIG/"camera-view.json").exists():
        return
    candidates=[]
    for virtual in (False,True):
        for path in [route_path(virtual,DEFAULT_ROUTE),*route_folder(virtual).glob("*.json")]:
            try:
                candidates.append((path.stat().st_mtime_ns,path))
            except OSError:
                continue
    for _,path in sorted(candidates,reverse=True):
        try:
            data=json.loads(path.read_text())
            camera_array(data)
            if "camera_span" in data:
                span=data["camera_span"]
                if type(span) is not int or not 48<=span<=4096:
                    continue
            elif "camera_pitch" in data:
                pitch=data["camera_pitch"]
                if type(pitch) is not int or not 1<=pitch<=2048:
                    continue
        except (OSError,ValueError,KeyError,TypeError):
            continue
        write_camera_data({k:data[k] for k in ("camera_view","camera_span","camera_pitch") if k in data},initial=True)
        return


def shared_camera_data():
    try:
        data=json.loads((CONFIG/"camera-view.json").read_text())
        camera_array(data)
        return data
    except FileNotFoundError:
        return {}
    except (ValueError,KeyError,TypeError) as exc:
        raise RuntimeError("Invalid shared camera view. Save it again.") from exc


def camera_reference():
    data=shared_camera_data()
    return camera_array(data) if data else None


def scenery(im):
    # Exclude side menus, most of the avatar and the default tracker.
    return np.asarray(im.convert("L").resize((320,180),Image.Resampling.BILINEAR)
                      .crop((80,35,240,91)),dtype=np.float32)


def camera_sample(game):
    if not GAMESCOPE_MODE:
        return scenery(game.frame())
    frames=[]
    for i in range(CAMERA_GAMESCOPE_FRAMES):
        if i:
            wait(CAMERA_GAMESCOPE_INTERVAL)
        frames.append(scenery(game.frame()))
    return np.median(np.stack(frames),axis=0).astype(np.float32)


def camera_smooth(a):
    a=np.pad(a,((1,1),(1,1)),mode="edge")
    return sum(a[y:y+56,x:x+160] * (2 if y==1 else 1) * (2 if x==1 else 1)
               for y in range(3) for x in range(3))/16


def view_score(ref,live):
    # Use only the two outer scenery strips. Intersect each strip with
    # its shifted copy so the centre never enters either side of a match.
    # Preserve the saved 160x56 format for existing route references.
    ref,live=camera_smooth(ref)[:48],camera_smooth(live)[:48]
    best=(-1.,0)
    for dx in range(-34,35):
        scores=[]
        for lo,hi in ((0,48),(112,160)):
            a=max(lo,lo-dx)
            b=min(hi,hi-dx)
            x=ref[:,a:b]
            y=live[:,a+dx:b+dx]
            x=x-x.mean()
            y=y-y.mean()
            if min(x.std(),y.std())<5:
                break
            score=float((x*y).mean()/(x.std()*y.std()))
            if GAMESCOPE_MODE and x.shape[0]>=24:
                bands=[]
                for xb,yb in zip(np.array_split(x,4),np.array_split(y,4)):
                    xb=xb-xb.mean(); yb=yb-yb.mean()
                    if min(xb.std(),yb.std())>=4:
                        bands.append(float((xb*yb).mean()/(xb.std()*yb.std())))
                if len(bands)>=3:
                    score=.5*score+.5*float(np.median(bands))
            scores.append(score)
        if len(scores)==2:
            score=.65*min(scores)+.35*max(scores)
            if score>best[0]:
                best=score,dx
    return best


def zoom_camera_in(game):
    """Use the game's zoom-in key on its own display before sampling."""
    state.update(stage="Camera",status="Zooming in before alignment")
    game.hold("i",CAMERA_ZOOM_IN_SECONDS)
    wait(.5)
    game.check()


def zoom_camera_out(game):
    state.update(stage="Camera",status="Zooming back out")
    if CAMERA_ZOOM_OUT_SECONDS:
        game.hold("o",CAMERA_ZOOM_OUT_SECONDS)
    wait(.35)
    game.check()


def pitch_shift(ref,live):
    """Positive means the reference scenery lies lower in the current frame."""
    best=(-1.,0)
    for dy in range(-24,25):
        a,b=max(0,-dy),min(48,48-dy)
        scores=[]
        for left in (0,112):
            x=ref[a:b,left:left+48]
            y=live[a+dy:b+dy,left:left+48]
            x=x-x.mean()
            y=y-y.mean()
            if min(x.std(),y.std())<5:
                break
            scores.append(float((x*y).mean()/(x.std()*y.std())))
        if len(scores)==2:
            best=max(best,(min(scores),dy))
    return best


def pitch_drag(game,dy):
    game.check()
    proc=_camera_process
    if proc is not None:
        camera_command(["suspend",0,0],b"FREE")
    try:
        wait(MOUSE_UNLOCK_LEAD_SECONDS)
        verify_game_focus(game.window)
        cx,cy=reference_pixels(game.sct,(683,384))
        clear_tracker_click(cx,cy)
        xdo("mousemove",cx,cy,check=True,timeout=2)
        verify_game_focus(game.window)
        try:
            xdo("mousedown",3,check=True,timeout=2)
            wait(.055)
            while dy:
                wait(0)
                verify_game_focus(game.window)
                step=max(-64,min(64,dy))
                xdo("mousemove_relative","--",0,step,check=True,timeout=2)
                dy-=step
                wait(.035)
        finally:
            xdo("mouseup",3,check=True,timeout=2)
    finally:
        if proc is not None and proc is _camera_process and not stop.is_set():
            camera_command(["resume",0,0],b"READY")
    wait(.18)
    game.check()


def set_pitch(game,pixels):
    state.update(stage="Camera",status="Setting vertical camera angle")
    pitch_drag(game,-min(4096,max(512,2*pixels+128)))
    pitch_drag(game,pixels)


def pitch_limit(game,direction,measure=True):
    """Count only steps that visibly move the background, excluding overshoot."""
    previous=camera_sample(game)
    still=last_motion=0
    for distance in range(32,4096+97,32):
        pitch_drag(game,direction*32)
        current=camera_sample(game)
        delta=np.abs(current[:48]-previous[:48])
        sides=np.concatenate((delta[:,:48],delta[:,112:]),axis=1)
        if np.mean(sides>9)<.08:
            still+=1
        else:
            last_motion=distance
            still=0
        if still>=3:
            if measure and not 64<=last_motion<=4096:
                raise RuntimeError("No reliable tilt travel detected. Previous view retained.")
            return last_motion
        previous=current
    raise RuntimeError("Tilt limit not detected. Keep the mouse still and retry.")


def midpoint_from(game,span,bottom):
    sign=1 if bottom else -1
    pitch_drag(game,sign*(span+128))
    pitch_drag(game,-sign*(span//2))
    return camera_sample(game)


def calibrate_pitch(game):
    print("Measuring bottom and top tilt limits. Leave the mouse still.",flush=True)
    pitch_limit(game,1,False)
    up=pitch_limit(game,-1)
    down=pitch_limit(game,1)
    if abs(up-down)>64:
        raise RuntimeError("Tilt measurements disagree. Retry with detailed scenery.")
    # Last visible step may include up to 31 pixels beyond the stop.
    # Compare the two midpoint views to refine that coarse estimate.
    span=round((up+down)/2)-16
    for _ in range(4):
        if not 48<=span<=4096:
            break
        top_view=midpoint_from(game,span,False)
        bottom_view=midpoint_from(game,span,True)
        score,dy=pitch_shift(top_view,bottom_view)
        if score>=.80 and abs(dy)<=1:
            wait(.3)
            repeat=camera_sample(game)
            quality,offset=view_score(bottom_view,repeat)
            if quality>=.80 and abs(offset)<=1:
                print(f"Tilt range {span} pixels, midpoint {span//2}",flush=True)
                return span,repeat
            break
        if score<.60 or not dy:
            break
        # A positive shift means the two half-travels overlapped.
        pitch_drag(game,-8)
        confidence,step=pitch_shift(bottom_view,camera_sample(game))
        if confidence<.60 or step<=0:
            break
        span-=max(-48,min(48,round(8*dy/step)))
    raise RuntimeError("Could not verify tilt midpoint. Choose detailed scenery and retry.")


def restore_pitch(game):
    data=shared_camera_data()
    span=data.get("camera_span")
    if span is not None:
        if type(span) is not int or not 48<=span<=4096:
            raise RuntimeError("Invalid camera range. Save the camera view again.")
        state.update(stage="Camera",status="Setting tilt to midpoint")
        midpoint_from(game,span,True)
        camera_trace(f"Tilt midpoint: {span//2} of {span} pixels")
        return
    pitch=data.get("camera_pitch")
    if pitch is None:
        return
    if type(pitch) is not int or not 1<=pitch<=2048:
        raise RuntimeError("Invalid pitch calibration. Save the camera view again.")
    set_pitch(game,pitch)
    camera_trace(f"Legacy vertical calibration: {pitch} pixels")


def save_camera_view():
    start_exit_listener()
    route=load_route()
    if not any(set(keys)&set("wasd") for _,keys in route[0]):
        raise RuntimeError("Camera alignment needs a recorded WASD movement.")
    for n in range(COUNTDOWN,0,-1):
        print(f"Focus the game at the teleport destination. Saving view in {n}s",flush=True)
        wait(1)
    with capture_context() as sct:
        game=Game(sct)
        zoom_camera_in(game)
        try:
            span,ref=calibrate_pitch(game)
        finally:
            if not stop.is_set() and active_window()==game.window:
                zoom_camera_out(game)
        wait(0)
    write_camera_data({"camera_span":span,"camera_view":ref.astype("uint8").tolist()})


def camera_turn(game,direction,seconds):
    """Keep both key edges in one process so startup time cannot extend a tap."""
    game.check()
    key="Right" if direction>0 else "Left"
    game.action_held.add(key)
    try:
        xdo("keydown","--delay","0",key,"sleep",f"{seconds:.4f}",
            "keyup","--delay","0",key,check=True,timeout=3)
    except BaseException:
        xdo("keyup",key,check=False,timeout=2)
        raise
    finally:
        game.action_held.discard(key)


def camera_trace(message):
    # Only timing and match data. Keep the most recent alignment session.
    try:
        with (CONFIG/"camera-alignment.log").open("w" if message=="Start" else "a") as f:
            print(message,file=f)
    except OSError:
        pass


def align_camera(game,ref):
    camera_trace("Start")
    required_match=CAMERA_GAMESCOPE_MATCH if GAMESCOPE_MODE else CAMERA_MATCH
    camera_trace(f"Required match={required_match:.3f}")
    retry=False
    while True:
        zoom_camera_in(game)
        camera_trace("Zoom-in key completed")
        restore_pitch(game)
        state.update(stage="Camera",status="Checking saved camera view")
        stable=stalled=probes=overshoots=0
        last=None
        speed=600.
        limit=.025
        search=CAMERA_SEARCH_STEP
        reason="View not found. Check tilt and saved view."
        for attempt in range(CAMERA_TURN_LIMIT):
            if pause_requested.is_set():
                reason="Camera paused."
                break
            live=camera_sample(game)
            score,dx=view_score(ref,live)
            camera_trace(f"frame {attempt} match={score:.3f} offset={dx}")
            if pause_requested.is_set():
                reason="Camera paused."
                break
            if score>=required_match and abs(dx)<=CAMERA_TOLERANCE:
                stable+=1
                if stable==2:
                    zoom_camera_out(game)
                    state.update(stage="Traveling to egg" if MACRO_MODE=="hatch" else "Replaying route",status="Camera aligned")
                    camera_trace("Aligned")
                    return
                wait(.28)
                continue
            stable=0
            if last is not None:
                old,old_score,prior,key,seconds=last
                similarity,shift=view_score(prior,live)
                camera_trace(f"motion={shift} confidence={similarity:.3f}")
                if similarity>=.80 and shift==0:
                    stalled+=1
                else:
                    stalled=0
                if similarity>=.65 and abs(shift)>=1:
                    speed=max(80.,min(2400.,.25*speed+.75*abs(shift)/seconds))
                if score>=.56 and old_score>=.56 and old*dx<0:
                    overshoots+=1
                    limit=max(.003,min(limit,seconds*.45))
                    speed=max(speed,abs(old-dx)/seconds)
            if stalled>=6:
                reason="No turn detected. Check arrow keys."
                break
            if overshoots>=6:
                reason="Turns too large. Centre view manually."
                break
            if score>=.56 and abs(dx)>CAMERA_TOLERANCE:
                direction=1 if dx>0 else -1
                duration=min(limit,max(.003,abs(dx)*.52/speed))
                if stalled:
                    duration=min(.034,duration+.004*stalled)
            elif score>=.56:
                # Probe both sides of an uncertain centre instead of waiting
                # for five identical screenshots and immediately pausing.
                if probes>=5:
                    reason="Heading close. Check tilt and saved view."
                    break
                direction=(-1,1,1,-1,-1)[probes]
                duration=min(.030,.009+.004*stalled)
                probes+=1
            elif last is not None and last[1]>=.56:
                direction=-last[3]
                duration=max(.004,last[4]*.55)
                search=max(.014,search*.7)
            else:
                direction=-1 if retry else 1
                duration=min(search,max(.014,18/speed))
                if stalled:
                    duration=min(.06,duration+stalled*.006)
            # Short taps may be missed between game frames. Retry with
            # longer holds only until the image actually responds.
            if retry and last is None and score<.56:
                direction=-1
                duration=.050
            if stalled:
                duration=max(duration,min(.12,.018*2**(stalled-1)))
            label="Right" if direction>0 else "Left"
            state.update(status=f"Camera {label} • {score:.0%} match • {attempt+1}")
            camera_trace(f"{label} {duration*1000:.1f}ms")
            last=(dx,score,live,direction,duration)
            camera_turn(game,direction,duration)
            wait(CAMERA_SETTLE)
        camera_trace(reason)
        zoom_camera_out(game)
        if not overlay_running.is_set():
            raise RuntimeError(reason)
        unlock_camera()
        pause_requested.set()
        paused.set()
        state.update(stage="Paused",status=reason+" Resume to retry.")
        try:
            while pause_requested.is_set():
                wait(.1)
            wait(0)
            retry=True
            camera_trace("Resume")
            state.update(stage="Camera",status="Retrying camera alignment")
            if not GAMESCOPE_MODE:
                pause_focus_requested.set()
            game.check()
            lock_camera(game)
            wait(.35)
            game.check()
            xdo("keyup","Left","Right","i",check=True,timeout=3)
            camera_trace("Focus verified and camera keys released")
        finally:
            paused.clear()


def replay_route(game,route):
    try:
        if not (overlay_running.is_set() or getattr(game,"test_map_start",False)):
            lock_camera(game)
        return guarded_replay(game,route)
    finally:
        if not overlay_running.is_set():
            unlock_camera()


def guarded_replay(game,route):
    while True:
        try:
            result=replay_route_once(game,route)
            # A pause during the final settling delay must still be honoured.
            if overlay_running.is_set():
                pause_checkpoint(game)
            return result
        except FocusRestartNeeded:
            print("Restarting recorded route after pause.",flush=True)
            recovery_status("Restarting recorded route after pause")
            # The saved route begins from a consistent map teleport.
            game.check()


def map_prefix(timeline):
    # Consume only opening M events and one click, never movement keys.
    index=0
    while index<len(timeline):
        _,kind,value=timeline[index]
        if kind or set(value)-{"m"}:
            break
        index+=1
    anchor=(683,718)
    if index<len(timeline) and timeline[index][1]==1:
        anchor=timeline[index][2]
        index+=1
    return anchor,index


def nearby_green_button(im,anchor):
    # Prefer the recorded target; fall back to the bottom-centre Teleport button.
    target = _green_button_at(im, anchor)
    if target is not None:
        return target
    return _green_button_at(im, (683,718))


def _green_button_at(im,anchor):
    x,y=map(round,anchor)
    radius=max(1,round(MAP_SEARCH_RADIUS))
    left,top=max(0,x-radius-180),max(0,y-radius-88)
    area=im.convert("RGB").resize((1366,768)).crop((left,top,min(1366,x+radius+181),min(768,y+radius+89)))
    r,g,b=np.asarray(area,dtype=np.int16).transpose(2,0,1)
    mask=(g>=140)&(g-r>=27)&(g-b>=38)
    def groups(indices):
        return np.split(indices,np.flatnonzero(np.diff(indices)>3)+1)
    found=[]
    for rows in groups(np.flatnonzero(mask.sum(axis=1)>=18)):
        if not 12<=len(rows)<=88:
            continue
        a,z=int(rows[0]),int(rows[-1])+1
        for cols in groups(np.flatnonzero(mask[a:z].mean(axis=0)>.28)):
            if len(cols)<30:
                continue
            l,h=int(cols[0]),int(cols[-1])+1
            if not 1.15<=(h-l)/(z-a)<=8 or mask[a:z,l:h].mean()<.45:
                continue
            cx,cy=left+(l+h)//2,top+(a+z)//2
            distance=math.hypot(cx-x,cy-y)
            if distance<=MAP_SEARCH_RADIUS:
                found.append((distance,cx,cy))
    found.sort()
    if not found or (len(found)>1 and found[1][0]-found[0][0]<16):
        return None
    return found[0][1:]


def map_preview(im):
    return np.asarray(im.convert("RGB").resize((120,68)),dtype=np.int16)[10:58,24:96]


def map_key(game,attempt):
    game.check()
    unlock_camera()
    if GAMESCOPE_MODE:
        # active_window() in Gamescope tracks the drawable, not keyboard focus.
        # Target the verified inner display only, never the outer host window.
        if query("getwindowfocus","-f")!=str(game.window):
            xdo("windowfocus",game.window,check=True,timeout=3)
            wait(.12)
            game.check()
    if attempt==1:
        game.hold("m",.30)
    elif attempt==2:
        xdo("key","--clearmodifiers","--delay","120","m",check=True,timeout=3)
    else:
        game.hold("m",.16)


def overworld_selected(im):
    text=compact(read_text(im,(480,220,880,330),psm=6,white=True))
    return "theoverworld" in text


def map_panel_visible(im):
    # The map has a red close button in the upper-right and blue elevation
    # arrow near (956,208). Unlike Teleport, these remain on other pages.
    close=np.asarray(box_crop(im,(1190,72,1275,154)).convert("RGB"),dtype=np.int16)
    if close.size==0:
        return False
    r,g,b=close.transpose(2,0,1)
    red=(r>145)&(r-g>60)&(r-b>40)
    def blue_arrow(box):
        arrow=np.asarray(box_crop(im,box).convert("RGB"),dtype=np.int16)
        if not arrow.size:
            return False
        r,g,b=arrow.transpose(2,0,1)
        blue=(b>110)&(g>60)&(b-r>35)&(g-r>20)
        return blue.mean()>.08
    return red.mean()>.13 and (blue_arrow((925,172,990,244)) or blue_arrow((925,562,990,636)))


def scroll_map_down(game):
    # Scrolling needs ordinary mouse input, so remove the automatic shield
    # before sending wheel events to the verified game display.
    unlock_camera()
    wait(MOUSE_UNLOCK_LEAD_SECONDS)
    game.check()
    target=reference_pixels(game.sct,(850,440))
    clear_tracker_click(*target)
    verify_game_focus(game.window)
    xdo("mousemove",*target,"click","--repeat",str(MAIN_ISLAND_SCROLL_STEPS),
        "--delay","50","5",check=True,timeout=max(3,MAIN_ISLAND_SCROLL_STEPS*.05+2))
    wait(MAIN_ISLAND_SCROLL_SETTLE)


def teleport_main_island(game):
    anchor=(683,718)
    for attempt in range(MAIN_ISLAND_SCROLL_ATTEMPTS+1):
        pause_checkpoint(game)
        game.check()
        state.update(stage="Map",status=f"Finding The Overworld ({attempt}/{MAIN_ISLAND_SCROLL_ATTEMPTS})")
        frame=game.frame()
        if not map_panel_visible(frame):
            raise RuntimeError("Map closed while searching for The Overworld")
        selected=game.ocr_frame(overworld_selected)
        pause_checkpoint(game)
        if selected:
            # Do not use another island's green button. Confirm the label
            # again during the existing guarded click/retry process.
            target=nearby_green_button(game.frame(),anchor)
            if target is None:
                wait(MAP_CHECK_DELAY)
                target=nearby_green_button(game.frame(),anchor)
            if target is None:
                raise RuntimeError("The Overworld found but Teleport button not detected")
            state.update(status="Teleporting to The Overworld")
            lock_camera(game)
            retryable_click(game,None,anchor,target,verify_destination=overworld_selected)
            deadline=clock()+MAIN_ISLAND_TELEPORT_TIMEOUT
            while map_panel_visible(game.frame()):
                pause_checkpoint(game)
                if clock()>=deadline:
                    raise RuntimeError("Teleport map did not close — check Sober")
                wait(.25)
            wait(MAIN_ISLAND_TELEPORT_SETTLE)
            pause_checkpoint(game)
            game.check()
            return
        if attempt<MAIN_ISLAND_SCROLL_ATTEMPTS:
            state.update(status="Scrolling down to The Overworld")
            scroll_map_down(game)
    raise RuntimeError("The Overworld not recognised after scrolling down; check the map")


def open_route_map(game,timeline,main_island=False):
    anchor,count=map_prefix(timeline)
    if main_island:
        pause_checkpoint(game)
        # A pause/retry can leave the map open. Never toggle it closed.
        if map_panel_visible(game.frame()):
            teleport_main_island(game)
            return count
    unlock_camera()
    state.update(stage="Map",status="Opening map • mouse unlocked")
    wait(MAP_OPEN_DELAY)
    before=game.frame()
    baseline=map_preview(before)
    old=nearby_green_button(before,anchor)
    for attempt in range(1,MAP_TRIES+1):
        if main_island:
            pause_checkpoint(game)
        state.update(status=f"Opening map • M {attempt}/{MAP_TRIES}")
        map_key(game,attempt)
        wait(MAP_CHECK_DELAY)
        state.update(status="Checking for map button")
        changed=0
        map_changed=False
        for index in range(10):
            frame=game.frame()
            if main_island and map_panel_visible(frame):
                teleport_main_island(game)
                return count
            target=nearby_green_button(frame,anchor)
            difference=np.max(np.abs(map_preview(frame)-baseline),axis=2)
            different=float(np.mean(difference>35))>.18
            changed=changed+1 if different else 0
            map_changed=map_changed or changed>=3
            if not main_island and target and (not old or math.dist(old,target)>12):
                state.update(status="Restoring mouse lock")
                lock_camera(game)
                retryable_click(game,None,anchor,target)
                return count
            if index<9:
                wait(.14)
        if map_changed:
            if main_island:
                raise RuntimeError("Screen changed, but the island map was not recognised")
            raise RuntimeError(f"Screen changed but no new green map button near {anchor[0]:.0f}, {anchor[1]:.0f}")
    raise RuntimeError(f"No map detected after {MAP_TRIES} attempts. Check whether M opens it manually.")


def replay_route_once(game, route):
    events,duration,clicks=route
    held=set()
    game.route_held=held
    ref=camera_reference()
    timeline=sorted([(t,0,keys) for t,keys in events]+[(t,1,pos) for t,pos in clicks],
                    key=lambda action:(action[0],action[1]))
    try:
        state.update(stage="Traveling to egg" if MACRO_MODE=="hatch" else "Replaying route",status="Replaying keyboard + mouse" if clicks else "Replaying keyboard route")
        previous_t=0.
        previous_kind=None
        if overlay_running.is_set() or getattr(game,"test_map_start",False):
            count=open_route_map(game,timeline,main_island=MACRO_MODE=="repeat-route" and overlay_running.is_set())
            previous_t=timeline[count-1][0] if count else 0.
            previous_kind=1
            timeline=timeline[count:]
            state.update(stage="Traveling to egg" if MACRO_MODE=="hatch" else "Replaying route",status="Replaying saved route")
        def wait_gap(seconds,target=None):
            # Each pause starts AFTER the previous action has completed.
            # A user pause is safe only when no recorded keys are held.
            # Extend the timeline by the pause duration, preserving gaps.
            deadline=clock()+max(0.,seconds)
            while True:
                if not held and pause_requested.is_set():
                    before=clock()
                    pause_checkpoint(game)
                    deadline+=clock()-before
                if clock()>=deadline:
                    break
                deadline+=game.check()
                remaining=deadline-clock()
                if target is not None and remaining<=POINTER_SNAP_SECONDS:
                    return_route_pointer(target)
                    wait(min(.025,max(0.,deadline-clock())))
                else:
                    wait(min(.20,max(.001,remaining-(POINTER_SNAP_SECONDS if target is not None else 0.))))
        for t,kind,value in timeline:
            delay=max(0.,t-previous_t)
            extra=max(0.,ROUTE_CLICK_SETTLE) if previous_kind==1 and not held else 0.
            if kind==1 or delay+extra>=1.:
                print(f"Route pause: {delay:.2f}s recorded + {extra:.2f}s settle"
                      f" before {'click' if kind==1 else 'movement'}",flush=True)
            prepared=reference_pixels(game.sct,value) if kind==1 else None
            wait_gap(delay+extra,prepared if held else None)
            game.check()
            if kind==1:
                if not held:
                    wait_gap(ROUTE_MOUSE_PRECLICK_WAIT,prepared)
                retryable_click(game,prepared)
            else:
                keys=value
                if ref is not None and set(keys)&set("wasd"):
                    if held:
                        raise RuntimeError("Release recorded keys before camera alignment")
                    align_camera(game,ref)
                    ref=None
                    game.check()
                for key in sorted(held-keys,key=lambda k:(k in ROUTE_MODIFIERS,k)):
                    xdo("keyup",key,check=True,timeout=3)
                    held.remove(key)
                for key in sorted(keys-held,key=lambda k:(k not in ROUTE_MODIFIERS,k)):
                    held.add(key)
                    xdo("keydown",key,check=True,timeout=3)
            previous_t=t
            previous_kind=kind
        wait_gap(max(0.,duration-previous_t))
    finally:
        try:
            for key in sorted(held,key=lambda k:(k in ROUTE_MODIFIERS,k)):
                xdo("keyup",key,check=False,timeout=3)
        finally:
            game.route_held=set()
    wait(2)
    print("Route replay finished",flush=True)


class KeyState:
    """Poll only requested X11 key states, without grabbing keyboard input."""
    def __init__(self,keys,required=None,display_name=None):
        import ctypes as c
        self.lib=c.CDLL("libX11.so.6")
        lib=self.lib
        lib.XOpenDisplay.argtypes=[c.c_char_p]
        lib.XOpenDisplay.restype=c.c_void_p
        lib.XKeysymToKeycode.argtypes=[c.c_void_p,c.c_ulong]
        lib.XKeysymToKeycode.restype=c.c_ubyte
        lib.XStringToKeysym.argtypes=[c.c_char_p]
        lib.XStringToKeysym.restype=c.c_ulong
        lib.XQueryKeymap.argtypes=[c.c_void_p,c.c_void_p]
        lib.XCloseDisplay.argtypes=[c.c_void_p]
        self.display=lib.XOpenDisplay(display_name.encode() if display_name else None)
        if not self.display:
            raise RuntimeError("Key detection requires an X11 desktop")
        required=tuple(keys if required is None else required)
        self.codes={}
        used=set()
        skipped=[]
        # Resolve reserved/required keys first. Some keyboard layouts do not
        # expose every optional key or expose two names for one physical key.
        for k in dict.fromkeys((*required,*keys)):
            code=lib.XKeysymToKeycode(self.display,lib.XStringToKeysym(k.encode()))
            if code and code not in used:
                self.codes[k]=code
                used.add(code)
            elif k in required:
                self.close()
                raise RuntimeError("Could not find required keyboard key: "+k)
            else:
                skipped.append(k)
        if skipped:
            print("Unavailable or duplicate optional keys skipped: "+", ".join(skipped),flush=True)
        self.buf=(c.c_ubyte*32)()

    def pressed(self):
        self.lib.XQueryKeymap(self.display,self.buf)
        return {k for k,v in self.codes.items() if self.buf[v//8] & (1<<(v%8))}

    def close(self):
        if self.display:
            self.lib.XCloseDisplay(self.display)
            self.display=None

    def __enter__(self):
        return self

    def __exit__(self,*args):
        self.close()


def listen_for_exit():
    try:
        with KeyState((EXIT_KEY,)) as keys:
            # If the key is already held at startup, wait for release first.
            armed=EXIT_KEY not in keys.pressed()
            while not stop.wait(.02):
                pressed=EXIT_KEY in keys.pressed()
                if armed and pressed:
                    print("Exit key pressed (]); stopping macro",flush=True)
                    exit_requested.set()
                    stop.set()
                    return
                if not pressed:
                    armed=True
    except (OSError,RuntimeError) as e:
        print("Exit hotkey unavailable:",e,"— use Stop tracker or Ctrl+C.",flush=True)


def start_exit_listener():
    threading.Thread(target=listen_for_exit,daemon=True).start()


def record_route(sct):
    # Poll configured game controls only while recording in the focused game.
    if GAMESCOPE_MODE:
        window=focus()
        sct.monitors[MONITOR]=window_geometry(window)
    with KeyState((*ROUTE_KEYS,CAPTURE_KEY,EXIT_KEY),
                  required=(CAPTURE_KEY,EXIT_KEY,"w","a","s","d"),
                  display_name=TARGET_DISPLAY if GAMESCOPE_MODE else None) as keyboard:
        game=Game(sct)
        # Map teleport routes can begin from any in-game position.
        game.check()
        print(f"Recording! Use game keys normally. Hover a target and press {key_label(CAPTURE_KEY)} to record and click it.",flush=True)
        print(f"Release all keys and press {key_label(EXIT_KEY)} when you reach the egg. Do not type private text while recording.",flush=True)
        capture_was_down=CAPTURE_KEY in keyboard.pressed()
        start=clock()
        events=[]
        clicks=[]
        old=set()
        next_focus=0.
        while clock()-start<ROUTE_LIMIT:
            t=clock()-start
            if t>=next_focus:
                game.check()
                next_focus=t+.2
            keys=keyboard.pressed()
            t=clock()-start
            if EXIT_KEY in keys:
                game.check()
                break
            current=keys & set(ROUTE_KEYS)
            if current!=old:
                game.check()
                events.append([round(t,4),sorted(current)])
                old=current
            capture_down=CAPTURE_KEY in keys
            if capture_down and not capture_was_down:
                pos=capture_mouse_position(game)
                t=round(clock()-start,4)
                if t>ROUTE_LIMIT:
                    raise RuntimeError(f"Recording exceeded {ROUTE_LIMIT}s; previous route unchanged")
                click_reference(sct,game.window,pos)
                gap=t-(clicks[-1][0] if clicks else 0.)
                clicks.append([t,*pos])
                print(f"Captured click {len(clicks)} at ({pos[0]:.0f}, {pos[1]:.0f})"
                      f" • t={t:.2f}s • pause since previous click/start: {gap:.2f}s",flush=True)
            capture_was_down=capture_down
            wait(ROUTE_POLL_SECONDS)
        else:
            raise RuntimeError(f"Recording exceeded {ROUTE_LIMIT}s; previous route unchanged")
        duration=round(clock()-start,4)
        if not events and not clicks:
            raise RuntimeError("No game keys or clicks recorded")
        if duration>ROUTE_LIMIT:
            raise RuntimeError(f"Recording exceeded {ROUTE_LIMIT}s; previous route unchanged")
        events.append([duration,[]])
        save_route(events,duration,clicks)
        print(f"Saved route ({duration:.1f}s, {len(clicks)} mouse clicks): {ROUTE_FILE}",flush=True)


def wait_for_sober_window(process=None):
    deadline=clock()+LAUNCH_TIMEOUT
    last_log=-1
    while clock()<deadline:
        wait(0)
        window=choose_game_window()
        if window:
            try:
                title=query("getwindowname",window)
            except subprocess.SubprocessError:
                wait(.5)
                continue
            print(f"Found Sober window {window}: {title}",flush=True)
            return window
        if process is not None and process.poll() not in (None,0):
            raise RecoveryNeeded(f"Sober launch exited with status {process.returncode}; try opening Sober manually")
        remaining=max(0,int(deadline-clock()))
        state.update(status=f"Finding Sober window ({remaining}s)")
        if remaining//5!=last_log:
            last_log=remaining//5
            print(f"Waiting for Sober window ({remaining}s remaining)",flush=True)
        wait(1)
    raise RecoveryNeeded("Sober window was not found; check whether it launched")


def launcher_action(im):
    # Read the upper UI text once for initial classification. Only the
    # expected next stage is scanned after each click.
    lines=list(ocr_lines(im,(55,0 if GAMESCOPE_MODE else 35,1350,295)))
    pos=recent_screen(im,lines)
    if pos:
        return "recent",pos
    pos=join_screen(im,lines)
    if pos:
        return "join",pos
    if any("search" in compact(text) for text,_ in lines):
        pos=home_screen(im)
        if pos:
            return "home",pos
    pos=green_play(im)
    if pos:
        return "play",pos
    if spawned(im):
        return "game",None
    pos=home_screen(im)
    if pos:
        return "home",pos
    return None


def launcher_page(im):
    action=launcher_action(im)
    return action[0] if action else None


def await_launcher_page(sct,window):
    recovery_status("Recognising Sober screen")
    deadline=clock()+LAUNCH_TIMEOUT
    last_log=-1
    debug_saved=False
    while clock()<deadline:
        wait(0)
        if not window_present(window):
            replacement=choose_game_window()
            if not replacement:
                raise RecoveryNeeded("Sober closed during startup")
            window=replacement
            activate_game_window(window)
        verify_game_focus(window,"Focus changed during recovery; stopped")
        im=shot(sct)
        reason=disconnect_reason(im)
        if reason:
            wait(.7)
            verify_game_focus(window,"Focus changed during recovery; stopped")
            if disconnect_reason(shot(sct))==reason:
                if reason=="manual":
                    raise RuntimeError("Account or server restriction; check manually")
                raise Disconnected(window,"Disconnected while opening Sober")
        page=launcher_action(im)
        if page:
            print(f"Recognised Sober screen: {page[0]}",flush=True)
            return window,page
        remaining=max(0,int(deadline-clock()))
        state.update(status=f"Recognising Sober screen ({remaining}s)")
        if remaining//5!=last_log:
            last_log=remaining//5
            print(f"Waiting for Roblox home, BGSI page or loading screen ({remaining}s)",flush=True)
        if not debug_saved:
            save_recovery_debug(im,"Unrecognised Sober screen")
            print("If Search is visible, you may click it manually; recognition continues.",flush=True)
            debug_saved=True
        wait(LAUNCHER_POLL)
    save_recovery_debug(im,"Launcher recognition timed out")
    raise RuntimeError("Could not recognise Sober screen; stopped without another restart. Send recovery_screen.png.")


def restart_sober(sct,route):
    state["stage"]="Restarting game"
    recovery_status("Closing old Sober")
    # Only close the specific Sober Flatpak; never match/kill arbitrary processes.
    old=game_windows()
    if GAMESCOPE_MODE and sober_ids(x_tree(HOST_DISPLAY)):
        raise RuntimeError("Close the Sober instance on the normal desktop before Gamescope recovery")
    print("Old Sober window IDs:",old,flush=True)
    try:
        result=subprocess.run(["flatpak","kill",SOBER_APP],capture_output=True,text=True,timeout=15)
    except subprocess.TimeoutExpired as e:
        raise RuntimeError("Flatpak kill timed out; close Sober manually") from e
    if result.returncode:
        print(f"flatpak kill returned {result.returncode}: {result.stderr.strip()}",flush=True)
    deadline=clock()+15
    remaining=[w for w in old if window_present(w)]
    while remaining and clock()<deadline:
        state.update(status=f"Waiting for old Sober to close ({max(0,int(deadline-clock()))}s)")
        wait(1)
        remaining=[w for w in old if window_present(w)]
    if remaining:
        raise RuntimeError("Old Sober window did not close; use --test-rejoin or verify the Flatpak app ID")
    wait(.5)
    return launch_sober(sct,route)


def start_sober_process():
    state["stage"]="Launching game"
    recovery_status("Launching Sober Flatpak")
    command=["flatpak","run",SOBER_APP]
    if GAMESCOPE_MODE:
        if sober_ids(x_tree(HOST_DISPLAY)):
            raise RuntimeError("Close Sober on the normal desktop before using --gamescope")
        command=["gamescope","-w",str(GAMESCOPE_WIDTH),"-h",str(GAMESCOPE_HEIGHT),
                 "-W",str(GAMESCOPE_OUTPUT_WIDTH),"-H",str(GAMESCOPE_OUTPUT_HEIGHT),
                 "--","flatpak","run","--socket=x11","--nosocket=wayland",SOBER_APP]
    print("Running: "+" ".join(command),flush=True)
    # Detach Sober from the terminal, so its own logs cannot continue after
    # the macro exits. Macro status messages remain visible.
    process=subprocess.Popen(
        command,
        stdin=subprocess.DEVNULL,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL,
        start_new_session=True,close_fds=True,
    )
    return process


def launch_sober(sct,route):
    """Launch Sober without killing it, then follow the verified join flow."""
    window=wait_for_sober_window(start_sober_process())
    try:
        activate_game_window(window)
        window,page=await_launcher_page(sct,window)
        return rejoin_sober(sct,route,window,page)
    except Exception as error:
        loss=recovery_error(error,window)
        if loss is not None and loss is not error:
            raise loss from error
        raise


def open_sober_only():
    """Open the selected display for route recording, without joining or input."""
    window=choose_game_window()
    if not window:
        if not GAMESCOPE_MODE and discover_gamescope():
            raise RuntimeError("Close the existing Gamescope Sober before opening desktop Sober.")
        window=wait_for_sober_window(start_sober_process())
    activate_game_window(window)
    print("Sober is ready. Join BGSI manually, then record your route.",flush=True)


def rejoin_sober(sct,route,window,page):
    try:
        return rejoin_sober_steps(sct,route,window,page)
    except Exception as error:
        loss=recovery_error(error,window)
        if loss is not None and loss is not error:
            raise loss from error
        raise


def rejoin_sober_steps(sct,route,window,page):
    state["stage"]="Joining game"
    # Reuse the recognised position from the previous scan. No duplicate
    # scans between finding a target and clicking it.
    pos=None
    if isinstance(page,tuple):
        page,pos=page
    if page=="home":
        if pos is None:
            pos=await_screen(sct,window,home_screen,"Looking for Search label",15)
        recovery_status("Opening Roblox search")
        click_launcher(sct,window,pos)
        pos=await_screen(sct,window,recent_screen,"Checking first recent game",30)
        page="recent"
    if page=="recent":
        if pos is None:
            pos=await_screen(sct,window,recent_screen,"Checking first recent game",30)
        recovery_status("Clicking first recent game")
        click_launcher(sct,window,pos)
        # Retry the first tile if the Join page fails to appear and the
        # recent-game panel is still on screen. Join itself verifies BGSI.
        pos=await_screen(sct,window,join_screen,"Waiting for BGSI join button",45,retry_recent=True)
        page="join"
    if page=="join":
        if pos is None:
            pos=await_screen(sct,window,join_screen,"Waiting for BGSI join button",45)
        recovery_status(f"Clicking blue join button at {pos}")
        click_launcher(sct,window,pos)
        page,pos="play",None
    if page=="play":
        if pos is None:
            pos=await_screen(sct,window,green_play,"Waiting for green PLAY",LOAD_TIMEOUT)
        recovery_status("Clicking green PLAY")
        click_launcher(sct,window,pos)
        await_screen(sct,window,spawned,"Waiting for in-game HUD",LOAD_TIMEOUT)
    elif page!="game":
        raise RuntimeError("Unknown Roblox screen")
    recovery_status("BGSI loaded — replaying saved route")
    wait(3)
    game=Game(sct)
    replay_route(game,route)
    return game


def test_rejoin_open_sober(sct,route):
    window=choose_game_window()
    if window is None:
        raise RuntimeError("Open Sober before using --test-rejoin")
    activate_game_window(window)
    try:
        window,page=await_launcher_page(sct,window)
    except Disconnected as e:
        window=e.window
        page=leave_to_launcher(sct,window)
        if page is None:
            raise RuntimeError("Leave did not return to the launcher; try --test-relaunch")
    return rejoin_sober(sct,route,window,page)


def hatch_motion_image(im):
    """Central play area only; exclude most menus, leaderboard and desktop."""
    w,h=im.size
    crop=im.crop((round(w*.20),round(h*.16),round(w*.80),round(h*.82)))
    return np.asarray(crop.convert("RGB").resize((200,120),Image.Resampling.BILINEAR),dtype=np.int16)


def hatch_motion_fraction(before,after):
    return float(np.mean(np.max(np.abs(after-before),axis=2)>=HATCH_MOTION_PIXEL_DELTA))


class Game:
    def __init__(self,sct):
        self.sct = sct
        self.window = focus()
        ensure_host_cursor_control()
        if GAMESCOPE_MODE:
            ensure_gamescope_input_control()
        self.away = False
        self.away_distance = 0.0
        self.reposition_pending = False
        self.started = False
        self.route_held=set()
        self.action_held=set()
        self.focus_pause_serial=0
        self.next_anti_afk = clock() + ANTI_AFK_INTERVAL
        self.next_health = clock()

    def wait_for_desktop_focus(self):
        """Automatically suspend the input stream without stealing focus."""
        if not window_present(self.window):
            raise RecoveryNeeded("Sober window closed")
        previous_stage,previous_status=state["stage"],state["status"]
        started=clock()
        self.focus_pause_serial+=1
        keys=self.route_held | self.action_held
        # Release only keys the macro itself is holding. Do not issue any
        # new down events while another application is focused.
        for key in sorted(keys,key=lambda k:(k in ROUTE_MODIFIERS,k)):
            xdo("keyup",key,check=False,timeout=3)
        unlock_camera()
        focus_paused.set()
        state.update(stage="Paused",status="Paused — press Resume to continue",
                     focus_pause_started=started)
        print("Desktop focus lost; macro paused.",flush=True)
        try:
            while True:
                wait(0)
                if not window_present(self.window):
                    raise RecoveryNeeded("Sober closed while focus-paused")
                if pause_focus_requested.is_set():
                    pause_focus_requested.clear()
                    pause_requested.clear()
                    activate_game_window(self.window)
                    verify_game_focus(self.window)
                    lock_camera(self)
                    break
                wait(.15)
            wait(0)
            state.update(stage=previous_stage,status=previous_status)
            if MACRO_MODE!="hatch" or keys or camera_reference() is not None:
                # Never re-press partially held movement/action keys:
                # the interrupted route or calibration must start anew.
                raise FocusRestartNeeded("Focus lost while macro held keys")
            print("Resume pressed; macro resumed.",flush=True)
            return clock()-started
        finally:
            state["focus_pause_started"]=None
            focus_paused.clear()

    def check(self):
        wait(0)
        if _camera_process is not None and _camera_process.poll() is not None:
            camera_failure(_camera_process,"playback")
        # A click on the stats Pause/Resume button can deliberately refocus
        # desktop Sober. A normal focus change must never steal focus.
        if pause_focus_requested.is_set() and not GAMESCOPE_MODE:
            pause_focus_requested.clear()
            if not window_present(self.window):
                raise RecoveryNeeded("Sober closed while pausing or resuming")
            activate_game_window(self.window)
        elapsed=0.
        if not GAMESCOPE_MODE and overlay_running.is_set() and not cleanup.is_set():
            if active_window()!=self.window:
                elapsed=self.wait_for_desktop_focus()
        verify_game_focus(self.window)
        wait(0)
        return elapsed

    def ocr_frame(self,reader):
        """Retry only the current OCR reading after focus loss."""
        while True:
            im=self.frame()
            serial=self.focus_pause_serial
            previous=getattr(_ocr_context,"game",None)
            _ocr_context.game=self
            try:
                value=reader(im)
            except OCRFocusInterrupted:
                continue
            finally:
                _ocr_context.game=previous
            self.check()
            if serial==self.focus_pause_serial:
                return value

    def health(self):
        self.check()
        reason=self.ocr_frame(disconnect_reason)
        if reason:
            wait(.7)
            if self.ocr_frame(disconnect_reason)==reason:
                if reason=="manual":
                    raise RuntimeError("Account or server restriction; check manually")
                raise Disconnected(self.window)
        self.next_health=clock()+HEALTH_CHECK_INTERVAL

    def hold(self,key,seconds):
        self.check()
        print(f"Holding {key} for {seconds} seconds",flush=True)
        xdo("keydown",key,check=True,timeout=3)
        self.action_held.add(key)
        try:
            if key in ("Left","Right") and seconds<=.1:
                wait(seconds)
            elif not GAMESCOPE_MODE and overlay_running.is_set() and not cleanup.is_set():
                deadline=clock()+seconds
                while clock()<deadline:
                    wait(min(.1,max(0.,deadline-clock())))
                    deadline+=self.check()
            else:
                wait(seconds)
        finally:
            self.action_held.discard(key)
            xdo("keyup",key,check=True,timeout=3)

    def press(self,key):
        self.hold(key,KEY_HOLD)

    def back(self):
        if not self.away:
            state.update(status="Walking backwards")
            self.hold("s",BACKWARD_TIME)
            self.away = True
            self.away_distance = FORWARD_TIME
            self.started = False
            wait(HATCH_SETTLE_TIME)

    def forward(self):
        if self.away:
            state.update(status="Returning to egg")
            self.hold("w",self.away_distance or FORWARD_TIME)
            self.away = False
            self.away_distance = 0.0
            self.reposition_pending = False

    def scan(self):
        state["stage"]="Checking hatches"
        was_hatching=self.started
        if self.started:
            self.back()
        try:
            self.menu(True)
        except PetMenuOpenFailed:
            # Still close to the egg/animation? Move a further half second
            # backwards, wait for animations, and retry the verified F menu.
            state.update(status="My Pets did not open — stepping back again")
            self.hold("s",MENU_EXTRA_BACKWARD_TIME)
            self.away = True
            self.away_distance += MENU_EXTRA_BACKWARD_TIME
            self.started = False
            wait(HATCH_SETTLE_TIME)
            try:
                self.menu(True)
            except PetMenuOpenFailed as error:
                raise RouteRetryNeeded("My Pets still unavailable after an extra backward step") from error
            # Auto-hatch should re-find the egg visually on the next resume.
            # During initial E calibration, return the known distance first
            # so we do not start R and corrupt the E batch measurement.
            self.reposition_pending=was_hatching
        n,t = self.read()
        self.menu(False)
        return n,t

    def observe_hatch_motion(self,reference):
        deadline=clock()+HATCH_MOTION_SECONDS
        best=0.0
        while True:
            sample=hatch_motion_image(self.frame())
            best=max(best,hatch_motion_fraction(reference,sample))
            if clock()>=deadline:
                break
            wait(min(.12,max(0.0,deadline-clock())))
        print(f"Hatch-motion check: {best:.1%} changed (threshold {HATCH_MOTION_FRACTION:.0%})",flush=True)
        return best>=HATCH_MOTION_FRACTION

    def find_hatch_after_menu(self):
        """Return in short steps after an extra retreat, then visually test R."""
        self.reposition_pending=False
        state.update(stage="Checking hatches",status="Finding hatch position")
        self.hold("w",HATCH_REPOSITION_FORWARD)
        self.away=False
        self.away_distance=0.0
        for step in range(HATCH_REPOSITION_MAX_STEPS+1):
            if step:
                self.hold("w",HATCH_REPOSITION_STEP)
            wait(HATCH_MOTION_SETTLE)
            reference=hatch_motion_image(self.frame())
            # After the first attempt, see whether a delayed R activation
            # is already hatching before pressing the toggle again.
            if step:
                started_at=clock()
                if self.observe_hatch_motion(reference):
                    self.started=True
                    return started_at
                reference=hatch_motion_image(self.frame())
            self.started=True  # release/retreat safely even if the check fails
            self.press("r")
            started_at=clock()
            if self.observe_hatch_motion(reference):
                return started_at
            if AUTO_RECOVERY:
                self.health()
        raise RouteRetryNeeded("No hatch animation detected after repositioning")

    def auto(self):
        if self.reposition_pending:
            t=self.find_hatch_after_menu()
        else:
            self.forward()
            self.started = True
            self.press("r")
            t = clock()
        state.update(active=True,start=t,stamp=t,stage="Hatching",status="Auto-hatching")
        return t

    def wait_hatching(self, seconds):
        # All keyboard input stays on the same worker thread.
        # Defer Alt during calibration scans, movement and menu operations.
        deadline = (state["start"] if state["active"] and state["start"] is not None else clock()) + seconds
        while clock() < deadline:
            if pause_requested.is_set():
                return True  # caller will stop R and sync before acknowledging pause
            if self.check()>0:
                # The game may have continued auto-hatching while unfocused.
                # Reconcile promptly rather than treating the pause as a
                # failed hatch or a normal full calibration interval.
                return True
            now = clock()
            if AUTO_RECOVERY and now >= self.next_health:
                self.health()
                continue
            if now >= self.next_anti_afk and deadline - now > ANTI_AFK_HOLD + 0.5:
                self.hold(ANTI_AFK_KEY, ANTI_AFK_HOLD)
                self.next_anti_afk = clock() + ANTI_AFK_INTERVAL
            else:
                remaining = deadline - now
                until_alt = self.next_anti_afk - now
                delay=min(remaining, until_alt) if until_alt>0 else remaining
                if AUTO_RECOVERY:
                    delay=min(delay,max(0,self.next_health-now))
                wait(min(delay,.25 if not GAMESCOPE_MODE else 1.0))
        # Verify focus once more before freezing and starting the OCR scan.
        focus_waited=self.check()>0
        return pause_requested.is_set() or focus_waited

    def frame(self):
        self.check()
        return shot(self.sct)

    def menu(self,opened):
        action = "Opening" if opened else "Closing"
        for attempt in range(1, MENU_RETRIES + 1):
            if self.ocr_frame(visible) == opened:
                return
            state.update(status=f"{action} My Pets ({attempt}/{MENU_RETRIES})")
            self.press("f")
            wait(MENU_WAIT if opened else MENU_CLOSE_WAIT)
            if self.ocr_frame(visible) == opened:
                print(f"My Pets {'opened' if opened else 'closed'} successfully", flush=True)
                return
            print("F did not register, retrying", flush=True)
        if AUTO_RECOVERY:
            self.health()
        if opened:
            raise PetMenuOpenFailed(f"{action} My Pets failed after {MENU_RETRIES} attempts")
        raise RuntimeError(f"{action} My Pets failed after {MENU_RETRIES} attempts")

    def read(self):
        readings = []
        for _ in range(5):
            def reading(im):
                shown=visible(im)
                return shown,number(im) if shown else None,clock()
            shown,n,t=self.ocr_frame(reading)
            if not shown:
                if AUTO_RECOVERY:
                    self.health()
                raise RuntimeError("My Pets not visible")
            print("OCR:",n,flush=True)
            if n is not None:
                readings.append(n)
                if readings.count(n) >= 3:
                    return n,t
            wait(.2)
        raise RuntimeError("OCR readings disagree")


def freeze():
    if state["active"]:
        elapsed = max(0,clock()-state["start"])
        rate = state["rate"] or 0
        state.update(active=False,hatch_time=state["hatch_time"]+elapsed,
                     eggs=state["eggs"]+round(elapsed*rate),estimated=True)
        return elapsed
    return 0


def reported_eggs(snapshot,t):
    if snapshot.get("focus_pause_started") is not None:
        t=min(t,snapshot["focus_pause_started"])
    extrapolated=0
    if snapshot["active"] and snapshot["start"] is not None:
        extrapolated=round(max(0,t-snapshot["start"])*(snapshot["rate"] or 0))
    approximate=bool(snapshot["estimated"] or snapshot["active"]) and not snapshot["estimate_verified"]
    return snapshot["eggs"]+extrapolated,approximate


def publish(discord):
    t=clock()
    snapshot=state.copy()
    eggs,approximate=reported_eggs(snapshot,t)
    return discord.publish(eggs,snapshot["rate"] or 0,t,snapshot["batch"],estimated=approximate)


def pause_checkpoint(game,discord=None,at_egg=False):
    """Wait only after inputs have completed and auto-hatch is stopped."""
    if not pause_requested.is_set():
        return
    previous_stage,previous_status=state["stage"],state["status"]
    if at_egg and game is not None:
        # A completed counter scan already retreated; do not step back twice.
        game.back()
    unlock_camera()
    paused.set()
    state.update(stage="Paused",status="Paused — press Resume to continue")
    print("Macro paused; session statistics retained.",flush=True)
    if discord is not None:
        publish(discord)
    try:
        while pause_requested.is_set():
            wait(.2)
        wait(0)
        if game is not None:
            game.check()
            lock_camera(game)
            raise FocusRestartNeeded("Restart saved route and camera check after pause")
        state.update(stage=previous_stage,status=previous_status)
        print("Macro resumed.",flush=True)
        if discord is not None:
            publish(discord)
    finally:
        paused.clear()


def next_hatch_interval(session,initial=False):
    elapsed=session["early_elapsed"]
    if elapsed<EARLY_SYNC_DURATION-0.001:
        boundary=min(EARLY_SYNC_DURATION,(math.floor(elapsed/EARLY_SYNC+1e-6)+1)*EARLY_SYNC)
        return max(.01,boundary-elapsed)
    return CALIBRATION if initial else SYNC


def monitor_discord(discord):
    """Update from startup, even while joining or waiting for a recovery."""
    if not discord.url:
        return
    last_stage=None
    next_regular=clock()
    next_stage=clock()
    while not stop.is_set():
        now=clock()
        stage=state["stage"]
        if now>=next_regular or (stage!=last_stage and now>=next_stage):
            if publish(discord):
                last_stage=stage
                next_stage=now+DISCORD_STAGE_UPDATE_SECONDS
                if now>=next_regular:
                    next_regular=now+DISCORD_UPDATE_SECONDS
        if stop.wait(.5):
            return


def notify_game_loss(discord,loss,retrying):
    if discord is None:
        return
    if isinstance(loss,Disconnected):
        title="Game disconnected"
    else:
        title="Game crashed or became unavailable"
    if retrying:
        discord.alert(title+" — recovering","Rejoining BGSI and replaying the selected route.")
    else:
        discord.alert(title+" — stopped","Automatic recovery cannot continue; check Sober manually.")


def reconcile(session,count):
    if session["base"] is None:
        session["base"]=count
    if session["last"] is not None and count<session["last"]:
        raise RuntimeError("Egg count decreased; verify counter manually")
    session["last"]=count
    state.update(eggs=count-session["base"],estimated=False)


def run(game,discord,session):
    lock_camera(game)
    state["stage"]="Checking hatches"
    pause_checkpoint(game,discord)
    if AUTO_RECOVERY:
        game.health()
    base,_ = game.scan()
    reconcile(session,base)
    for attempt in range(1,4):
        pause_checkpoint(game,discord)
        game.forward()
        state.update(status=f"Testing E ({attempt}/3)")
        game.press("e")
        wait(SINGLE_BATCH_WAIT)
        count,_ = game.scan()
        batch = count-base
        if not 0<=batch<=MAX_BATCH:
            raise RuntimeError("Unexpected batch size")
        if batch:
            break
    else:
        if AUTO_RECOVERY:
            game.health()
        reconcile(session,count)
        pause_checkpoint(game,discord)
        raise RouteRetryNeeded("No eggs hatched after 3 E-key tests")
    reconcile(session,count)
    state.update(batch=batch,status=f"Batch {batch} • starting R")
    prev=count
    interval=next_hatch_interval(session,initial=True)
    calibrating=True
    while True:
        pause_checkpoint(game,discord,at_egg=True)
        game.auto()
        interrupted=game.wait_hatching(interval)
        previous_rate=state["rate"]
        elapsed=freeze()
        predicted=state["eggs"]
        state.update(stage="Checking hatches",status="Synchronising")
        n,t=game.scan()
        delta=n-prev
        if interrupted and delta==0:
            # A short pause may happen before the first hatch animation.
            reconcile(session,n)
            state.update(hatch_time=max(0.0,state["hatch_time"]-elapsed))
            pause_checkpoint(game,discord,at_egg=True)
            interval=next_hatch_interval(session,initial=calibrating)
            continue
        if n==prev and elapsed>0:
            reconcile(session,n)
            state.update(hatch_time=max(0.0,state["hatch_time"]-elapsed),rate=None,estimate_verified=False)
            if AUTO_RECOVERY:
                game.health()
            raise RouteRetryNeeded("Egg count unchanged during auto-hatch")
        if elapsed<=0 or not 0<delta<=MAX_BATCH*(1+10*(elapsed+BACKWARD_TIME+HATCH_SETTLE_TIME)):
            if AUTO_RECOVERY:
                game.health()
            raise RuntimeError("Check R or egg counter")
        rate=delta/elapsed
        reconcile(session,n)
        # Include the first calibration interval in the three-minute total.
        # Partial pause checks advance the schedule only by actual hatch time.
        session["early_elapsed"]+=min(interval,elapsed) if interrupted else interval
        if session["early_elapsed"]>=EARLY_SYNC_DURATION-0.001 and not interrupted:
            state["estimate_verified"]=previous_rate is not None and predicted==state["eggs"]
            print(f"Estimate verification: predicted {predicted:,}, actual {state['eggs']:,} "
                  f"({'matched' if state['estimate_verified'] else 'not matched'})",flush=True)
        elif predicted!=state["eggs"]:
            state["estimate_verified"]=False
        session["route_retries"]=0
        # A short partial interval is noisy; retain the last reliable rate
        # when it exists. The next full interval recalibrates it.
        state.update(rate=previous_rate if interrupted else rate,
                     status=f"Synchronised • batch {batch}")
        if calibrating and not interrupted:
            publish(discord)
            calibrating=False
        prev=n
        pause_checkpoint(game,discord,at_egg=True)
        interval=next_hatch_interval(session)


def retry_saved_route(game,route,attempt):
    """Retry in the same verified BGSI client; the route teleports from any spawn."""
    state["stage"]="Retrying route"
    recovery_status(f"Route retry {attempt}/{ROUTE_RETRY_ATTEMPTS} — verifying BGSI")
    wait(ROUTE_RETRY_WAIT)
    game.health()
    # Normally scan() has already closed My Pets and stopped auto-hatch.
    # Handle a late menu input only when the menu is actually detected.
    if game.started:
        game.back()
    if visible(game.frame()):
        game.menu(False)
    deadline=clock()+ROUTE_RETRY_HUD_TIMEOUT
    while True:
        game.health()
        im=game.frame()
        if spawned(im) and not visible(im):
            break
        if clock()>=deadline:
            raise RuntimeError("Could not verify the normal BGSI screen for route retry; check Sober manually")
        wait(1)
    recovery_status(f"Route retry {attempt}/{ROUTE_RETRY_ATTEMPTS} — replaying {ROUTE_NAME} from the beginning")
    fresh=Game(game.sct)
    replay_route(fresh,route)
    return fresh


def recover(sct,route,disconnect_window=None):
    return recover_attempts(sct,route,disconnect_window)


def recover_attempts(sct,route,disconnect_window=None):
    for attempt in range(1,RECOVERY_ATTEMPTS+1):
        wait(0)
        state.update(stage="Recovering game",status=f"Recovery {attempt}/{RECOVERY_ATTEMPTS}")
        try:
            page=leave_to_launcher(sct,disconnect_window) if disconnect_window else None
            if page:
                game=rejoin_sober(sct,route,disconnect_window,page)
            else:
                game=restart_sober(sct,route)
            state["recoveries"]+=1
            return game
        except Exception as error:
            loss=recovery_error(error,disconnect_window)
            if loss is None:
                raise  # Don't retry a healthy game on focus/account/recognition errors.
            disconnect_window=loss.window if isinstance(loss,Disconnected) else None
            print("Recovery attempt failed:",loss,flush=True)
            if attempt==RECOVERY_ATTEMPTS:
                raise RuntimeError(f"Recovery failed after {RECOVERY_ATTEMPTS} attempts: {loss}") from error
            recovery_status(f"Recovery attempt {attempt} failed — retrying in {RECOVERY_RETRY_WAIT}s")
            wait(RECOVERY_RETRY_WAIT)


def join_at_start(sct,route,discord=None,allow_launch=True):
    """Use the same launcher and route as recovery, without restarting a healthy client."""
    state["stage"]="Joining game"
    recovery_status("Auto-join: starting")
    window=None
    try:
        window=choose_game_window()
        if window is None:
            if not allow_launch:
                raise RuntimeError("Sober is not open on the selected display. Use Launch Sober and Start.")
            return launch_sober(sct,route)
        activate_game_window(window)
        window,page=await_launcher_page(sct,window)
        return rejoin_sober(sct,route,window,page)
    except Exception as error:
        # Startup itself is not counted as a recovery. If a real
        # disconnect or crash occurs while joining, use normal recovery.
        loss=recovery_error(error,window)
        if loss is None:
            raise
        notify_game_loss(discord,loss,AUTO_RECOVERY)
        if not AUTO_RECOVERY:
            raise
        print("Connection lost during auto-join:",loss,flush=True)
        return recover_attempts(sct,route,loss.window if isinstance(loss,Disconnected) else None)


def worker(demo,auto_join=AUTO_JOIN_ON_START,allow_launch=True):
    game=None
    discord=None
    try:
        if demo:
            t=clock()
            state.update(start=t,eggs=2000,stamp=t,rate=16,active=True,hatch_time=125,stage="Hatching",status="Demo • simulated")
            while not stop.wait(.1):
                if pause_requested.is_set():
                    freeze()
                    pause_checkpoint(None)
                    t=clock()
                    state.update(start=t,stamp=t,active=True)
            return
        import mss
        route=optional_route()
        if MACRO_MODE!="hatch" and route is None:
            raise RuntimeError(f"{MACRO_MODES[MACRO_MODE][0]} needs a saved route: {ROUTE_NAME}. Record it first.")
        if auto_join and route is None:
            raise RuntimeError(f"Auto-join needs a saved route: {ROUTE_NAME}. Record it first, or start at the egg.")
        # Route-only modes deliberately do not initialise the hatch tracker
        # or its Discord egg-reporting worker.
        if MACRO_MODE=="hatch":
            discord=Discord()
        if AUTO_RECOVERY and route is None:
            print("No recorded route: automatic recovery disabled until --record",flush=True)
        state["stage"]="Joining game" if auto_join else "Waiting for game"
        if discord is not None and discord.url:
            threading.Thread(target=monitor_discord,args=(discord,),daemon=True).start()
        if not auto_join:
            for i in range(AT_EGG_COUNTDOWN,0,-1):
                state.update(status=f"Focus Sober • {i}s")
                wait(1)
        session=dict(base=None,last=None,early_elapsed=0,route_retries=0)
        with capture_context() as sct:
            game=join_at_start(sct,route,discord,allow_launch=allow_launch) if auto_join else Game(sct)
            if MACRO_MODE!="hatch":
                if not auto_join:
                    replay_route(game,route)
                # Joining/recovery already replays the selected route.
                while True:
                    state["completed_routes"]+=1
                    if MACRO_MODE!="repeat-route":
                        break
                    state.update(stage="Repeating route",status=f"Pass {state['completed_routes']} complete — restarting")
                    print(f"Route pass {state['completed_routes']} complete",flush=True)
                    try:
                        # Each replay uses the main island map reset and camera check.
                        replay_route(game,route)
                    except Exception as error:
                        loss=recovery_error(error,game.window)
                        if loss is None or not AUTO_RECOVERY:
                            raise
                        unlock_camera()
                        game=recover(sct,route,loss.window if isinstance(loss,Disconnected) else None)
                state.update(stage="Complete",status="Route complete — Sober left open")
                print(f"{MACRO_MODES[MACRO_MODE][0]} finished: {ROUTE_NAME}",flush=True)
                return
            pending_replay=False
            while True:
                try:
                    # Keep replay inside the same exception handler so a
                    # genuine disconnect during a retry uses normal recovery.
                    if pending_replay:
                        game=retry_saved_route(game,route,session["route_retries"])
                        pending_replay=False
                    run(game,discord,session)
                except FocusRestartNeeded:
                    freeze()
                    if route is None:
                        raise RuntimeError("Cannot resume without a saved route. Record a route and restart.")
                    state.update(rate=None,batch=0,estimate_verified=False,
                                 stage="Restarting route",status="Restarting macro after pause")
                    session["early_elapsed"]=0
                    pending_replay=True
                except RouteRetryNeeded as error:
                    if not AUTO_RECOVERY:
                        discord.alert("No hatches — stopped","Automatic recovery is disabled.")
                        raise RuntimeError(f"{error}; automatic recovery is disabled") from error
                    if route is None:
                        discord.alert("No hatches — stopped","No recorded route is available to retry.")
                        raise RuntimeError(f"{error}; no saved route to retry. Record a route first.") from error
                    if session["route_retries"]>=ROUTE_RETRY_ATTEMPTS:
                        discord.alert("No hatches — retry limit reached",f"Still no eggs after {ROUTE_RETRY_ATTEMPTS} route retries. Check the selected route.")
                        raise RuntimeError(f"No hatches after {ROUTE_RETRY_ATTEMPTS} route retries. Check the route/egg manually.") from error
                    session["route_retries"]+=1
                    freeze()
                    state.update(rate=None,batch=0,estimate_verified=False,stage="Retrying route",status=f"No hatches — retrying route {session['route_retries']}/{ROUTE_RETRY_ATTEMPTS}")
                    print(f"{error}. Replaying {ROUTE_NAME} from the start ({session['route_retries']}/{ROUTE_RETRY_ATTEMPTS}); not restarting Sober.",flush=True)
                    discord.alert("Hatch check failed — retrying route",f"{error}. Replaying from the beginning (attempt {session['route_retries']}/{ROUTE_RETRY_ATTEMPTS}).")
                    publish(discord)
                    pending_replay=True
                except Exception as error:
                    # A crash can occur between check() and Xdotool/OCR. If
                    # the tracked window is gone, use the same recovery path.
                    loss=recovery_error(error,game.window)
                    if loss is None:
                        raise
                    freeze()
                    print("Connection lost:",loss,flush=True)
                    game=None
                    notify_game_loss(discord,loss,AUTO_RECOVERY and route is not None)
                    if not AUTO_RECOVERY:
                        raise RuntimeError("Game lost; automatic recovery is disabled") from error
                    if route is None:
                        raise RuntimeError("Game lost; record a recovery route first") from error
                    state.update(stage="Recovering game",status="Recovering • hatching paused",estimate_verified=False)
                    publish(discord)
                    unlock_camera()
                    game=recover(sct,route,loss.window if isinstance(loss,Disconnected) else None)
                    pending_replay=False  # full recovery already replayed the selected route
                    recovery_status("Sober recovered — resuming tracking")
    except InterruptedError:
        state.update(stage="Stopping",status="Stopping")
    except Exception as e:
        reason=str(e) if isinstance(e,RuntimeError) else type(e).__name__
        print("Tracker stopped:",reason,flush=True)
        state.update(stage="Stopped — check macro",status=reason)
    finally:
        unlock_camera()
        paused.clear()
        focus_paused.clear()
        state["focus_pause_started"]=None
        pause_requested.clear()
        pause_focus_requested.clear()
        freeze()
        stop.set()
        if game and game.started:
            cleanup.set()
            try:
                game.back()
            except Exception:
                state.update(status="Check auto-hatch manually")
        if discord:
            if state["stage"]!="Stopped — check macro":
                state["stage"]="Stopped"
            publish(discord)
            discord.close()


def test_disconnect_popup(sct,route):
    # This test must NEVER start by closing a healthy client. It waits for
    # the same two confirmed disconnect readings used in live recovery.
    game=Game(sct)
    recovery_status("Waiting for a real disconnect popup")
    deadline=clock()+DISCONNECT_TEST_TIMEOUT
    last_log=-1
    while clock()<deadline:
        wait(0)
        if not window_present(game.window):
            raise RuntimeError("Sober closed before a popup appeared; no restart was attempted")
        if active_window()!=game.window:
            state.update(status="Focus Sober to check disconnect popup")
            wait(.5)
            continue
        reason=disconnect_reason(game.frame())
        if reason:
            wait(.7)
            if active_window()==game.window and disconnect_reason(game.frame())==reason:
                if reason=="manual":
                    raise RuntimeError("Account or server restriction; check manually")
                recovery_status("Real disconnect popup confirmed")
                return recover(sct,route,game.window)
        remaining=max(0,int(deadline-clock()))
        state.update(status=f"Waiting for disconnect popup ({remaining}s)")
        if remaining//10!=last_log:
            last_log=remaining//10
            print(f"No confirmed disconnect yet ({remaining}s remaining); client will not be closed",flush=True)
        wait(2)
    raise RuntimeError("No disconnect popup detected; no restart was attempted")


def recovery_cli(mode):
    import mss
    if mode=="setup":
        for command in ("flatpak","xdotool","tesseract"):
            import shutil
            if not shutil.which(command):
                raise RuntimeError("Missing command: "+command)
        subprocess.run(["flatpak","info",SOBER_APP],check=True,
                       stdout=subprocess.DEVNULL,timeout=10)
        print("Sober Flatpak and required commands found.")
        print("1. Start anywhere in BGSI; run --record. Use the map to teleport, then reach the egg. [ captures/clicks; ] saves.")
        print("2. Start anywhere in BGSI with the normal post-join menu state; run --test-route.")
        print("3. Run --test-recovery to wait for a real disconnect popup. --test-rejoin starts from an open Sober launcher. --test-relaunch intentionally restarts Sober.")
        print("4. Edit recorded timings with --edit-route. Normal startup joins BGSI and replays the route; use --at-egg to skip auto-join.")
        return
    route=None if mode=="record" else load_route()
    if mode!="record":
        start_exit_listener()
    if mode=="test-recovery":
        print("This test waits for a genuine disconnect popup before doing anything. Restore internet and focus Sober.",flush=True)
    elif mode=="test-relaunch":
        print("This test intentionally closes and relaunches Sober.",flush=True)
    elif mode=="test-rejoin":
        print("This test joins from the already open Sober window without restarting it.",flush=True)
    else:
        print("Begin anywhere in BGSI. Focus the game during the countdown.",flush=True)
    for i in range(COUNTDOWN,0,-1):
        print(f"Starting in {i}s",flush=True)
        wait(1)
    with capture_context() as sct:
        if mode=="record":
            record_route(sct)
        elif mode=="test-route":
            game=Game(sct)
            game.test_map_start=True
            game.check()
            replay_route(game,route)
        elif mode=="test-rejoin":
            test_rejoin_open_sober(sct,route)
        elif mode=="test-recovery":
            test_disconnect_popup(sct,route)
        else:
            recover(sct,route)
        print("Success. Route recording or replay finished.",flush=True)


def set_gui_font(root):
    from tkinter import font
    family = "Inter" if "Inter" in font.families(root) else "DejaVu Sans"
    for name in font.names(root):
        font.nametofont(name, root=root).configure(family=family)
    root.option_add("*Font", (family, 10))


def overlay(demo,auto_join=AUTO_JOIN_ON_START,allow_launch=True):
    root = tk.Tk(screenName=HOST_DISPLAY or None)
    root.withdraw()
    set_gui_font(root)
    # Bypass XFWM fullscreen stacking and focus-on-map rules.
    root.overrideredirect(True)
    root.title("BGSI Tracker" if MACRO_MODE=="hatch" else "BGSI "+MACRO_MODES[MACRO_MODE][0])
    root.attributes("-topmost", True)
    root.geometry("320x290"+POSITION)
    root.minsize(320,290)
    root.resizable(True,True)
    root.configure(bg="#191f29")

    def label(text,size,colour,**pack):
        item = tk.Label(root,text=text,font=("Inter",size,"bold"),
                        bg="#191f29",fg=colour,justify="center")
        item.pack(fill="x",padx=12,**pack)
        return item

    status = label("Starting",11,"#58e1c4",pady=(12,5))
    stats = tk.Frame(root,bg="#191f29")
    stats.pack(fill="both",expand=True,padx=20,pady=3)
    values=[]
    headings=("Eggs hatched", "Eggs / second", "Hatching time", "Batch size") if MACRO_MODE=="hatch" else ()
    if not headings:
        tk.Label(stats,text=MACRO_MODES[MACRO_MODE][0],bg="#191f29",fg="#edf3fa",
                 font=("Inter",18,"bold")).pack(pady=(16,8))
        tk.Label(stats,text=ROUTE_NAME,bg="#191f29",fg="#9daabb",
                 font=("Inter",11),wraplength=260).pack()
    for i, heading in enumerate(headings):
        stats.columnconfigure(i%2,weight=1)
        stats.rowconfigure(i//2,weight=1)
        cell=tk.Frame(stats,bg="#191f29")
        cell.grid(row=i//2,column=i%2,sticky="nsew",padx=5,pady=2)
        tk.Label(cell,text=heading,bg="#191f29",fg="#9daabb",font=("Inter",10),anchor="w").pack(fill="x")
        value=tk.Label(cell,text="—",bg="#191f29",fg="#edf3fa",font=("Inter",20,"bold"),anchor="w")
        value.pack(fill="x")
        values.append(value)
    info = label("",9,"#b2c6dc",pady=4)
    buttons=tk.Frame(root,bg="#191f29")
    buttons.pack(pady=(2,8))
    def toggle_pause():
        if click_retry_label:
            click_retry.set()
            return
        if stop.is_set():
            return
        if focus_paused.is_set():
            # Explicit Resume while focus-paused is allowed to activate Sober.
            pause_focus_requested.set()
            return
        if not GAMESCOPE_MODE:
            pause_focus_requested.set()
        if pause_requested.is_set():
            pause_requested.clear()
        else:
            pause_requested.set()
    pause_button=tk.Button(buttons,text="Pause",command=toggle_pause,bg="#293342",fg="#e9edf4",activebackground="#354357",activeforeground="white",relief="flat",padx=12,pady=6)
    pause_button.pack(side="left",padx=4)
    button=tk.Button(buttons,text=f"Stop ({key_label(EXIT_KEY)})",command=stop.set,bg="#293342",fg="#e9edf4",activebackground="#354357",activeforeground="white",relief="flat",padx=10,pady=6)
    button.pack(side="left",padx=4)

    def fit(event):
        if event.widget is not root:
            return
        scale=max(.9,min(event.width/390,event.height/310,1.7))
        status.config(wraplength=max(200,event.width-24),
                      font=("Inter",round(11*scale),"bold"))
        for value in values:
            value.config(font=("Inter",round(20*scale),"bold"))
        info.config(font=("Inter",round(9*scale),"bold"))

    root.bind("<Configure>",fit)

    # The close button requests an orderly macro stop, rather than destroying
    # the window before held keys, hatching and Discord cleanup finish.
    def close_window():
        exit_requested.set()
        stop.set()
        button.config(text="Stopping…",state="disabled")

    root.protocol("WM_DELETE_WINDOW",close_window)
    bar=tk.Frame(root,bg="#252e3c")
    bar.pack(before=status,fill="x")
    title=tk.Label(bar,text="BGSI Tracker" if MACRO_MODE=="hatch" else "BGSI Route Runner",bg="#252e3c",fg="#edf3fa",
                   font=("Inter",10,"bold"),cursor="fleur",anchor="w",padx=10)
    title.pack(side="left",fill="x",expand=True)
    tk.Button(bar,text="×",command=close_window,bg="#252e3c",fg="white",
              relief="flat",bd=0,padx=10,takefocus=False).pack(side="right")
    drag=[0,0]
    def start_drag(e):
        drag[:]=[e.x_root-root.winfo_rootx(),e.y_root-root.winfo_rooty()]
    def move(e):
        root.geometry(f"+{max(0,e.x_root-drag[0])}+{max(0,e.y_root-drag[1])}")
    title.bind("<Button-1>",start_drag)
    title.bind("<B1-Motion>",move)
    grip=tk.Label(root,text="◢",cursor="bottom_right_corner",bg="#191f29",fg="#9daabb")
    grip.place(relx=1,rely=1,anchor="se")
    def resize(e):
        root.geometry(f"{max(320,e.x_root-root.winfo_rootx()+5)}x{max(290,e.y_root-root.winfo_rooty()+5)}")
    grip.bind("<B1-Motion>",resize)

    def show_without_focus():
        root.deiconify()
        root.update_idletasks()
        root.lift()

    def covers(x,y):
        return (root.winfo_rootx()-5<=x<root.winfo_rootx()+root.winfo_width()+5 and
                root.winfo_rooty()-5<=y<root.winfo_rooty()+root.winfo_height()+5)

    def maintain():
        while not tracker_clicks.empty():
            x,y,done,result=tracker_clicks.get()
            try:
                result.append(not covers(x,y))
            finally:
                done.set()
        root.after(25,maintain)

    def tick():
        root.lift()
        if stop.is_set():
            pause_button.config(state="disabled")
            if not thread.is_alive():
                if exit_requested.is_set():
                    root.destroy()
                    return
                button.config(text="Close",command=root.destroy,state="normal")
            elif exit_requested.is_set():
                button.config(text="Stopping…",state="disabled")
        s = state.copy()
        t = s["end"] or clock()
        rate = s["rate"]
        total,approximate=reported_eggs(s,t)
        speed = "—" if rate is None else f"{rate:.2f}"
        if not stop.is_set():
            pause_button.config(text=click_retry_label or ("Resume" if paused.is_set() or focus_paused.is_set() else "Cancel pause" if pause_requested.is_set() else "Pause"))
        status.config(text="Pausing after current action…" if pause_requested.is_set() and not paused.is_set() and not focus_paused.is_set() and not stop.is_set() else s["status"])
        for value, text in zip(values,(f"{'~' if approximate else ''}{total:,}",speed,duration(t),str(s["batch"]))):
            value.config(text=text)
        proc=_camera_process
        limited=proc is not None and (CONFIG/f"camera-busy-{proc.pid}").exists()
        info.config(text="Pointer busy • Reduced camera protection" if limited else
                    (f"Discord {s['discord']} • Restarts {s['recoveries']}" if MACRO_MODE=="hatch" else
                     f"Passes {s['completed_routes']} • Restarts {s['recoveries']}"),
                    fg="#ffca73" if limited else "#b2c6dc")
        root.after(200,tick)
    print(f"Press {key_label(EXIT_KEY)} to stop and exit the macro.",flush=True)
    show_without_focus()
    maintain()
    overlay_running.set()
    start_exit_listener()
    thread = threading.Thread(target=worker,args=(demo,auto_join,allow_launch),daemon=True)
    thread.start()
    try:
        tick()
        root.mainloop()
    finally:
        overlay_running.clear()
        stop.set()
        thread.join(2)




# ----- Graphical route editor (Tkinter; uses the same route format and playback) -----
@dataclass(frozen=True)
class RouteClip:
    id: str
    kind: str  # "key" or "click"
    start: float
    end: float
    key: str = ""
    x: float = 0.
    y: float = 0.


def new_clip(kind,start,end,key="",x=0.,y=0.):
    return RouteClip(uuid.uuid4().hex,kind,round(start,4),round(end,4),key,x,y)


def route_to_clips(route):
    events,length,clicks=route
    active={}
    clips=[]
    for t,keys in events:
        for k in sorted(active.keys()-keys):
            start=active.pop(k)
            if t>start:
                clips.append(new_clip("key",start,t,k))
        for k in sorted(keys-active.keys()):
            active[k]=t
    for k,start in active.items():
        if length>start:
            clips.append(new_clip("key",start,length,k))
    for t,(x,y) in clicks:
        clips.append(new_clip("click",t,t,x=x,y=y))
    return clips,round(length,4)


def validate_clips(clips,length,allow_empty=False):
    if not math.isfinite(length) or not 0<length<=ROUTE_LIMIT:
        raise ValueError(f"Route duration must be between 0 and {ROUTE_LIMIT} seconds.")
    if not clips and not allow_empty:
        raise ValueError("The route has no actions.")
    seen=set()
    by_key={}
    for c in clips:
        if c.id in seen or not (0<=c.start<=c.end<=length+1e-8):
            raise ValueError("An action is outside the route duration.")
        seen.add(c.id)
        if c.kind=="key":
            if c.key not in ROUTE_KEYS or c.end-c.start<0.00009:
                raise ValueError("Key holds must use a supported key and have a positive duration.")
            by_key.setdefault(c.key,[]).append(c)
        elif c.kind=="click":
            if c.end!=c.start or not (0<=c.x<1366 and 0<=c.y<768):
                raise ValueError("Click coordinates must be inside the 1366 × 768 reference screen.")
        else:
            raise ValueError("Unknown route action.")
    for k,holds in by_key.items():
        holds.sort(key=lambda c:c.start)
        if any(a.end>b.start+1e-8 for a,b in zip(holds,holds[1:])):
            raise ValueError("Overlapping holds of the same key: "+k)
    if len(clips)>12000:
        raise ValueError("This route contains too many actions.")


def clips_to_route(clips,length):
    validate_clips(clips,length)
    boundaries={}
    clicks=[]
    for c in clips:
        if c.kind=="key":
            boundaries.setdefault(c.start,[set(),set()])[0].add(c.key)
            boundaries.setdefault(c.end,[set(),set()])[1].add(c.key)
        else:
            clicks.append((c.start,(c.x,c.y)))
    keys=set()
    events=[]
    for t,(down,up) in sorted(boundaries.items()):
        new=(keys-up)|down
        if new!=keys:
            events.append((t,new.copy()))
        keys=new
    if not events or events[-1]!=(length,set()):
        events.append((length,set()))
    clicks.sort(key=lambda c:c[0])
    if len(events)>12000 or len(clicks)>12000:
        raise ValueError("Too many key transitions or clicks.")
    return events,length,clicks


def trim_clips(clips,start,end,length):
    if not 0<=start<end<=length:
        raise ValueError("Trim range must be inside the route, with start before end.")
    result=[]
    for c in clips:
        if c.kind=="click":
            if start<=c.start<=end:
                t=round(c.start-start,4)
                result.append(replace(c,start=t,end=t))
        elif c.start<end and c.end>start:
            a,b=round(max(c.start,start)-start,4),round(min(c.end,end)-start,4)
            if b>a:
                result.append(replace(c,start=a,end=b))
    return result,round(end-start,4)



def idle_gap(clips,length,clip,direction):
    """Return (gap length, shift boundary) for an actual idle gap.

    A key already held across the boundary means there is no idle gap;
    overlapping key combinations must be edited on their own tracks.
    """
    others=[o for o in clips if o.id!=clip.id]
    if direction=="before":
        previous_end=max((o.end for o in others if o.start<clip.start),default=0.)
        if previous_end>clip.start+1e-8:
            return None
        return round(max(0.,clip.start-previous_end),4),clip.start
    if direction=="after":
        if any(o.start<clip.end and o.end>clip.end+1e-8 for o in others):
            return None
        if clip.kind=="click" and any(o.start==clip.start and o.kind=="key" for o in others):
            return None
        next_start=min((o.start for o in others if o.start>=clip.end),default=length)
        return round(max(0.,next_start-clip.end),4),next_start
    raise ValueError("Unknown gap direction.")


def edit_idle_gap(clips,length,clip,direction,seconds):
    seconds=round(float(seconds),4)
    if not math.isfinite(seconds) or not 0<=seconds<=ROUTE_LIMIT:
        raise ValueError("Gap must be a nonnegative number of seconds.")
    gap=idle_gap(clips,length,clip,direction)
    if gap is None:
        raise ValueError("No idle gap here because another key is still held.")
    old,boundary=gap
    delta=round(seconds-old,4)
    result=[]
    for o in clips:
        shift=(o.start>=boundary and (direction=="before" or o.id!=clip.id))
        if shift and delta:
            result.append(replace(o,start=round(o.start+delta,4),end=round(o.end+delta,4)))
        else:
            result.append(o)
    total=round(length+delta,4)
    validate_clips(result,total,allow_empty=True)
    return result,total

def save_edited_route(route):
    """Preserve the original file before atomically replacing it."""
    import shutil
    events,length,clicks=route
    backup=None
    if ROUTE_FILE.exists():
        folder=CONFIG/"route_backups"
        if ROUTE_NAME!=DEFAULT_ROUTE:
            folder=folder/ROUTE_NAME
        folder.mkdir(mode=0o700,parents=True,exist_ok=True)
        backup=folder/f"route-{time.strftime('%Y%m%d-%H%M%S')}-{time.time_ns()%1000000000:09d}.json"
        shutil.copy2(ROUTE_FILE,backup)
        backup.chmod(0o600)
    legacy=json.loads(ROUTE_FILE.read_text()) if ROUTE_FILE.exists() else {}
    old_view=camera_array(legacy) if legacy.get("camera_view") is not None else None
    save_route([[t,sorted(k)] for t,k in events],length,[[t,x,y] for t,(x,y) in clicks],view=old_view)
    return backup


from tkinter import ttk as _dropdown_ttk


class SoftCombobox(_dropdown_ttk.Combobox):
    """Native field with a padded, softly highlighted canvas popup."""
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self._popup = None
        self.bind('<Button-1>', self._open, add='+')
        self.bind('<Alt-Down>', self._open)
        self.bind('<space>', self._open)
        self.bind('<Destroy>', lambda e: self._close() if e.widget == self else None, add='+')

    def _close(self):
        p = self._popup
        self._popup = None
        if p is not None and p.winfo_exists():
            try:
                p.grab_release()
            except tk.TclError:
                pass
            p.destroy()
            parent=getattr(self,"_return_grab",None)
            if parent is not None and parent.winfo_exists() and parent.winfo_viewable():
                parent.grab_set()
            self._return_grab=None

    def _open(self, event=None):
        if self.instate(['disabled']):
            return 'break'
        if self._popup is not None:
            self._close()
            return 'break'
        values = tuple(self.cget('values'))
        if not values:
            return 'break'
        from tkinter import font
        family = 'Inter' if 'Inter' in font.families(self) else 'DejaVu Sans'
        f = font.Font(root=self, family=family, size=11)
        width = max(self.winfo_width(), max(f.measure(v) for v in values)+54)
        row = max(32, f.metrics('linespace')+12)
        height = min(len(values), 9)*row+12
        p = self._popup = tk.Toplevel(self)
        p.withdraw()
        p.overrideredirect(True)
        p.transient(self.winfo_toplevel())
        p.configure(bg='#465366')
        x = min(self.winfo_rootx(), self.winfo_screenwidth()-width-2)
        y = self.winfo_rooty()+self.winfo_height()+4
        if y+height > self.winfo_screenheight():
            y = max(0,self.winfo_rooty()-height-4)
        p.geometry(f'{width}x{height}+{max(0,x)}+{y}')
        c = tk.Canvas(p,bg='#191f29',highlightthickness=0,bd=0)
        c.pack(fill='both',expand=True,padx=1,pady=1)
        c.configure(scrollregion=(0,0,width-2,len(values)*row+10))
        selected = self.current()
        active = [selected if selected >= 0 else 0]
        def draw():
            c.delete('all')
            for i,v in enumerate(values):
                top=5+i*row
                if i==active[0] or i==selected:
                    a,b,d,e=5,top+2,width-7,top+row-2
                    r=7
                    c.create_polygon(a+r,b,d-r,b,d,b,d,b+r,d,e-r,d,e,d-r,e,a+r,e,a,e,a,e-r,a,b+r,a,b,smooth=True,splinesteps=16,fill='#2b4148' if i==active[0] else '#26333c',outline='')
                c.create_text(15,top+row/2,text=v,font=f,fill='#e9edf4',anchor='w')
                if i==selected:
                    c.create_text(width-20,top+row/2,text='✓',font=f,fill='#2dd4bf')
        def choose(i):
            if 0<=i<len(values):
                self.current(i)
                self._close()
                self.focus_set()
                self.event_generate('<<ComboboxSelected>>')
        def motion(e):
            i=int((c.canvasy(e.y)-5)//row)
            if 0<=i<len(values) and i!=active[0]:
                active[0]=i
                draw()
        def move(delta):
            active[0]=max(0,min(len(values)-1,active[0]+delta))
            draw()
            top=5+active[0]*row
            if top<c.canvasy(0): c.yview_moveto(top/(len(values)*row+10))
            elif top+row>c.canvasy(height-2): c.yview_moveto((top+row-height+2)/(len(values)*row+10))
            return 'break'
        def click(e):
            if e.widget != c or not (0<=e.x<c.winfo_width() and 0<=e.y<c.winfo_height()):
                self._close()
            else:
                choose(int((c.canvasy(e.y)-5)//row))
            return 'break'
        c.bind('<Motion>',motion)
        p.bind('<Button-1>',click)
        p.bind('<Escape>',lambda e:self._close())
        p.bind('<Return>',lambda e:choose(active[0]))
        p.bind('<Up>',lambda e:move(-1))
        p.bind('<Down>',lambda e:move(1))
        p.bind('<Tab>',lambda e:self._close())
        c.bind('<Button-4>',lambda e:c.yview_scroll(-1,'units'))
        c.bind('<Button-5>',lambda e:c.yview_scroll(1,'units'))
        c.bind('<MouseWheel>',lambda e:c.yview_scroll(-1 if e.delta>0 else 1,'units'))
        c.configure(yscrollincrement=row)
        draw()
        p.deiconify()
        p.lift()
        p.update_idletasks()
        if selected>=9: c.yview_moveto(selected*row/(len(values)*row+10))
        self._return_grab=self.grab_current()
        p.grab_set()
        c.focus_force()
        return 'break'


class RouteEditor:
    BG="#10141b"
    PANEL="#191f29"
    TRACK="#111720"
    TEXT="#e9edf4"
    MUTED="#929eaf"
    ACCENT="#2dd4bf"
    CLICK="#b3a0f5"
    GRID="#35404e"
    MARGIN=18
    ROW=48
    RULER=38

    def __init__(self,root,route):
        from tkinter import ttk, messagebox
        self.ttk=ttk
        self.msg=messagebox
        self.root=root
        self.clips,self.length=route_to_clips(route) if route else ([],10.)
        self.saved=self.snapshot()
        self.undo_stack=[]
        self.redo_stack=[]
        self.selected=None
        self.cursor=0.
        self.drag=None
        self.test_thread=None
        self.test_result=None
        self.closing=False
        self.zoom=tk.DoubleVar(value=70.)
        self.ripple=tk.BooleanVar(value=True)
        self.status=tk.StringVar(value="Select a key hold to edit its length and the gaps around it.")
        self.summary=tk.StringVar()
        self.selection=tk.StringVar(value="No action selected")
        root.title("BGSI • Route editor")
        root.geometry("1160x710")
        root.minsize(860,650)
        # Start maximised while retaining the normal window decorations.
        try:
            root.attributes("-zoomed", True)
        except tk.TclError:
            try:
                root.state("zoomed")
            except tk.TclError:
                root.geometry(f"{root.winfo_screenwidth()}x{max(650, root.winfo_screenheight()-80)}+0+0")
        root.configure(bg=self.BG)
        self.theme()
        self.build()
        root.protocol("WM_DELETE_WINDOW",self.close)
        root.bind("<Control-s>",lambda e: self.save())
        root.bind("<Control-z>",lambda e: self.undo())
        root.bind("<Control-y>",lambda e: self.redo())
        root.after(120,self.fit)
        self.draw()

    def theme(self):
        s=self.ttk.Style(self.root)
        s.theme_use("clam")
        s.configure(".",background=self.BG,foreground=self.TEXT,
                    font=("Inter",10))
        s.configure("TFrame",background=self.BG)
        s.configure("Panel.TFrame",background=self.PANEL)
        s.configure("TLabel",background=self.BG,foreground=self.TEXT)
        s.configure("Panel.TLabel",background=self.PANEL,foreground=self.TEXT)
        s.configure("Muted.TLabel",background=self.BG,foreground=self.MUTED)
        s.configure("PanelMuted.TLabel",background=self.PANEL,foreground=self.MUTED)
        s.configure("TButton",background="#293342",foreground=self.TEXT,
                    padding=(12,9),borderwidth=1,relief="flat",bordercolor=self.GRID,lightcolor=self.GRID,darkcolor=self.GRID,font=("Inter",10,"bold"))
        s.map("TButton",background=[("active","#354357"),("disabled","#263140")],
              foreground=[("disabled","#61758d")])
        s.configure("Accent.TButton",background=self.ACCENT,foreground="#092a29")
        s.map("Accent.TButton",background=[("disabled","#263140"),("active","#66dac8")],
              foreground=[("disabled","#61758d"),("active","#092a29")])
        field="#252e3c"
        border="#465366"
        s.configure("TEntry",fieldbackground=field,foreground=self.TEXT,
                    insertcolor=self.TEXT,bordercolor=border,lightcolor=border,
                    darkcolor=border,padding=(10,8),relief="flat",
                    selectbackground=self.ACCENT,selectforeground="#092a29")
        s.map("TEntry",fieldbackground=[("disabled","#202733")],
              foreground=[("disabled",self.MUTED)],
              bordercolor=[("focus",self.ACCENT)],lightcolor=[("focus",self.ACCENT)],
              darkcolor=[("focus",self.ACCENT)])
        s.configure("TCombobox",padding=(12,9),arrowsize=16,
                    fieldbackground=field,background=field,foreground=self.TEXT,
                    arrowcolor=self.ACCENT,bordercolor=border,lightcolor=border,
                    darkcolor=border,relief="flat",selectbackground=field,
                    selectforeground=self.TEXT)
        s.map("TCombobox",fieldbackground=[("disabled","#202733"),("readonly",field)],
              background=[("pressed",border),("active",border)],
              bordercolor=[("focus",self.ACCENT),("active","#58738e")],
              lightcolor=[("focus",self.ACCENT)],darkcolor=[("focus",self.ACCENT)],
              foreground=[("disabled",self.MUTED),("readonly",self.TEXT)])
        for option,value in {"background":field,"foreground":self.TEXT,
                "selectBackground":"#2b4148","selectForeground":self.TEXT,
                "font":"{Inter} 11","borderWidth":0,"highlightThickness":0}.items():
            self.root.option_add("*TCombobox*Listbox."+option,value)
        s.configure("TCheckbutton",background=self.PANEL,foreground=self.TEXT,
                    indicatorbackground=field,indicatorforeground="#092a29",
                    indicatormargin=(0,0,8,0),padding=(0,4))
        s.map("TCheckbutton",background=[("active",self.PANEL)],
              indicatorbackground=[("selected",self.ACCENT),("active",border)],
              indicatorforeground=[("selected","#092a29")],
              foreground=[("disabled",self.MUTED)])
        s.configure("Horizontal.TScale",background=self.BG,troughcolor=self.GRID)
        for orient in ("Horizontal","Vertical"):
            style=orient+".TScrollbar"
            axis=orient.lower()
            s.layout(style,[(axis+".Scrollbar.trough",{"sticky":"nswe","children":[
                (axis+".Scrollbar.thumb",{"sticky":"nswe","expand":1})]})])
            s.configure(style,background="#465366",troughcolor=self.BG,
                        bordercolor=self.BG,lightcolor="#465366",darkcolor="#465366",
                        relief="flat",borderwidth=0,width=10,arrowsize=10)
            s.map(style,background=[("pressed",self.ACCENT),("active","#38a69e")],
                  lightcolor=[("pressed",self.ACCENT),("active","#38a69e")],
                  darkcolor=[("pressed",self.ACCENT),("active","#38a69e")])

    def build(self):
        ttk=self.ttk
        root=self.root
        top=ttk.Frame(root,padding=(18,16,18,9))
        top.pack(fill="x")
        ttk.Label(top,text="Route Editor",font=("Inter",22,"bold")).pack(side="left")
        ttk.Label(top,textvariable=self.summary,style="Muted.TLabel").pack(side="left",padx=18)
        ttk.Button(top,text="Save route",style="Accent.TButton",command=self.save).pack(side="right")
        ttk.Button(top,text="Test draft",command=self.test).pack(side="right",padx=(0,8))
        route_bar=ttk.Frame(root,padding=(18,0,18,4))
        route_bar.pack(fill="x")
        self.route_label=tk.StringVar()
        self.update_route_label()
        ttk.Button(route_bar,text="Switch route…",command=self.switch_route_dialog).pack(side="left")
        ttk.Button(route_bar,text="+ New route",command=self.new_route).pack(side="left",padx=6)
        ttk.Button(route_bar,text="Rename route…",command=self.rename_route).pack(side="left",padx=(0,12))
        ttk.Label(route_bar,textvariable=self.route_label,style="Muted.TLabel").pack(side="left",fill="x",expand=True)
        bar=ttk.Frame(root,padding=(18,10))
        bar.pack(fill="x")
        self.undo_button=ttk.Button(bar,text="Undo",command=self.undo)
        self.undo_button.pack(side="left")
        self.redo_button=ttk.Button(bar,text="Redo",command=self.redo)
        self.redo_button.pack(side="left",padx=4)
        ttk.Button(bar,text="+ Key hold",command=lambda:self.add("key")).pack(side="left",padx=(12,4))
        ttk.Button(bar,text="+ Mouse click",command=lambda:self.add("click")).pack(side="left")
        self.delete_button=ttk.Button(bar,text="Delete action",command=self.delete)
        self.delete_button.pack(side="left",padx=8)
        ttk.Button(bar,text="Fit",command=self.fit).pack(side="right")
        ttk.Scale(bar,from_=4,to=260,variable=self.zoom,orient="horizontal",
                  length=130,command=lambda _:self.draw()).pack(side="right",padx=8)
        ttk.Label(bar,text="Zoom",style="Muted.TLabel").pack(side="right")
        body=ttk.Frame(root,padding=(18,0,18,8))
        body.pack(fill="both",expand=True)
        body.columnconfigure(0,weight=1)
        body.rowconfigure(0,weight=1)
        track=ttk.Frame(body)
        track.grid(row=0,column=0,sticky="nsew")
        track.columnconfigure(1,weight=1)
        track.rowconfigure(0,weight=1)
        self.labels=tk.Canvas(track,width=112,bg=self.PANEL,highlightthickness=0)
        self.labels.grid(row=0,column=0,sticky="ns")
        self.canvas=tk.Canvas(track,bg=self.BG,highlightthickness=0,
                              xscrollincrement=1,yscrollincrement=1,takefocus=1)
        self.canvas.grid(row=0,column=1,sticky="nsew")
        hs=ttk.Scrollbar(track,orient="horizontal",command=self.canvas.xview)
        hs.grid(row=1,column=1,sticky="ew")
        self.vs=ttk.Scrollbar(track,orient="vertical",command=self.y_scroll)
        self.vs.grid(row=0,column=2,sticky="ns")
        self.canvas.configure(xscrollcommand=hs.set,yscrollcommand=self.y_changed)
        self.canvas.bind("<Button-1>",self.mouse_down)
        self.canvas.bind("<B1-Motion>",self.mouse_drag)
        self.canvas.bind("<ButtonRelease-1>",self.mouse_up)
        self.canvas.bind("<Configure>",lambda e:self.draw())
        self.canvas.bind("<Delete>",lambda e:self.delete())
        self.canvas.bind("<Button-4>",lambda e:self.y_scroll("scroll",-24,"units"))
        self.canvas.bind("<Button-5>",lambda e:self.y_scroll("scroll",24,"units"))
        self.canvas.bind("<MouseWheel>",lambda e:self.y_scroll("scroll",-int(e.delta/120)*24,"units"))
        side=ttk.Frame(body,style="Panel.TFrame",padding=14,width=300)
        side.grid(row=0,column=1,sticky="nsew",padx=(10,0))
        side.grid_propagate(False)
        side.columnconfigure(1,weight=1)
        ttk.Label(side,text="Selected action",style="Panel.TLabel",
                  font=("Inter",12,"bold")).grid(row=0,column=0,columnspan=2,sticky="w")
        ttk.Label(side,textvariable=self.selection,style="PanelMuted.TLabel",
                  wraplength=260).grid(row=1,column=0,columnspan=2,sticky="w",pady=(5,10))
        self.key_var=tk.StringVar()
        self.start_var=tk.StringVar()
        self.hold_var=tk.StringVar()
        self.x_var=tk.StringVar()
        self.y_var=tk.StringVar()
        self.field_widgets={}
        for row,(title,var,name) in enumerate((
                ("Key",self.key_var,"key"),("Start (sec)",self.start_var,"start"),
                ("Press length (sec)",self.hold_var,"hold"),("Mouse X",self.x_var,"x"),
                ("Mouse Y",self.y_var,"y")
            ),start=2):
            ttk.Label(side,text=title,style="Panel.TLabel").grid(row=row,column=0,sticky="w",padx=(0,6),pady=3)
            widget=(SoftCombobox(side,textvariable=var,values=ROUTE_KEYS,state="readonly",width=10)
                    if name=="key" else ttk.Entry(side,textvariable=var,width=10))
            widget.grid(row=row,column=1,sticky="ew",pady=3)
            self.field_widgets[name]=widget
        ttk.Checkbutton(side,text="Keep later pauses when editing",variable=self.ripple).grid(
            row=7,column=0,columnspan=2,sticky="w",pady=(5,4))
        self.apply_button=ttk.Button(side,text="Apply action changes",command=self.apply)
        self.apply_button.grid(row=8,column=0,columnspan=2,sticky="ew",pady=(0,10))
        ttk.Separator(side).grid(row=9,column=0,columnspan=2,sticky="ew")
        ttk.Label(side,text="Idle pauses",style="Panel.TLabel",
                  font=("Inter",12,"bold")).grid(row=10,column=0,columnspan=2,sticky="w",pady=(10,5))
        self.gap_vars={}
        self.gap_entries={}
        self.gap_buttons={}
        for row,direction in enumerate(("before","after"),start=11):
            var=tk.StringVar()
            self.gap_vars[direction]=var
            ttk.Label(side,text=f"Gap {direction} (sec)",style="Panel.TLabel").grid(
                row=row,column=0,sticky="w",padx=(0,6),pady=4)
            line=ttk.Frame(side,style="Panel.TFrame")
            line.grid(row=row,column=1,sticky="ew",pady=4)
            entry=ttk.Entry(line,textvariable=var,width=8)
            entry.pack(side="left",fill="x",expand=True)
            button=ttk.Button(line,text="Set",command=lambda d=direction:self.set_gap(d))
            button.pack(side="right",padx=(4,0))
            self.gap_entries[direction]=entry
            self.gap_buttons[direction]=button
        ttk.Label(side,text="Set a gap to shift later actions together. Overlapping keys do not have an idle gap.",
                  style="PanelMuted.TLabel",wraplength=266).grid(row=13,column=0,columnspan=2,sticky="w",pady=(7,0))
        ttk.Label(side,text="Mouse coordinates use the 1366 × 768 reference screen.",
                  style="PanelMuted.TLabel",wraplength=266).grid(row=14,column=0,columnspan=2,sticky="w",pady=(8,0))
        # Trim/length controls and timeline legend
        footer=ttk.Frame(root,padding=(18,4,18,8))
        footer.pack(fill="x")
        self.trim_start=tk.StringVar(value="0")
        self.trim_end=tk.StringVar(value=f"{self.length:.4f}")
        ttk.Label(footer,text="Keep range (sec)").pack(side="left")
        ttk.Entry(footer,textvariable=self.trim_start,width=8).pack(side="left",padx=(8,3))
        ttk.Label(footer,text="to").pack(side="left")
        ttk.Entry(footer,textvariable=self.trim_end,width=8).pack(side="left",padx=3)
        ttk.Button(footer,text="Trim",command=self.trim).pack(side="left",padx=4)
        self.duration_var=tk.StringVar(value=f"{self.length:.4f}")
        ttk.Label(footer,text="Total length").pack(side="left",padx=(16,5))
        ttk.Entry(footer,textvariable=self.duration_var,width=8).pack(side="left")
        ttk.Button(footer,text="Set",command=self.set_length).pack(side="left",padx=3)
        ttk.Label(root,text=("Drag bars • resize edges • gaps are pauses"
            f"    |    Playback adds {ROUTE_MOUSE_PRECLICK_WAIT:g}s before stationary clicks and {ROUTE_CLICK_SETTLE:g}s settling after idle clicks."),
            style="Muted.TLabel",wraplength=1050).pack(anchor="w",padx=20,pady=(0,2))
        ttk.Label(root,textvariable=self.status,style="Muted.TLabel",wraplength=1050).pack(fill="x",padx=20,pady=(0,12))
        self.inspect()

    def snapshot(self):
        return (tuple(self.clips),self.length)

    def restore(self,snap):
        self.clips=list(snap[0])
        self.length=snap[1]
        if self.selected not in {c.id for c in self.clips}:
            self.selected=None
        self.cursor=min(self.cursor,self.length)
        self.refresh()

    def commit(self,clips,length):
        length=round(length,4)
        validate_clips(clips,length,allow_empty=True)
        old=self.snapshot()
        if (tuple(clips),length)==old:
            return
        self.undo_stack.append(old)
        self.undo_stack=self.undo_stack[-100:]
        self.redo_stack.clear()
        self.clips=list(clips)
        self.length=length
        self.refresh()

    def refresh(self):
        self.duration_var.set(f"{self.length:.4f}")
        self.trim_end.set(f"{self.length:.4f}")
        self.inspect()
        self.draw()

    def current(self):
        return next((c for c in self.clips if c.id==self.selected),None)

    def inspect(self):
        c=self.current()
        self.selection.set(("Left mouse click" if c.kind=="click" else f"Key hold · {c.key}") if c else "No action selected")
        self.key_var.set(c.key if c and c.kind=="key" else "")
        self.start_var.set(f"{c.start:.4f}" if c else "")
        self.hold_var.set(f"{c.end-c.start:.4f}" if c and c.kind=="key" else "")
        self.x_var.set(f"{c.x:.3f}" if c and c.kind=="click" else "")
        self.y_var.set(f"{c.y:.3f}" if c and c.kind=="click" else "")
        for name,w in self.field_widgets.items():
            enabled=bool(c and (name=="start" or (c.kind=="key" and name in ("key","hold")) or
                                 (c.kind=="click" and name in ("x","y"))))
            w.configure(state=("readonly" if name=="key" else "normal") if enabled else "disabled")
        self.apply_button.configure(state="normal" if c else "disabled")
        self.delete_button.configure(state="normal" if c else "disabled")
        for direction in ("before","after"):
            gap=idle_gap(self.clips,self.length,c,direction) if c else None
            self.gap_vars[direction].set(f"{gap[0]:.4f}" if gap is not None else ("Overlap" if c else ""))
            enabled="normal" if gap is not None else "disabled"
            self.gap_entries[direction].configure(state=enabled)
            self.gap_buttons[direction].configure(state=enabled)

    def y_scroll(self,*args):
        self.canvas.yview(*args)

    def y_changed(self,a,b):
        self.vs.set(a,b)
        self.labels.yview_moveto(float(a))

    def lanes(self):
        keys={c.key for c in self.clips if c.kind=="key"}
        order={k:i for i,k in enumerate(("w","a","s","d"))}
        return ["Mouse"]+sorted(keys,key=lambda k:(order.get(k,100),k))

    def time_x(self,t):
        return self.MARGIN+t*self.zoom.get()

    def x_time(self,x):
        return round(max(0.,(x-self.MARGIN)/self.zoom.get()),4)

    def draw(self):
        if not hasattr(self,"canvas"):
            return
        cv=self.canvas
        scale=self.zoom.get()
        lanes=self.lanes()
        end_x=self.time_x(self.length)
        width=max(cv.winfo_width(),int(end_x+40),150)
        content_h=self.RULER+len(lanes)*self.ROW
        height=max(cv.winfo_height(),content_h)
        cv.delete("all")
        self.labels.delete("all")
        cv.configure(scrollregion=(0,0,width,height))
        self.labels.configure(scrollregion=(0,0,112,height))
        self.labels.create_text(12,19,text="TRACK",fill=self.MUTED,anchor="w",font=("Inter",9,"bold"))
        for i,lane in enumerate(lanes):
            y=self.RULER+i*self.ROW
            shade=self.PANEL if i%2==0 else self.TRACK
            cv.create_rectangle(0,y,width,y+self.ROW,fill=shade,outline="")
            self.labels.create_rectangle(0,y,112,y+self.ROW,fill=shade,outline="")
            self.labels.create_text(12,y+self.ROW/2,text=lane if lane=="Mouse" else (lane.upper() if len(lane)==1 else lane),
                                    fill=self.TEXT,anchor="w",font=("Inter",10,"bold"))
        step=next((s for s in (.1,.2,.5,1,2,5,10,20,30,60) if s*scale>=75),60)
        for i in range(int(self.length/step)+1):
            t=i*step
            x=self.time_x(t)
            cv.create_line(x,28,x,height,fill=self.GRID,dash=(3,5))
            cv.create_text(x,16,text=f"{t:g}s",fill=self.MUTED,anchor="w",font=("Inter",9))
        cv.create_line(end_x,0,end_x,height,fill="#657993",width=2)
        cv.create_rectangle(end_x+1,self.RULER,width,height,fill=self.BG,outline="",stipple="gray50")
        for c in self.clips:
            index=0 if c.kind=="click" else lanes.index(c.key)
            y=self.RULER+index*self.ROW
            x=self.time_x(c.start)
            tag="item:"+c.id
            selected=c.id==self.selected
            border="#f5f8fc" if selected else ""
            if c.kind=="key":
                x2=max(x+3,self.time_x(c.end))
                cv.create_rectangle(x,y+9,x2,y+self.ROW-8,
                    fill="#226b69",outline=border or "#38a69e",width=2,tags=(tag,))
                if x2-x>=45:
                    cv.create_text((x+x2)/2,y+self.ROW/2,
                        text=f"{c.end-c.start:.2f}s",fill=self.TEXT,font=("Inter",9,"bold"),tags=(tag,))
                if selected and x2-x>=20:
                    for px in (x+4,x2-4):
                        cv.create_line(px,y+15,px,y+self.ROW-14,fill="#f5f8fc",width=2,tags=(tag,))
            else:
                cy=y+self.ROW/2
                cv.create_polygon(x,cy-12,x+11,cy,x,cy+12,x-11,cy,
                    fill=self.CLICK,outline=border,width=2,tags=(tag,))
                if selected:
                    cv.create_text(x+15,cy,text=f"{c.x:.0f}, {c.y:.0f}",fill=self.TEXT,
                                   anchor="w",tags=(tag,))
        cursor=self.time_x(self.cursor)
        cv.create_line(cursor,25,cursor,height,fill="#f1ca78",width=1)
        cv.create_polygon(cursor-5,25,cursor+5,25,cursor,31,fill="#f1ca78",outline="")
        dirty=self.snapshot()!=self.saved
        keys=sum(c.kind=="key" for c in self.clips)
        clicks=len(self.clips)-keys
        self.summary.set(f"{self.length:.2f}s  ·  {keys} key holds  ·  {clicks} clicks"+("  ·  Unsaved" if dirty else ""))
        self.root.title(f"BGSI • Route editor — {ROUTE_NAME}"+(" *" if dirty else ""))
        self.undo_button.configure(state="normal" if self.undo_stack else "disabled")
        self.redo_button.configure(state="normal" if self.redo_stack else "disabled")

    def fit(self):
        width=max(200,self.canvas.winfo_width()-2*self.MARGIN-20)
        self.zoom.set(max(4.,min(260.,width/max(.1,self.length))))
        self.canvas.xview_moveto(0)
        self.draw()

    def mouse_down(self,event):
        self.canvas.focus_set()
        x,y=self.canvas.canvasx(event.x),self.canvas.canvasy(event.y)
        hit=None
        for item in reversed(self.canvas.find_overlapping(x-2,y-2,x+2,y+2)):
            for tag in self.canvas.gettags(item):
                if tag.startswith("item:"):
                    hit=tag[5:]
                    break
            if hit:
                break
        self.cursor=min(self.length,self.x_time(x))
        self.selected=hit
        c=self.current()
        self.drag=None
        if c:
            mode="move"
            if c.kind=="key" and self.time_x(c.end)-self.time_x(c.start)>18:
                if abs(x-self.time_x(c.start))<=8:
                    mode="left"
                elif abs(x-self.time_x(c.end))<=8:
                    mode="right"
            self.drag=(c,mode,x,self.snapshot())
        self.inspect()
        self.draw()
        self.status.set(f"Insertion time: {self.cursor:.4f}s")

    def mouse_drag(self,event):
        if not self.drag:
            return
        c,mode,x0,snap=self.drag
        dt=(self.canvas.canvasx(event.x)-x0)/self.zoom.get()
        a,b=c.start,c.end
        if mode=="left":
            a=max(0.,min(c.end-.0001,c.start+dt))
        elif mode=="right":
            b=max(c.start+.0001,min(ROUTE_LIMIT,c.end+dt))
        else:
            a=max(0.,min(ROUTE_LIMIT-(c.end-c.start),c.start+dt))
            b=a+(c.end-c.start)
        candidate=replace(c,start=round(a,4),end=round(b,4))
        clips=[candidate if old.id==c.id else old for old in snap[0]]
        length=round(max(snap[1],candidate.end),4)
        try:
            validate_clips(clips,length,allow_empty=True)
        except ValueError:
            return
        self.clips,self.length=clips,length
        self.cursor=candidate.start
        self.inspect()
        self.draw()

    def mouse_up(self,event):
        if not self.drag:
            return
        _,_,_,old=self.drag
        self.drag=None
        if self.snapshot()!=old:
            self.undo_stack.append(old)
            self.undo_stack=self.undo_stack[-100:]
            self.redo_stack.clear()
            self.refresh()

    def undo(self):
        if self.undo_stack:
            self.redo_stack.append(self.snapshot())
            self.restore(self.undo_stack.pop())

    def redo(self):
        if self.redo_stack:
            self.undo_stack.append(self.snapshot())
            self.restore(self.redo_stack.pop())

    def error(self,e):
        self.status.set(str(e))
        self.msg.showerror("Route editor",str(e),parent=self.root)

    def add(self,kind):
        try:
            if kind=="key":
                start=min(self.cursor,ROUTE_LIMIT-.5)
                c=new_clip("key",start,start+.5,"w")
                # Choose a free lane if W is already held here.
                for k in dict.fromkeys(("w",*ROUTE_KEYS)):
                    candidate=replace(c,key=k)
                    if not any(o.kind=="key" and o.key==k and
                               o.start<candidate.end and candidate.start<o.end for o in self.clips):
                        c=candidate
                        break
            else:
                c=new_clip("click",self.cursor,self.cursor,x=683.,y=384.)
            self.selected=c.id
            self.commit(self.clips+[c],max(self.length,c.end))
        except ValueError as e:
            self.error(e)

    def delete(self):
        c=self.current()
        if c:
            self.selected=None
            self.commit([o for o in self.clips if o.id!=c.id],self.length)

    def apply(self):
        c=self.current()
        if not c:
            return
        try:
            a=round(float(self.start_var.get()),4)
            if c.kind=="key":
                b=round(a+float(self.hold_var.get()),4)
                edited=replace(c,start=a,end=b,key=self.key_var.get())
            else:
                edited=replace(c,start=a,end=a,x=float(self.x_var.get()),y=float(self.y_var.get()))
            if not 0<=edited.start<=edited.end<=ROUTE_LIMIT:
                raise ValueError("Action time is outside the route limit.")
            clips=[]
            length=self.length
            delta=edited.end-c.end if self.ripple.get() else 0.
            for o in self.clips:
                if o.id==c.id:
                    clips.append(edited)
                elif delta and (o.start>=c.end if c.kind=="key" else o.start>c.end):
                    clips.append(replace(o,start=round(o.start+delta,4),end=round(o.end+delta,4)))
                else:
                    clips.append(o)
            length=round(max(length+delta,max((o.end for o in clips),default=0.),.0001),4)
            self.commit(clips,length)
            self.status.set("Action updated.")
        except (ValueError,OverflowError) as e:
            self.error(e)

    def set_gap(self,direction):
        c=self.current()
        if not c:
            return
        try:
            clips,length=edit_idle_gap(self.clips,self.length,c,direction,self.gap_vars[direction].get())
            self.commit(clips,length)
            self.status.set(f"Gap {direction} updated; key hold lengths and remaining pauses are unchanged.")
        except (ValueError,OverflowError) as e:
            self.error(e)

    def trim(self):
        try:
            clips,length=trim_clips(self.clips,round(float(self.trim_start.get()),4),
                                     round(float(self.trim_end.get()),4),self.length)
            self.selected=None
            self.cursor=0.
            self.commit(clips,length)
            self.trim_start.set("0")
            self.fit()
            self.status.set("Trimmed and shifted the kept range to start at 0.")
        except (ValueError,OverflowError) as e:
            self.error(e)

    def set_length(self):
        try:
            length=round(float(self.duration_var.get()),4)
            self.commit(self.clips,length)
            self.status.set("Trailing pause changed. Use Trim to cut existing actions.")
        except (ValueError,OverflowError) as e:
            self.error(e)

    def save(self):
        try:
            route=clips_to_route(self.clips,self.length)
            backup=save_edited_route(route)
            self.saved=self.snapshot()
            self.draw()
            self.status.set("Route saved"+(f" • Previous version in {backup.parent.name}/{backup.name}" if backup else ""))
            return True
        except (OSError,ValueError) as e:
            self.error(e)
            return False

    def test(self):
        if self.test_thread and self.test_thread.is_alive():
            return
        try:
            route=clips_to_route(self.clips,self.length)
        except ValueError as e:
            self.error(e)
            return
        if not self.msg.askokcancel("Test draft",
            f"The editor will minimise. Switch to BGSI within {COUNTDOWN} seconds. "
            f"The draft will replay actual game inputs. Press {key_label(EXIT_KEY)} to cancel; changes are not saved.",
            parent=self.root):
            return
        self.test_result=None
        stop.clear()
        exit_requested.clear()
        self.root.iconify()
        self.status.set(f"Testing draft — press {key_label(EXIT_KEY)} in-game to stop.")
        def worker_test():
            listener=threading.Thread(target=listen_for_exit,daemon=True)
            listener.start()
            result="Draft playback finished."
            try:
                import mss
                for sec in range(COUNTDOWN,0,-1):
                    print(f"Draft test in {sec}s — focus BGSI",flush=True)
                    wait(1)
                with capture_context() as sct:
                    replay_route(Game(sct),route)
            except InterruptedError:
                result="Draft test cancelled."
            except Exception as e:
                result="Draft test failed: "+str(e)
            finally:
                stop.set()
                listener.join(2)
                self.test_result=result
        self.test_thread=threading.Thread(target=worker_test,daemon=True)
        self.test_thread.start()
        self.root.after(100,self.test_poll)

    def test_poll(self):
        if self.test_thread and self.test_thread.is_alive():
            self.root.after(100,self.test_poll)
            return
        self.root.deiconify()
        self.status.set(self.test_result or "Draft test completed.")
        stop.clear()
        exit_requested.clear()
        if self.closing:
            self.closing=False
            self.close()

    def update_route_label(self):
        mode="Gamescope" if GAMESCOPE_MODE else "Desktop"
        self.route_label.set(f"{mode}  /  {ROUTE_NAME}")

    def switch_route_dialog(self):
        if self.test_thread and self.test_thread.is_alive():
            return
        dialog=tk.Toplevel(self.root)
        dialog.title("Switch route")
        dialog.transient(self.root)
        dialog.resizable(False,False)
        panel=self.ttk.Frame(dialog,padding=18)
        panel.pack(fill="both",expand=True)
        self.ttk.Label(panel,text="Choose a shared route").pack(anchor="w")
        choice=SoftCombobox(panel,values=route_names(GAMESCOPE_MODE),state="readonly",width=34)
        choice.set(ROUTE_NAME)
        choice.pack(fill="x",pady=10)
        def open_selected():
            name=choice.get()
            dialog.destroy()
            self.switch_route(name)
        self.ttk.Button(panel,text="Open route",style="Accent.TButton",command=open_selected).pack(side="right")
        self.ttk.Button(panel,text="Cancel",command=dialog.destroy).pack(side="right",padx=6)
        dialog.bind("<Return>",lambda e:open_selected())
        dialog.bind("<Escape>",lambda e:dialog.destroy())
        dialog.grab_set()
        choice.focus_set()

    def new_route(self):
        if self.test_thread and self.test_thread.is_alive():
            return
        name=ask_new_route(self.root,GAMESCOPE_MODE)
        if name:
            self.switch_route(name)

    def rename_route(self):
        if self.test_thread and self.test_thread.is_alive():
            return
        name=ask_rename_route(self.root,GAMESCOPE_MODE,ROUTE_NAME)
        if name:
            # Keep the open draft and all undo/redo history; only its saved
            # file name changes. The next Save writes under the new name.
            select_route(name)
            try:
                remember_route(GAMESCOPE_MODE,ROUTE_NAME)
            except OSError:
                pass
            self.update_route_label()
            self.draw()
            self.status.set(f"Renamed route to {ROUTE_NAME}.")

    def switch_route(self,name):
        # A draft test uses the current route process; never switch mid-replay.
        if self.test_thread and self.test_thread.is_alive():
            return False
        try:
            path=route_path(GAMESCOPE_MODE,name)
            if path==ROUTE_FILE:
                return True
            route=optional_route(path)
            clips,length=route_to_clips(route) if route else ([],10.)
        except (OSError,RuntimeError,ValueError) as e:
            self.error(e)
            return False
        if self.snapshot()!=self.saved:
            result=self.msg.askyesnocancel("Unsaved route",f"Save changes to {ROUTE_NAME} before switching?",parent=self.root)
            if result is None or (result and not self.save()):
                return False
        select_route(name)
        try:
            remember_route(GAMESCOPE_MODE,ROUTE_NAME)
        except OSError:
            pass
        self.clips,self.length=clips,length
        self.saved=self.snapshot()
        self.undo_stack.clear()
        self.redo_stack.clear()
        self.selected=None
        self.cursor=0.
        self.drag=None
        self.trim_start.set("0")
        self.update_route_label()
        self.refresh()
        self.canvas.yview_moveto(0)
        self.fit()
        self.status.set(f"Opened {ROUTE_NAME}." if route else f"{ROUTE_NAME} is empty. Add actions or record it from the startup window.")
        return True

    def close(self):
        if self.test_thread and self.test_thread.is_alive():
            self.closing=True
            stop.set()
            return
        if self.snapshot()!=self.saved:
            result=self.msg.askyesnocancel("Unsaved route","Save your changes before closing?",parent=self.root)
            if result is None or (result and not self.save()):
                return
        self.root.destroy()


def edit_route_gui():
    route=optional_route()
    root=tk.Tk()
    set_gui_font(root)
    RouteEditor(root,route)
    root.mainloop()


# ----- Startup control panel (kept on the host desktop) -----
def read_launcher_settings():
    try:
        data=json.loads((CONFIG/"launcher.json").read_text())
        return data if isinstance(data,dict) else {}
    except (OSError,ValueError):
        return {}


def remember_route(gamescope,name,macro_mode=None):
    data=read_launcher_settings()
    mode="gamescope" if gamescope else "desktop"
    data.update(mode=mode)
    data[mode]=name
    data["shared_route"]=name
    if macro_mode in MACRO_MODES:
        data["macro_mode"]=macro_mode
        data.pop("repeat_route",None)
    CONFIG.mkdir(mode=0o700,parents=True,exist_ok=True)
    with tempfile.NamedTemporaryFile("w",dir=CONFIG,delete=False) as f:
        json.dump(data,f,indent=2)
    os.replace(f.name,CONFIG/"launcher.json")


# User preferences. Only this allow-list can be loaded from disk.
MAP_OPEN_DELAY=1.0
MAP_CHECK_DELAY=.5
MAP_TRIES=3
MAP_SEARCH_RADIUS=85
MAIN_ISLAND_SCROLL_STEPS=12
MAIN_ISLAND_SCROLL_ATTEMPTS=20
MAIN_ISLAND_SCROLL_SETTLE=1.0
MAIN_ISLAND_TELEPORT_TIMEOUT=20.0
MAIN_ISLAND_TELEPORT_SETTLE=3.0
POINTER_SNAP_SECONDS=.35
MOUSE_UNLOCK_LEAD_SECONDS=.15
CAMERA_ZOOM_IN_SECONDS=3.0
CAMERA_MATCH=.83
CAMERA_GAMESCOPE_MATCH=.55
CAMERA_GAMESCOPE_FRAMES=5
CAMERA_GAMESCOPE_INTERVAL=.045
CAMERA_TURN_LIMIT=130
CAMERA_SETTLE=.26
CAMERA_SEARCH_STEP=.038
CAMERA_TOLERANCE=2
SETTINGS_FILE=CONFIG/"settings.json"
CONTROL_KEYS=("bracketleft","bracketright","Pause","Scroll_Lock","Insert","Print","F13","F14","F15")
AFK_KEYS=("Alt_L","Alt_R","Shift_L","Shift_R","Control_L","Control_R","space")
# name | label | bounds or input type | hover description
OPTIONS="""
#General
COUNTDOWN|Countdown (s)|1 120|Time to focus Sober before recording, testing or saving a camera view.
AT_EGG_COUNTDOWN|Start at egg countdown (s)|1 120|Time to focus Sober when starting without automatic joining.
AUTO_JOIN_ON_START|Auto-join on direct start|bool|Join BGSI and replay the selected route when starting directly with --desktop or --gamescope. Explicit launcher actions keep their own behaviour.
AUTO_RECOVERY|Automatic recovery|bool|Rejoin after a disconnect and retry failed hatching when a route is available.
MONITOR|Desktop monitor|1 16|Monitor number used for desktop capture and route coordinates. The first monitor is 1. Gamescope always uses its inner display.
POSITION|Tracker position|position|Initial X and Y offsets, such as +10+40. Negative offsets measure from the opposite edge.
#Controls
EXIT_KEY|Stop key|control|Stops the macro or finishes recording. Choose a key available on your X11 keyboard.
CAPTURE_KEY|Record click key|control|During recording, saves the pointer position and performs a left click.
KEY_HOLD|Key press duration (s)|0.01 3|Length of a normal macro tap, including E, F and R. Recorded holds keep their own timing.
ANTI_AFK_INTERVAL|Anti-AFK interval (s)|1 3600|Time between idle-prevention taps during hatching.
ANTI_AFK_KEY|Anti-AFK key|afk|Key tapped during hatching. Pick a key that does not interfere with your game.
ANTI_AFK_HOLD|Anti-AFK hold (s)|0.01 2|How long to hold the idle-prevention key.
#Routes
ROUTE_LIMIT|Maximum length (s)|1 3600|Maximum recording and editor duration. Longer existing routes cannot load until you raise this limit.
ROUTE_POLL_SECONDS|Recording interval (s)|0.001 0.25|Time between keyboard samples. Smaller values capture short taps but use more CPU.
ROUTE_CLICK_SETTLE|After-click delay (s)|0 60|Extra time for menus to load after a stationary recorded click.
ROUTE_MOUSE_PRECLICK_WAIT|Before-click delay (s)|0 60|Extra wait for stationary route clicks. Movement clicks retain their recorded timing.
MOUSE_UNLOCK_LEAD_SECONDS|Mouse unlock lead time (s)|0 3|Wait after confirmed mouse unlock before sending keyboard or mouse input. Increase if inputs are missed.
POINTER_SNAP_SECONDS|Cursor correction window (s)|0 5|How long to repeatedly reposition the cursor before a click or retry. Zero keeps only the final positioning.
MAP_OPEN_DELAY|Wait before M (s)|0 30|Delay before opening the map once the game is ready.
MAP_CHECK_DELAY|Wait after M (s)|0 15|Delay before checking for the green map button.
MAP_TRIES|Map attempts|1 8|Maximum M presses if the map does not appear and the screen stays unchanged.
MAP_SEARCH_RADIUS|Green button radius (px)|5 100|Maximum distance from the recorded click or bottom-centre Teleport fallback in 1366 × 768 reference pixels.
MAIN_ISLAND_SCROLL_STEPS|Scroll down per batch|1 50|Mouse wheel notches sent down before checking for The Overworld again.
MAIN_ISLAND_SCROLL_ATTEMPTS|Main island scroll batches|1 100|Maximum batches before stopping rather than teleporting to an unverified island.
MAIN_ISLAND_SCROLL_SETTLE|Map scroll settle (s)|0.1 10|Delay for the map to finish scrolling before reading the island label.
MAIN_ISLAND_TELEPORT_TIMEOUT|Teleport timeout (s)|1 60|Maximum time waiting for the teleport map to close.
MAIN_ISLAND_TELEPORT_SETTLE|Teleport settle (s)|0 60|Wait after the map closes before starting route movement and camera alignment.
#Camera
CAMERA_ZOOM_IN_SECONDS|Zoom in (s)|0.1 10|Time holding I before calibration and alignment. Save a new reference after changing this.
CAMERA_ZOOM_OUT_SECONDS|Zoom out (s)|0 10|Time holding O after alignment or saving the view. Zero skips zooming out.
CAMERA_GAMESCOPE_FRAMES|Gamescope camera frames|3 9|Number of frames combined using a median to reduce tearing.
CAMERA_GAMESCOPE_INTERVAL|Gamescope frame interval (s)|0.01 0.3|Delay between camera samples to avoid capturing the same torn frame.
CAMERA_MATCH|Desktop required match (0–1)|0.3 1|Minimum Desktop background similarity for two consecutive frames. Lower values risk accepting the wrong direction.
CAMERA_GAMESCOPE_MATCH|Gamescope required match (0–1)|0.3 1|Minimum Gamescope background similarity for two consecutive frames. Lower values risk accepting the wrong direction.
CAMERA_TOLERANCE|Heading tolerance (px)|0 12|Maximum horizontal offset allowed in the reduced scenery image.
CAMERA_TURN_LIMIT|Alignment attempts|1 500|Maximum frames to check before pausing to retry camera alignment.
CAMERA_SEARCH_STEP|Search turn (s)|0.003 0.15|Upper duration of a normal search tap. Shorter taps reduce overshoot.
CAMERA_SETTLE|Settle after turn (s)|0.03 3|Wait for the camera to stop turning before checking the next frame.
#Hatching
MAX_BATCH|Maximum eggs per hatch|1 12|Reject a measured batch above this number. This does not increase your in-game upgrades.
CALIBRATION|Calibration interval (s)|1 3600|First measurement interval when early synchronisation is disabled.
SYNC|Regular sync interval (s)|1 86400|Time between full egg counter checks after early synchronisation.
EARLY_SYNC|Early sync interval (s)|1 3600|Time between readings during the early hatching period.
EARLY_SYNC_DURATION|Early sync period (s)|0 86400|Active hatching time to use the shorter interval. Set to zero to disable.
SINGLE_BATCH_WAIT|Single batch wait (s)|0.1 60|Delay after pressing E before checking how many eggs hatched.
HATCH_SETTLE_TIME|Hatch settle time (s)|0 60|Allow hatching animations to finish before opening menus.
BACKWARD_TIME|Step back (s)|0 10|Time holding S to move away from the egg for a counter scan.
FORWARD_TIME|Return forward (s)|0 10|Time holding W to return to the egg after a scan.
#OCR and movement
MENU_WAIT|Menu opening wait (s)|0 30|Allow My Pets to open before checking the screen.
MENU_CLOSE_WAIT|Menu closing wait (s)|0 30|Wait after closing My Pets before checking again.
MENU_RETRIES|Menu attempts|1 20|Maximum attempts to reach the required menu state.
MENU_EXTRA_BACKWARD_TIME|Extra retreat (s)|0 10|Additional backwards movement when the menu fails to open.
HATCH_REPOSITION_FORWARD|Initial return (s)|0 10|First movement towards the egg after an extra retreat.
HATCH_REPOSITION_STEP|Search step (s)|0.01 5|Duration of each additional forward movement when looking for hatching.
HATCH_REPOSITION_MAX_STEPS|Maximum search steps|0 30|Number of extra steps allowed before giving up.
HATCH_MOTION_SECONDS|Motion sampling (s)|0.1 10|Observe the central play area for hatch animation over this period.
HATCH_MOTION_SETTLE|Motion settle time (s)|0 10|Delay after repositioning before sampling movement.
HATCH_MOTION_PIXEL_DELTA|Pixel change threshold|1 255|Minimum colour difference for a pixel to count as changed.
HATCH_MOTION_FRACTION|Changed area (0–1)|0.01 1|Fraction of the sampled area that must change to recognise hatching. 0.18 means 18%.
#Recovery
HEALTH_CHECK_INTERVAL|Health check interval (s)|1 3600|How often to check for disconnection while hatching.
DISCONNECT_TEST_TIMEOUT|Disconnect test timeout (s)|1 7200|How long the manual recovery test waits for a real popup.
RECOVERY_ATTEMPTS|Recovery attempts|1 20|Maximum attempts to reconnect and restart a saved route.
RECOVERY_RETRY_WAIT|Recovery retry delay (s)|0 600|Time between failed recovery attempts.
ROUTE_RETRY_ATTEMPTS|Route retries|0 20|Maximum route replays after confirmed zero hatch progress.
ROUTE_RETRY_WAIT|Route retry delay (s)|0 60|Allow previous actions to finish before retrying.
ROUTE_RETRY_HUD_TIMEOUT|HUD timeout (s)|1 300|How long to wait for the normal game interface before route replay.
LEAVE_WAIT|Leave timeout (s)|1 300|Time to wait for the launcher after confirming a disconnect.
LEAVE_CONFIDENCE|Leave OCR confidence|0 100|Minimum OCR confidence to accept the Leave button. Lower values increase false positives.
#Launcher
LAUNCH_TIMEOUT|Sober timeout (s)|1 600|Maximum wait for Sober to open.
LOAD_TIMEOUT|Game loading timeout (s)|1 900|Maximum wait for game loading and the in-game interface.
LAUNCHER_POLL|Screen check interval (s)|0.05 10|Delay between checks of launcher screens.
LAUNCHER_MOUSE_SETTLE|Mouse settle time (s)|0 1|Wait after moving the pointer to a launcher button.
LAUNCHER_CLICK_HOLD|Click duration (s)|0.01 1|How long to hold the left button during launcher clicks.
RECENT_RETRY_DELAY|Recent game delay (s)|0.1 60|Wait before retrying a click on Recently Visited.
RECENT_CLICK_RETRIES|Recent game retries|0 15|Extra clicks allowed while Recently Visited is still visible.
#Gamescope
GAMESCOPE_WIDTH|Inner width (px)|640 3840|Game render width. Restart Gamescope to apply. Changing resolution may affect OCR and saved views.
GAMESCOPE_HEIGHT|Inner height (px)|360 2160|Game render height. Keep the same aspect ratio for consistent clicks.
GAMESCOPE_OUTPUT_WIDTH|Window width (px)|320 7680|Width of the outer Gamescope window on your desktop. Applies on relaunch.
GAMESCOPE_OUTPUT_HEIGHT|Window height (px)|180 4320|Height of the outer Gamescope window on your desktop. Applies on relaunch.
#Discord
WEBHOOK|Webhook URL|secret|Discord webhook for status messages. Stored separately on this computer. Clear to disable. Reset defaults leaves this unchanged.
DISCORD_ALERT_USER_ID|Alert user ID|id|Optional numeric Discord ID for alert mentions. Leave empty to send without a mention.
DISCORD_UPDATE_SECONDS|Status interval (s)|5 86400|Time between routine Discord updates.
DISCORD_STAGE_UPDATE_SECONDS|Stage update delay (s)|1 3600|Minimum time between updates when the macro changes stage.
DISCORD_ALERT_RETRY_SECONDS|Alert retry delay (s)|1 3600|Wait before retrying a failed alert.
"""
FIELDS={}
for line in OPTIONS.strip().splitlines():
    if line.startswith("#"):
        group=line[1:]
    else:
        key,label,kind,help_text=line.split("|")
        FIELDS[key]=(group,label,kind,help_text)
DEFAULTS={k:globals()[k] for k in FIELDS if k!="WEBHOOK"}


def parse_option(key,value):
    group,label,kind,_=FIELDS[key]
    v=str(value).strip()
    if kind=="bool":
        if v in ("True","False","1","0"):
            return v in ("True","1")
    elif kind=="position":
        if re.fullmatch(r"[+-]\d{1,4}[+-]\d{1,4}",v):
            return v
    elif kind=="id":
        if not v or re.fullmatch(r"\d{15,22}",v):
            return v
    elif kind=="secret":
        if not v or re.fullmatch(URL,v):
            return v
    elif kind in ("control","afk"):
        if v in (CONTROL_KEYS if kind=="control" else AFK_KEYS):
            return v
    else:
        lo,hi=kind.split()
        try:
            n=type(DEFAULTS[key])(v)
            if float(lo)<=n<=float(hi):
                return n
        except (ValueError,OverflowError):
            pass
        unit="a whole number" if type(DEFAULTS[key]) is int else "a number"
        raise ValueError(f"{label} needs {unit} from {lo} to {hi}.")
    raise ValueError(f"Check {label}.")


def parse_preferences(raw):
    if not isinstance(raw,dict):
        raise ValueError("Invalid settings file")
    result={k:parse_option(k,raw.get(k,v)) for k,v in DEFAULTS.items()}
    if result["EXIT_KEY"]==result["CAPTURE_KEY"]:
        raise ValueError("Stop and record click need different keys.")
    return result


def save_preferences(values,webhook=None):
    checked=parse_preferences(values)
    if webhook is not None:
        webhook=parse_option("WEBHOOK",webhook)
    with tempfile.NamedTemporaryFile("w",dir=CONFIG,delete=False) as f:
        json.dump(checked,f,indent=2)
    os.replace(f.name,SETTINGS_FILE)
    globals().update(checked)
    if webhook is not None:
        if webhook:
            with tempfile.NamedTemporaryFile("w",dir=CONFIG,delete=False) as f:
                f.write(webhook)
            os.replace(f.name,SECRET)
        else:
            SECRET.unlink(missing_ok=True)


def load_preferences():
    if SETTINGS_FILE.exists():
        try:
            globals().update(parse_preferences(json.loads(SETTINGS_FILE.read_text())))
        except (ValueError,OSError) as exc:
            print(f"Using default settings: {exc}",file=sys.stderr)


def key_label(key):
    return {"bracketleft":"[","bracketright":"]"}.get(key,key)


def open_preferences(app):
    from tkinter import ttk,messagebox
    if app.child is not None:
        return
    existing=getattr(app,"preferences_window",None)
    if existing is not None and existing.winfo_exists():
        existing.lift()
        return
    w=app.preferences_window=tk.Toplevel(app.root)
    w.withdraw()
    w.title("BGSI Settings")
    w.configure(bg=app.BG)
    w.transient(app.root)
    width=min(760,w.winfo_screenwidth()-40)
    height=min(690,w.winfo_screenheight()-90)
    w.geometry(f"{width}x{height}+{max(0,(w.winfo_screenwidth()-width)//2)}+{max(0,(w.winfo_screenheight()-height)//2)}")
    w.minsize(min(650,width),min(560,height))
    body=ttk.Frame(w,padding=(20,16))
    body.pack(fill="both",expand=True)
    top=ttk.Frame(body)
    top.pack(fill="x",pady=(0,14))
    ttk.Label(top,text="Settings",font=("Inter",22,"bold")).pack(side="left")
    find=tk.StringVar(w)
    def editable_entry(parent, variable, width, secret=False):
        # Native Tk entry avoids ttk theme/state interactions and explicitly
        # accepts keyboard focus on XFCE, including inside the scroll canvas.
        entry=tk.Entry(parent,textvariable=variable,width=width,state="normal",
                       takefocus=True,font=("Inter",10),bg="#252e3c",fg=app.TEXT,
                       insertbackground=app.TEXT,selectbackground=app.ACCENT,
                       selectforeground="#092a29",relief="flat",bd=5,
                       highlightthickness=1,highlightbackground="#465366",
                       highlightcolor=app.ACCENT,show="•" if secret else "")
        entry.bind("<Button-1>",lambda e:e.widget.focus_force(),add="+")
        return entry
    search=editable_entry(top,find,24)
    search.pack(side="right")
    ttk.Label(top,text="Search",style="Muted.TLabel").pack(side="right",padx=10)
    bottom=ttk.Frame(body)
    bottom.pack(side="bottom",fill="x",pady=(0,0))
    note=ttk.Label(body,text="Changes apply to the next run.",style="Muted.TLabel",wraplength=530)
    note.pack(side="bottom",anchor="w",pady=(10,8))
    nav=ttk.Frame(body)
    nav.pack(side="left",fill="y",padx=(0,12))
    scroll=ttk.Scrollbar(body,orient="vertical")
    scroll.pack(side="right",fill="y")
    c=tk.Canvas(body,bg=app.BG,highlightthickness=0,bd=0,yscrollincrement=12,
                yscrollcommand=scroll.set)
    c.pack(fill="both",expand=True,padx=(0,6))
    scroll.config(command=c.yview)
    panel=ttk.Frame(c)
    inside=c.create_window(0,0,window=panel,anchor="nw")
    c.bind("<Configure>",lambda e:c.itemconfigure(inside,width=e.width))
    panel.bind("<Configure>",lambda e:c.configure(scrollregion=c.bbox("all")))
    selected=tk.StringVar(w,value="General")
    groups=list(dict.fromkeys(f[0] for f in FIELDS.values()))
    buttons={}
    variables={}
    tips=[]
    entries={}
    def hide_tip(event=None):
        while tips:
            tips.pop().destroy()
    def show_tip(widget,key):
        hide_tip()
        _,label,kind,desc=FIELDS[key]
        text=desc
        if key in DEFAULTS:
            default=DEFAULTS[key]
            if kind=="bool":
                default="On" if default else "Off"
            text+=f"\n\nDefault: {default if default!='' else 'Empty'}"
            if " " in kind:
                text+="   •   Range: "+kind.replace(" "," – ")
        tip=tk.Toplevel(w)
        tips.append(tip)
        tip.withdraw()
        tip.overrideredirect(True)
        tip.configure(bg=app.ACCENT)
        tk.Label(tip,text=text,font=("Inter",10),bg="#253141",fg=app.TEXT,
                 justify="left",wraplength=300,padx=14,pady=12).pack(padx=1,pady=1)
        tip.update_idletasks()
        x=min(widget.winfo_rootx()+28,w.winfo_screenwidth()-tip.winfo_reqwidth()-8)
        y=min(widget.winfo_rooty()+24,w.winfo_screenheight()-tip.winfo_reqheight()-8)
        tip.geometry(f"+{max(0,x)}+{max(0,y)}")
        tip.deiconify()
        tip.lift()
    def wheel(e):
        hide_tip()
        if panel.winfo_height()>c.winfo_height():
            c.yview_scroll(-4 if e.num==4 or getattr(e,"delta",0)>0 else 4,"units")
        return "break"
    for event in ("<Button-4>","<Button-5>","<MouseWheel>"):
        w.bind(event,wheel)
    def close():
        hide_tip()
        w.destroy()
        app.preferences_window=None
    def reveal(row):
        if not row.winfo_ismapped():
            return
        top_y=row.winfo_y()
        bottom_y=top_y+row.winfo_height()
        if top_y<c.canvasy(0) or bottom_y>c.canvasy(c.winfo_height()):
            c.yview_moveto(max(0,top_y-28)/max(1,panel.winfo_height()))
    original_secret=SECRET.read_text().strip() if SECRET.exists() else ""
    for key,(category,label,kind,desc) in FIELDS.items():
        row=ttk.Frame(panel,style="Panel.TFrame",padding=(12,7))
        v=variables[key]=(tk.BooleanVar(w,value=globals()[key]) if kind=="bool"
            else tk.StringVar(w,value=original_secret if kind=="secret" else globals()[key]))
        if kind=="bool":
            field=ttk.Checkbutton(row,variable=v)
        elif kind in ("control","afk"):
            field=SoftCombobox(row,textvariable=v,state="readonly",width=13,
                               values=CONTROL_KEYS if kind=="control" else AFK_KEYS)
        else:
            field=editable_entry(row,v,15,kind=="secret")
        field.pack(side="right",padx=(6,0))
        field.bind("<FocusIn>",lambda e,r=row:reveal(r),add="+")
        help_icon=tk.Label(row,text="?",font=("Inter",10,"bold"),cursor="question_arrow",
                           bg="#293342",fg=app.ACCENT,width=2,takefocus=True)
        help_icon.pack(side="right",padx=4)
        for event in ("<Enter>","<FocusIn>","<Button-1>"):
            help_icon.bind(event,lambda e,k=key:show_tip(e.widget,k))
        for event in ("<Leave>","<FocusOut>"):
            help_icon.bind(event,hide_tip)
        title=ttk.Label(row,text=label,style="Panel.TLabel",wraplength=218)
        title.pack(side="left",fill="x",expand=True)
        entries[key]=(row,field)
    empty=ttk.Label(panel,text="No matching settings",style="Muted.TLabel")
    def render(*_):
        hide_tip()
        q=find.get().strip().casefold()
        for name,btn in buttons.items():
            btn.configure(style="Accent.TButton" if not q and selected.get()==name else "TButton")
        empty.pack_forget()
        visible=0
        for k,(row,field) in entries.items():
            row.pack_forget()
            group,label,kind,desc=FIELDS[k]
            if (q in f"{k} {group} {label} {desc}".casefold() if q else group==selected.get()):
                row.pack(fill="x",pady=(0,4))
                visible+=1
        if not visible:
            empty.pack(pady=16)
        c.yview_moveto(0)
    def choose(g):
        selected.set(g)
        find.set("")
    for name in groups:
        btn=buttons[name]=ttk.Button(nav,text=name,padding=(8,6),command=lambda g=name:choose(g))
        btn.pack(fill="x",pady=(0,4))
    find.trace_add("write",render)
    def reset():
        if messagebox.askyesno("Restore defaults","Reset all categories to their defaults? Your webhook and routes will stay unchanged. Save to apply.",parent=w):
            for key,value in DEFAULTS.items():
                variables[key].set(value)
            note.config(text="Defaults restored. Select Save to apply.",foreground=app.ACCENT)
    def save():
        values={}
        try:
            for key,v in variables.items():
                values[key]=parse_option(key,v.get())
            if values["EXIT_KEY"]==values["CAPTURE_KEY"]:
                key="CAPTURE_KEY"
                raise ValueError("Stop and record click need different keys.")
            for key in ("EXIT_KEY","CAPTURE_KEY","ANTI_AFK_KEY"):
                if values[key]==globals()[key]:
                    continue
                with KeyState((values[key],),display_name=HOST_DISPLAY):
                    pass
            hook=values.pop("WEBHOOK")
            save_preferences(values,hook if hook!=original_secret else None)
        except (RuntimeError,ValueError,OSError) as exc:
            choose(FIELDS[key][0])
            w.update_idletasks()
            entries[key][1].focus_set()
            reveal(entries[key][0])
            note.config(text=str(exc),foreground="#ffb18a")
            return
        close()
        app.route_changed()
        app.status.set("Settings saved. Changes apply on the next run.")
    ttk.Button(bottom,text="Restore defaults",command=reset).pack(side="left")
    ttk.Button(bottom,text="Save",style="Accent.TButton",command=save).pack(side="right")
    ttk.Button(bottom,text="Cancel",command=close).pack(side="right",padx=8)
    w.protocol("WM_DELETE_WINDOW",close)
    w.bind("<Escape>",lambda e:close())
    w.bind("<Control-f>",lambda e:search.focus_set())
    render()
    w.deiconify()
    w.wait_visibility()
    w.grab_set()
    w.lift()
    search.focus_force()


class Launcher:
    DESKTOP="Main desktop"
    VIRTUAL="Gamescope virtual display"

    def __init__(self,root):
        from tkinter import ttk,messagebox
        self.root=root
        self.ttk=ttk
        self.msg=messagebox
        self.child=None
        self.child_error=None
        self.child_action=""
        self.child_flag=""
        self.busy_controls=[]
        self.route_ready=False
        self.sober_open=None
        self.sober_probe_thread=None
        self.sober_probe_result=None
        self.sober_probe_generation=0
        self.settings=read_launcher_settings()
        default_mode=self.VIRTUAL if self.settings.get("mode")=="gamescope" else self.DESKTOP
        self.mode=tk.StringVar(value=default_mode)
        saved_macro_mode=self.settings.get("macro_mode","hatch")
        if saved_macro_mode in ("claim-chests","route-only") and self.settings.get("repeat_route") is True:
            saved_macro_mode="repeat-route"
        if saved_macro_mode not in MACRO_MODES:
            saved_macro_mode="hatch"
        self.macro_mode=tk.StringVar(value=MACRO_MODES[saved_macro_mode][0])
        self.macro_mode_info=tk.StringVar(value=MACRO_MODES[saved_macro_mode][1])
        self.route=tk.StringVar()
        self.route_info=tk.StringVar()
        self.display_info=tk.StringVar()
        self.status=tk.StringVar(value="Ready")
        root.title("BGSI Standalone")
        root.geometry("560x690")
        root.minsize(490,500)
        root.configure(bg="#10141b")
        # Same native-window theme as the existing timeline editor.
        RouteEditor.theme(self)
        # Launcher-only styling: leave the timeline editor unchanged.
        style=ttk.Style(root)
        style.configure("Launcher.TCombobox", padding=(12,9), arrowsize=16,
                        fieldbackground="#252e3c", background="#252e3c",
                        foreground=self.TEXT, arrowcolor=self.ACCENT,
                        bordercolor="#465366", lightcolor="#465366",
                        darkcolor="#465366", relief="flat",
                        selectbackground="#252e3c", selectforeground=self.TEXT)
        style.map("Launcher.TCombobox",
                  fieldbackground=[("readonly", "#252e3c")],
                  background=[("pressed", "#465366"), ("active", "#465366")],
                  bordercolor=[("focus", self.ACCENT), ("active", "#58738e")],
                  lightcolor=[("focus", self.ACCENT)],
                  darkcolor=[("focus", self.ACCENT)],
                  foreground=[("readonly", self.TEXT)])
        # Tk's combobox popup uses a native Listbox rather than ttk styling.
        root.option_add("*TCombobox*Listbox.background", "#252e3c")
        root.option_add("*TCombobox*Listbox.foreground", self.TEXT)
        root.option_add("*TCombobox*Listbox.selectBackground", "#2b4148")
        root.option_add("*TCombobox*Listbox.selectForeground", self.TEXT)
        root.option_add("*TCombobox*Listbox.font", "{Inter} 11")
        root.option_add("*TCombobox*Listbox.borderWidth", 0)
        root.option_add("*TCombobox*Listbox.highlightThickness", 0)
        frame=ttk.Frame(root,padding=(8,22,8,22))
        frame.pack(fill="both",expand=True)
        frame.columnconfigure(0,weight=1)
        header=ttk.Frame(frame)
        header.grid(row=0,column=0,columnspan=2,sticky="ew",pady=(0,18))
        ttk.Button(header,text="Settings",command=lambda:open_preferences(self)).pack(side="right")
        ttk.Label(header,text="BGSI Standalone",font=("Inter",22,"bold")).pack(anchor="w",pady=(0,4))
        ttk.Label(header,text="Macro startup and route management",style="Muted.TLabel").pack(anchor="w")
        ttk.Label(frame,text="Sober display",font=("Inter",10,"bold")).grid(row=1,column=0,sticky="w")
        self.display_menu=SoftCombobox(frame,textvariable=self.mode,state="readonly",
                                        style="Launcher.TCombobox",font=("Inter",11),
                                        values=(self.DESKTOP,self.VIRTUAL))
        self.display_menu.grid(row=2,column=0,columnspan=2,sticky="ew",pady=(5,4))
        self.display_menu.bind("<<ComboboxSelected>>",self.display_changed)
        ttk.Label(frame,textvariable=self.display_info,style="Muted.TLabel",wraplength=450).grid(
            row=3,column=0,columnspan=2,sticky="w",pady=(0,16))
        ttk.Label(frame,text="Macro mode",font=("Inter",10,"bold")).grid(row=4,column=0,sticky="w")
        self.macro_menu=SoftCombobox(frame,textvariable=self.macro_mode,state="readonly",
                                     style="Launcher.TCombobox",font=("Inter",11),
                                     values=tuple(label for label,_ in MACRO_MODES.values()))
        self.macro_menu.grid(row=5,column=0,columnspan=2,sticky="ew",pady=(5,4))
        self.macro_menu.bind("<<ComboboxSelected>>",self.macro_mode_changed)
        ttk.Label(frame,textvariable=self.macro_mode_info,style="Muted.TLabel",wraplength=450).grid(
            row=6,column=0,columnspan=2,sticky="w",pady=(0,16))
        ttk.Label(frame,text="Saved routes",font=("Inter",10,"bold")).grid(row=7,column=0,sticky="w")
        route_buttons=ttk.Frame(frame)
        route_buttons.grid(row=8,column=0,columnspan=2,sticky="ew",pady=(5,4))
        route_buttons.columnconfigure(0,weight=1)
        self.route_menu=SoftCombobox(route_buttons,textvariable=self.route,state="readonly",
                                     style="Launcher.TCombobox",font=("Inter",11),width=12)
        self.route_menu.grid(row=0,column=0,sticky="nsew",padx=(0,8))
        self.route_menu.bind("<<ComboboxSelected>>",self.route_changed)
        ttk.Button(route_buttons,text="New route",command=self.new_route).grid(row=0,column=1,sticky="ns",padx=(0,8))
        ttk.Button(route_buttons,text="Rename route",command=self.rename_route).grid(row=0,column=2,sticky="ns")
        ttk.Label(frame,textvariable=self.route_info,style="Muted.TLabel",wraplength=450).grid(
            row=9,column=0,columnspan=2,sticky="w",pady=(0,14))
        tools=ttk.Frame(frame)
        tools.grid(row=11,column=0,columnspan=2,sticky="ew")
        for i in range(3):
            tools.columnconfigure(i,weight=1)
        self.record_button=ttk.Button(tools,text="Record route",command=self.record)
        self.record_button.grid(row=0,column=0,sticky="ew",padx=(0,4))
        ttk.Button(tools,text="Edit route",command=lambda:self.launch("--edit-route","Route editor")).grid(
            row=0,column=1,sticky="ew",padx=4)
        self.test_button=ttk.Button(tools,text="Test route",command=lambda:self.launch("--test-route","Route test"))
        self.test_button.grid(row=0,column=2,sticky="ew",padx=(4,0))
        self.camera_button=ttk.Button(tools,text="Save camera view",command=self.capture_camera)
        self.camera_button.grid(row=1,column=0,columnspan=3,sticky="ew",pady=(8,0))
        ttk.Separator(frame,orient="horizontal").grid(row=12,column=0,columnspan=2,sticky="ew",pady=16)
        self.launch_start_button=ttk.Button(frame,text="Launch Sober and Start",style="Accent.TButton",
                                     command=lambda:self.launch("--launch-and-start","Macro"))
        self.launch_start_button.grid(row=13,column=0,columnspan=2,sticky="ew")
        extras=ttk.Frame(frame)
        extras.grid(row=14,column=0,columnspan=2,sticky="ew",pady=(8,0))
        extras.columnconfigure(0,weight=1)
        extras.columnconfigure(1,weight=1)
        self.start_button=ttk.Button(extras,text="Start Macro",command=lambda:self.launch("--start-macro","Macro"))
        self.start_button.grid(row=0,column=0,sticky="ew",padx=(0,4))
        ttk.Button(extras,text="Open Sober only",command=lambda:self.launch("--open-sober","Open Sober")).grid(
            row=0,column=1,sticky="ew",padx=(4,0))
        frame.rowconfigure(15,weight=1)
        ttk.Label(frame,textvariable=self.status,style="Muted.TLabel",wraplength=450).grid(
            row=16,column=0,columnspan=2,sticky="w",pady=(12,0))
        self.display_changed()
        self.watch_sober()
        root.update_idletasks()
        root.minsize(max(490,root.winfo_reqwidth()),max(500,root.winfo_reqheight()))

    # RouteEditor.theme uses these colour attributes.
    BG,PANEL,TRACK,TEXT,MUTED,ACCENT,GRID=(RouteEditor.BG,RouteEditor.PANEL,RouteEditor.TRACK,
        RouteEditor.TEXT,RouteEditor.MUTED,RouteEditor.ACCENT,RouteEditor.GRID)

    def virtual(self):
        return self.mode.get()==self.VIRTUAL

    def update_launch_button(self):
        available=self.child is None and self.route_ready and self.sober_open is False
        self.launch_start_button.configure(state="normal" if available else "disabled")

    def watch_sober(self):
        """Refresh launch availability without blocking the Tk event loop."""
        if self.child is None:
            result=self.sober_probe_result
            if result is not None:
                self.sober_probe_result=None
                generation,running=result
                if generation==self.sober_probe_generation:
                    self.sober_open=running
                    self.update_launch_button()
            if self.sober_probe_thread is None or not self.sober_probe_thread.is_alive():
                generation=self.sober_probe_generation
                def probe():
                    # Only read process/window state from this background thread.
                    try:
                        running=sober_is_running()
                    except OSError:
                        running=None
                    self.sober_probe_result=(generation,running)
                self.sober_probe_thread=threading.Thread(target=probe,daemon=True)
                self.sober_probe_thread.start()
        self.root.after(1000,self.watch_sober)

    def selected_macro_mode(self):
        return next((key for key,(label,_) in MACRO_MODES.items()
                     if label==self.macro_mode.get()),"hatch")

    def macro_mode_changed(self,event=None):
        self.macro_mode_info.set(MACRO_MODES[self.selected_macro_mode()][1])
        self.store_selection()

    def store_selection(self):
        try:
            remember_route(self.virtual(),self.route.get(),self.selected_macro_mode())
        except OSError as e:
            self.status.set("Could not save launcher preference: "+str(e))

    def display_changed(self,event=None):
        mode="gamescope" if self.virtual() else "desktop"
        if self.virtual():
            self.display_info.set("Separate virtual X11 display (automatically detected).")
        else:
            self.display_info.set(f"Normal desktop ({HOST_DISPLAY or 'X11'}); Sober must remain focused.")
        prefs=read_launcher_settings()
        self.refresh_routes(self.route.get() or prefs.get("shared_route",prefs.get(mode,DEFAULT_ROUTE)))

    def refresh_routes(self,selected=None):
        names=route_names(self.virtual())
        self.route_menu.configure(values=names)
        preferred=selected if isinstance(selected,str) else self.route.get()
        self.route.set(preferred if preferred in names else DEFAULT_ROUTE)
        self.route_changed()

    def route_changed(self,event=None):
        name=self.route.get()
        if not name:
            return
        path=route_path(self.virtual(),name)
        try:
            route=optional_route(path)
            ready=route is not None
            if ready:
                self.route_info.set(f"{route[1]:.1f}s recorded · {len(route[2])} mouse clicks"+(" · Shared camera" if (CONFIG/"camera-view.json").exists() else ""))
            else:
                self.route_info.set("Empty route — open BGSI and record, or add actions in the editor.")
        except (RuntimeError,OSError) as e:
            ready=False
            self.route_info.set(str(e))
        self.route_ready=ready
        self.update_launch_button()
        self.start_button.configure(state="normal" if ready else "disabled")
        self.test_button.configure(state="normal" if ready else "disabled")
        self.camera_button.configure(state="normal" if ready else "disabled")
        self.store_selection()

    def new_route(self):
        name=ask_new_route(self.root,self.virtual())
        if name:
            self.refresh_routes(name)
            self.status.set(f"Created {name}. Record it or open the editor.")

    def rename_route(self):
        if self.child is not None:
            return
        name=ask_rename_route(self.root,self.virtual(),self.route.get())
        if name:
            self.refresh_routes(name)
            self.status.set(f"Renamed route to {name}.")

    def record(self):
        path=route_path(self.virtual(),self.route.get())
        if path.exists() and not is_route_draft(path):
            if not self.msg.askyesno("Replace recording",
                    f"Record over {self.route.get()}? The recording for this route will be replaced only if recording succeeds.",
                    parent=self.root):
                return
        if not self.msg.askokcancel("Record route",
                f"First enter BGSI on the selected display. When recording begins in {COUNTDOWN}s, "
                f"use keys normally, {key_label(CAPTURE_KEY)} to capture and click mouse positions, and {key_label(EXIT_KEY)} to save.",
                parent=self.root):
            return
        self.launch("--record","Recording")

    def capture_camera(self):
        if self.msg.askokcancel("Save camera view",
                f"At the teleport point, close the map and face your route. Leave the mouse still while the macro zooms in, measures both tilt limits and saves the halfway view. Press {key_label(EXIT_KEY)} to cancel. "
                f"After OK, focus Sober within {COUNTDOWN} seconds. This updates the shared view for ALL Desktop and Gamescope routes.",
                parent=self.root):
            self.launch("--save-camera","Camera capture")

    def launch(self,flag,action):
        if self.child is not None:
            return
        if flag=="--launch-and-start":
            # Recheck just before spawning, so even a click between two
            # background probes cannot launch over an existing Sober.
            self.sober_open=sober_is_running()
            self.update_launch_button()
            if self.sober_open:
                self.status.set("Sober is already open. Use Start Macro.")
                return
        if flag=="--test-route" and not self.msg.askokcancel("Test route",
                f"Start inside BGSI and focus Sober within {COUNTDOWN}s. Press {key_label(EXIT_KEY)} to cancel.",parent=self.root):
            return
        self.store_selection()
        command=[sys.executable,str(Path(__file__).resolve()),
                 "--gamescope" if self.virtual() else "--desktop","--route",self.route.get(),
                 "--macro-mode",self.selected_macro_mode()]
        if flag:
            command.append(flag)
        # Child retains the existing terminal logs, lock and input routing.
        # Capture its stderr for an actionable error even when double-clicked.
        err=tempfile.TemporaryFile(mode="w+b")
        try:
            self.child=subprocess.Popen(command,stderr=err)
        except OSError as e:
            err.close()
            self.msg.showerror("Cannot start",str(e),parent=self.root)
            return
        self.child_error=err
        self.child_action=action
        self.child_flag=flag
        self.sober_probe_generation+=1
        self.sober_probe_result=None
        self.status.set(action+" running…")
        if flag in ("--edit-route","--open-sober"):
            # Keep the launcher visible while editing or opening Sober only.
            # Prevent conflicting actions until the child releases its lock.
            def descendants(widget):
                for child in widget.winfo_children():
                    yield child
                    yield from descendants(child)
            self.busy_controls=[]
            for widget in descendants(self.root):
                if isinstance(widget,(self.ttk.Button,self.ttk.Combobox,self.ttk.Checkbutton)):
                    self.busy_controls.append((widget,widget.cget("state")))
                    widget.configure(state="disabled")
        else:
            self.root.withdraw()
        self.root.after(250,self.poll_child)

    def poll_child(self):
        if self.child is None:
            return
        code=self.child.poll()
        if code is None:
            self.root.after(250,self.poll_child)
            return
        err=self.child_error
        err.seek(0,os.SEEK_END)
        size=err.tell()
        err.seek(max(0,size-3000))
        detail=err.read().decode(errors="replace").strip()
        err.close()
        self.child=None
        self.child_error=None
        for widget,previous_state in self.busy_controls:
            widget.configure(state=previous_state)
        self.busy_controls.clear()
        opened_sober_only=self.child_flag=="--open-sober"
        # Successful Open Sober is already proof of a running client. For
        # other actions, wait for a fresh probe before enabling launch.
        self.sober_open=True if opened_sober_only and code==0 else None
        mode="gamescope" if self.virtual() else "desktop"
        self.refresh_routes(read_launcher_settings().get("shared_route",self.route.get()))
        self.child_flag=""
        # The launcher was never withdrawn for Open Sober only. Avoid
        # raising it over the game or stealing focus as the child exits.
        if not opened_sober_only:
            self.root.deiconify()
        if code==0:
            if opened_sober_only:
                self.status.set("Sober ready — join BGSI manually or start the macro.")
            else:
                self.status.set(self.child_action+" finished.")
        else:
            self.status.set(self.child_action+f" stopped (exit {code}).")
            self.msg.showerror(self.child_action,detail or f"Process exited with status {code}.",parent=self.root)


def launch_gui():
    root=tk.Tk()
    set_gui_font(root)
    Launcher(root)
    root.mainloop()


if __name__=="__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--version",action="version",version=SCRIPT_VERSION)
    displays=parser.add_mutually_exclusive_group()
    displays.add_argument("--gamescope",action="store_true",help="Run Sober on a separate Gamescope display; use window capture")
    displays.add_argument("--desktop",action="store_true",help="Run directly on the main display, bypassing the startup window")
    parser.add_argument("--route",default=DEFAULT_ROUTE,help="Named route for the selected display (default: Default)")
    parser.add_argument("--macro-mode",choices=tuple(MACRO_MODES),default="hatch",
                        help="Select a macro mode (default: hatch)")
    parser.add_argument("--repeat-route",action="store_true",
                        help=argparse.SUPPRESS)
    modes=parser.add_mutually_exclusive_group()
    modes.add_argument("--gamescope-input-control",action="store_true",help=argparse.SUPPRESS)
    modes.add_argument("--host-cursor-control",action="store_true",help=argparse.SUPPRESS)
    modes.add_argument("--camera-guard",action="store_true",help=argparse.SUPPRESS)
    modes.add_argument("--configure",action="store_true")
    modes.add_argument("--demo",action="store_true")
    modes.add_argument("--launch-and-start",action="store_true",help="Launch Sober when closed, join BGSI, replay the route and start tracking")
    modes.add_argument("--start-macro",action="store_true",help="Use already-open Sober, join BGSI if needed, replay the route and start tracking")
    modes.add_argument("--at-egg",action="store_true",help="Start tracking at the egg without auto-joining or replaying the route")
    modes.add_argument("--setup-recovery",action="store_true")
    modes.add_argument("--save-camera",action="store_true")
    modes.add_argument("--record",action="store_true")
    modes.add_argument("--open-sober",action="store_true",help="Open Sober on the selected display without joining")
    modes.add_argument("--test-route",action="store_true")
    modes.add_argument("--test-recovery",action="store_true",help="Wait for and recover from a real disconnect popup")
    modes.add_argument("--test-relaunch",action="store_true",help="Intentionally restart Sober to test the launcher")
    modes.add_argument("--test-rejoin",action="store_true",help="Test joining with Sober already open")
    modes.add_argument("--test-home","--test-launcher",action="store_true",help="Screenshot and recognise launcher without sending inputs")
    modes.add_argument("--edit-route","--editor",action="store_true",help="Open the graphical route timeline editor")
    args = parser.parse_args()
    MACRO_MODE=args.macro_mode
    if args.repeat_route:
        if MACRO_MODE=="hatch":
            parser.error("Use --macro-mode repeat-route to repeat a route")
        MACRO_MODE="repeat-route"
    if MACRO_MODE!="hatch" and (args.at_egg or args.demo):
        parser.error("--at-egg and --demo require hatch mode")
    CONFIG.mkdir(mode=0o700,parents=True,exist_ok=True)
    CONFIG.chmod(0o700)
    load_preferences()
    if not (args.camera_guard or args.host_cursor_control or args.gamescope_input_control):
        migrate_camera_view()
    if args.camera_guard:
        try:
            camera_guard_helper(args.gamescope)
        except Exception as exc:
            print("ERROR "+str(exc).replace("\n"," ")[:240],flush=True)
            print(f"Camera lock unavailable: {exc}",file=sys.stderr,flush=True)
            sys.exit(1)
        sys.exit(0)
    if args.host_cursor_control:
        try:
            host_cursor_control()
        except (OSError,RuntimeError) as exc:
            print(f"Optional desktop cursor control unavailable: {exc}",file=sys.stderr,flush=True)
        sys.exit(0)
    if args.gamescope_input_control:
        try:
            gamescope_input_control()
        except (OSError,RuntimeError,tk.TclError) as exc:
            print(f"Optional Gamescope input control unavailable: {exc}",file=sys.stderr,flush=True)
        sys.exit(0)
    if len(sys.argv)==1:
        print(f"BGSI {SCRIPT_VERSION} | {Path(__file__).resolve()}",flush=True)
        launch_gui()
        sys.exit(0)
    GAMESCOPE_MODE=args.gamescope
    if GAMESCOPE_MODE:
        MONITOR=1
    try:
        select_route(args.route)
    except ValueError as e:
        parser.error(str(e))
    if GAMESCOPE_MODE:
        if not (args.configure or args.demo):
            import shutil
            for cmd in ("gamescope","ffmpeg","xwininfo","xprop","xdotool","tesseract","flatpak"):
                if not shutil.which(cmd):
                    raise SystemExit("Missing command for --gamescope: "+cmd)
            if "steamcompmgr" in x_tree(HOST_DISPLAY).lower():
                raise SystemExit("Run --gamescope from your normal desktop terminal, without DISPLAY=:1")
            print("Gamescope mode: separate input and capture, shared routes",flush=True)
    print(f"BGSI {SCRIPT_VERSION} | {Path(__file__).resolve()}",flush=True)
    print(f"Route: {ROUTE_NAME} ({'Gamescope' if GAMESCOPE_MODE else 'Desktop'}) | Mode: {MACRO_MODES[MACRO_MODE][0]}",flush=True)
    if args.configure:
        configure()
    else:
        with (CONFIG/"running.lock").open("a") as lock:
            try:
                fcntl.flock(lock,fcntl.LOCK_EX|fcntl.LOCK_NB)
            except BlockingIOError:
                raise SystemExit("Tracker already running")
            try:
                if not GAMESCOPE_MODE and not (args.demo or args.edit_route or args.setup_recovery):
                    if not sober_ids(x_tree(HOST_DISPLAY)) and discover_gamescope():
                        raise RuntimeError("Sober is already on Gamescope. Choose Gamescope, or close it before using the desktop.")
                if args.setup_recovery:
                    recovery_cli("setup")
                elif args.save_camera:
                    save_camera_view()
                elif args.record:
                    recovery_cli("record")
                elif args.open_sober:
                    open_sober_only()
                elif args.test_route:
                    recovery_cli("test-route")
                elif args.test_recovery:
                    recovery_cli("test-recovery")
                elif args.test_relaunch:
                    recovery_cli("test-relaunch")
                elif args.test_rejoin:
                    recovery_cli("test-rejoin")
                elif args.test_home:
                    test_home_only()
                elif args.edit_route:
                    edit_route_gui()
                elif args.start_macro:
                    if choose_game_window() is None:
                        raise RuntimeError("Sober is not open on the selected display. Use Launch Sober and Start.")
                    overlay(False,auto_join=True,allow_launch=False)
                elif args.launch_and_start:
                    if sober_is_running() or choose_game_window() is not None:
                        raise RuntimeError("Sober is already open. Use Start Macro.")
                    overlay(False,auto_join=True,allow_launch=True)
                else:
                    overlay(args.demo,auto_join=AUTO_JOIN_ON_START and not args.at_egg)
            except (RuntimeError,subprocess.SubprocessError,InterruptedError) as e:
                raise SystemExit(str(e)) from None
            except KeyboardInterrupt:
                raise SystemExit("Stopped") from None
