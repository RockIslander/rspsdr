# RSPSDR

A small desktop receiver for the **SDRplay RSP1** on Linux, built for listening
to the HF amateur bands, the shortwave broadcast bands, and VHF and UHF from
the airband up to the 900 MHz land mobile channels. The window opens on its
own name and mark, and the same artwork ships as `rspsdr.svg` for the menu
entry and the task bar.

Live spectrum, a waterfall, and full tuning / gain / demodulation controls:
**AM, synchronous AM, USB, LSB, CW and narrow FM**, with switchable **noise
reduction** and **saved memory channels**.

![the app](docs/gui_view.png)

## Quick start

```bash
./install.sh          # per-user install into ~/.local, no root needed
rspsdr                # launch the GUI
rspsdr --check        # what hardware and audio it can see
```

The application used to be called RSP1 Listener. `rsp1-listener` is still
installed as an alias for `rspsdr`, the old menu entry and the old copy of the
code are removed by the installer, and saved memory channels are brought forward
from `~/.config/rsp1_listener/` the first time the app looks for its config
(the old file is copied, never moved, so it is still there as a fallback).

Or run it straight from the source tree without installing:

```bash
python3 -m rspsdr
```

## Requirements

Runtime, all available from the Debian/Ubuntu archives:

| Component | Package | Why |
|---|---|---|
| SoapySDR Python bindings | `python3-soapysdr` | **apt only** — there is no PyPI wheel |
| SDRplay driver | `soapysdr-module-sdrplay3` + the SDRplay API service | talks to the RSP1 |
| Qt 6 bindings | `python3-pyqt6`, `python3-pyqt6.qtmultimedia` | the GUI and audio |
| Plotting | `python3-pyqtgraph` | spectrum and waterfall |
| Numerics | `python3-numpy`, `python3-scipy` | DSP, and the FFT (see below) |
| FT8 decoder *(optional)* | `wsjtx` | decoding FT8 — see below |

```bash
sudo apt install python3-soapysdr soapysdr-module-sdrplay3 python3-pyqtgraph \
                 python3-pyqt6.qtmultimedia python3-numpy python3-scipy
```

WSJT-X is optional and only needed for FT8 (`sudo apt install wsjtx`): it ships
`jt9`, the FT8 decoder the mode drives. Everything else — including the whole
FT8 suite in `tests/` when `ft8sim` is not there to test with — works without it,
and the FT8 mode says what is missing rather than pretending to decode.

The RSP1 also needs the vendor API and its daemon:

```bash
systemctl status sdrplay        # should be active (running)
SoapySDRUtil --find             # should print "driver = sdrplay"
```

## Installing from a Debian package

```bash
sudo apt install ./rspsdr_1.3.0_all.deb     # apt, not dpkg: it pulls the deps
```

The package is architecture-independent and installs:

| Path | What |
|---|---|
| `/usr/bin/rspsdr` | the launcher, plus `rsp1-listener` as a symlink to it |
| `/usr/lib/python3/dist-packages/rspsdr/` | the module, where Debian's own python3 looks for it |
| `/usr/share/applications/rspsdr.desktop` | the menu entry |
| `/usr/share/icons/hicolor/scalable/apps/rspsdr.svg` | the icon |
| `/usr/share/doc/rspsdr/` | this README, the copyright and the changelog |

It depends on the runtime pieces in the table above except the SDRplay module
and the vendor API, which are not in Debian and so are recommended rather than
required: the package installs and its `--check` runs on a plain Debian system,
and reports what is missing if the radio is not there yet.

Remove it with `sudo apt remove rspsdr` (your saved channels in
`~/.config/rspsdr/` are left alone — they are yours, not the package's).

> **If you have used `./install.sh`** as well, `~/.local/bin/rspsdr` comes
> first in `PATH` and shadows the packaged one. Remove the per-user copy with
> `./install.sh uninstall` so there is only one RSPSDR on the machine.

## Building the package

```bash
dpkg-buildpackage -us -uc -b        # leaves ../rspsdr_1.3.0_all.deb
DEB_OUT=dist debian/rules binary    # or build it into dist/ instead
```

The build needs `dpkg-dev` and nothing else — RSPSDR is pure Python, so
`debian/rules` stages the tree and calls `dpkg-deb` directly rather than
requiring debhelper. `debian/rules test` runs the offline test suite; it is
kept out of the package build, which must not need Qt or a sound card.

A source package (`rspsdr_1.3.0.dsc` and its `.tar.xz`) is built with
`dpkg-source -b .` from a directory named `rspsdr-1.3.0`, which is the name
`3.0 (native)` gives the tarball's root. Build products, caches and test output
are excluded by `debian/source/options`, so a tarball built straight after a
compile is still clean.

## Using it

The radio starts automatically when the window opens.

**Tuning**

| Action | Result |
|---|---|
| Click or drag on the spectrum / waterfall | tune to that frequency |
| Right-click | re-centre the spectrum there |
| Mouse wheel over the spectrum | step the tuning up / down |
| Mouse wheel over the waterfall | zoom the picture in / out |
| `‹` `›` over the waterfall | page the view left / right by half a window |
| `◀` `▶` buttons, or the dial box itself | step / type a frequency |
| **Jump to band…** | 160 m … 70 cm, every shortwave metre band, and the VHF/UHF service bands |
| **Presets…** | grouped into Ham, Time, Broadcast, Utility, Aviation, Marine and Weather: FT8 & WSPR calling, WWV/CHU time, broadcasts, airband, weather satellites, marine and NOAA weather |
| **A** **B** **⇄** beside the dial | two tuning registers; each keeps its own frequency, mode, filter and CW pitch, and ⇄ exchanges them |
| **Centre** box, in Settings | move the received window without changing where you listen |

Clicking or tuning near the edge of the window re-centres the receiver
automatically, so the signal you are listening to stays on screen. The limit is
the visible window, not the receiver span, so this keeps working when you are
zoomed in. A **drag** follows the pointer exactly: the window is left alone
until the button comes up, so the frequency under the cursor does not move
while you are holding it, and then it follows the dial in one step. For the
duration of the gesture the pointer-to-frequency mapping is frozen at what the
axis showed when the button went down, so nothing that repaints meanwhile — a
re-centre commanded just before it, a resize, the window following the dial —
can shift the frequency out from under the hand. A click or drag reads its
frequency from the scale the picture is drawn against, so it lands on the
frequency the labels show.

**A/B tuning registers** — the **A** and **B** buttons at the right of the
reading under the dial are two tuning registers. The lit one is the dial: it
follows everything you tune and change. Pressing the other recalls what it
was holding — frequency, mode, filter width and CW pitch — and remembers what
the one you left was set to, so switching between two stations is one click.
**⇄** swaps the contents of the two registers, so the active dial takes the
other's tuning. Both registers are remembered between runs.

**Band stack memory** — every band keeps the last frequency, mode, filter
width and CW pitch it was used with. Jump to a band you have visited before
— from the band buttons, the **Jump to band…** list, a preset, a memory
channel or by typing its frequency — and the button takes you back where you
left it rather than to the reference channel; a band you have never used
still opens on its reference channel as before. A mode or filter change while
sitting on a band updates that band's entry, and the stack is remembered
between runs. The status line says when a band button has gone back to a
remembered frequency.

**Band markers** — the band plan is drawn where you tune it: a dashed rule at
each amateur, shortwave, VHF and UHF band edge on both the spectrum and the
waterfall, and the band's name along the top of each, so a carrier is where it
is *and* inside 40 m. The markers follow the zoom and are only drawn for bands in view;
a band too narrow on screen to name is left as its two edges rather than given
a label that would sit over the band next door. **Band markers** in the
settings pane turns them off, and is remembered.

**Mode and filter** — `AM` (envelope), `SAM` (synchronous, holds up much better
on a fading shortwave signal), `USB`, `LSB`, `CW` (with adjustable pitch), and
`NFM`. Choosing a mode picks a sensible filter width; override it with the
**Filter** box. The shaded band on the spectrum shows the passband the
demodulator is really using: either side of the dial for AM/SAM/NFM, the side
*above* the dial for USB, *below* it for LSB, and on the dial plus the pitch for
CW. So the picture tells you the mode — it no longer looks like AM whichever one
you pick.

**Airband** — the civil aviation VHF band is in the plan too: 108–118 MHz is the
navigation block (VOR and ILS carriers, AM with a subcarrier on them) and
118–137 MHz is voice — tower, ground, approach, ATIS and VOLMET — all of it AM
on channels 25 kHz apart. Europe's 8.33 kHz channels cut each of those in three
(118.008333, 118.016667, 118.025 …), and the **8.33 kHz** step in the list takes
them on that grid, rounding once at the end — a rounded 8333 Hz added three
times would leave the dial at 118.024999. That step or **25 kHz**, with the
6 kHz AM filter, is what to tune the band with. The band
markers name both blocks, **Jump to band…** lands on guard (121.500) rather than
in the middle of the airband, and **Presets…** jumps to Air guard (121.500, the emergency channel and the one to
check an antenna against), UNICOM and air-to-air — airport frequencies differ
from field to field, so the presets are the three that mean the same thing
anywhere. It needs a VHF antenna: an HF wire hears very little at 120 MHz, and
a discone or a whip outside the window does better.

**Gain** — `RF AGC` lets the radio set its own level. With it off, **IF gain**
(20–59 dB) is the main control; use the least gain that still lifts the noise
floor off the bottom of the waterfall. **RF gain** (0–3) trades sensitivity for
overload immunity. **Tuner BW** sets the analogue filter; *Auto* tracks the
sample rate. They are in the settings pane with the rest of the receiver's own
settings — the sample rate, the Centre box and the FFT — rather than among the
controls the hand is on while listening.

**The signal meters** — a bar across the row just above the picture and a large
analogue needle in the top-right corner of the main card, inside the same inner
margin as the frequency display and the rows under it. The needle fills that
corner: it is as tall as the control column beside it and keeps its face's
proportion, so its scale, lettering and strokes grow with it rather than
leaving empty space around a fixed box. Both show the same
number with the same scale, ballistics and calibration, so they never disagree.
The bar runs the whole width of its row, with the scale printed across it — S1
to S9 and then +20/+40/+60 dB — and the exact reading in figures at its
right-hand end. The needle sits on a dial in the SDRME layout, with the same
marks wrapped around an arc. Both meters have the same three faces (**Face**):
Amber, the default, follows the colour scheme and takes the colour of the
frequency panel — the same gradient and ink, so under SDRME it is amber like
the frequency display, under Night it is cyan, and so on — with the scheme's
marker colour for the bar fill and the needle. Dark and Cream are the fixed
glass of the later radios and the older analogue sets. When the window is too
narrow to hold the needle beside the controls, the
needle hides rather than making the window taller than the screen; the bar
meter is still above the picture. Both are painted from one table of marks,
the printed-dial
convention: evenly spaced *by mark* rather than linear in dB, S1 to S9 in the
first three fifths of the scale and the 10 dB steps above them in the rest, so
the top of the scale is compressed the way a printed dial is. Both carry the
peak marker.
The scale is the IARU recommendation — S9 is −73 dBm, i.e. 50 µV into 50 Ω at
the antenna socket, and each S unit below it is 6 dB — and both meters have the
recommended quasi-peak ballistics: up in about 10 ms, down with a 500 ms time
constant, with a **Peak** marker holding the highest level for half a second so
a signal that comes and goes between two repaints is not missed. A bar can only
be read to the distance between two of its marks (3 dB below S9, 5 dB above),
which is why the exact figure is printed beside it ("S9 +20 dB   −53 dBm
−25.0 dBFS"). Its own controls — the calibration, the peak marker and the face —
are in the settings sidebar.

It measures the level *inside the filter you are listening to*, taken before the
audio AGC, the noise reduction, the squelch and the volume. So it does not
follow the volume control, it does not care how hard the NR is working, and it
still shows a signal you cannot hear because the squelch is shut — measured, the
level it reads is bit-for-bit the same with the volume at 2 % as at full, and a
receiver that is silent because the squelch closed reads its signal as ever. A
carrier 18 kHz away moves the status bar's level but not the meter (15.7 dB
against 0.00 dB in the chain test). What it will *not* do is pretend to an
absolute accuracy the hardware has not got: the level comes from the ADC after
the gain stages, so a dBFS figure means nothing until something known is
attached, and the meter asks for that one number as **S9 at** — the dBFS
reading that is to count as S9. The default comes from measurements on a real
RSP1 (2 MSps, 6 kHz AM, the default IF gain of 40 dB): a whole band of HF noise
reads S6.7 on 31 m, S6.2 on 41 m and S5.3 on 19 m, and a 10 dB change of gain
moves the bar by exactly 10 dB (measured at 9.805 MHz: −71.9 dBFS with the
IF gain box at 50, −61.9 at 40), which is what makes one calibration hold
wherever the gain is left. The low end of the scale is the calibration's
business rather than the hardware's: S1 is −121 dBm, under this receiver's own
noise floor even at its lowest gain, where the noise still reads S3.8. Attach a
signal generator, or tune something of known strength and read what `--selftest`
says it is, set
**S9 at** to that and the whole scale follows — including the reading the
headless report prints. Switching the receiver off empties the bar
rather than leaving it lit at the last signal, so a frozen
reading can never be mistaken for a station still being heard.

**The look of the window** — eleven colour schemes (**Theme**): *SDRME*, the
default, is the charcoal deck with an amber frequency display and amber needle
meter; *Night* is the near-black blue with a cyan trace the window had before;
*Midnight* is deep indigo with a lavender trace; *Ocean* is teal-black with an
aqua trace; *Violet* is dark plum with a bright violet trace; *Amber* is a valve
set, a black dial with amber markings; *Phosphor* is green cathode-ray glow;
*Slate* is neutral grey with one soft blue accent; *Mono* is black, white and
greys with only the tuning marker in colour; *Paper* is warm light, sepia ink on
cream; and *Daylight* is light, for a bright room, a laptop outdoors or a
projector. One
table sets the palette, the controls, the plots' own backgrounds and pens, the
grid and the passband wash, so a scheme is a name rather than a dozen hex values
scattered through two files. `--theme` opens in one without waiting to be
chosen, and the one you last chose is remembered.

**The waterfall is what the window is for.** Above it sits the SDRME-style
deck: the orange LCD frequency panel with its band readout, the Start button and
preset jump, the mode, step and band pills, and the memory bar. The dial is set
in 28 pt type, the largest in the window. Everything set once and then left alone
— the sample rate, the hardware centre, the gains, the FFT, the FFT's size, the
colour scheme, the CW pitch, the audio AGC, the meter's own setup and the
waterfall levels — is folded into a scrolling sidebar on the right instead of
taking rows from the picture.
The picture itself is divided by a splitter whose divider you can drag, and the
shares favour the history: the spectrum — the tuning aid — stops at 200 px in a
very tall window and yields to the waterfall first in a short one, so what the
divider really decides is how quickly the waterfall takes the rest. The
frequency scale is drawn once, under the spectrum. The dB scale is an overlay
inside the spectrum rather than a reserved column, so its labels sit over the
left edge of the trace; the waterfall uses the full width of the picture area
too, and both pictures share one frequency map. The `‹` and `›` buttons over
the waterfall's edges page the view half a window left or right.

**The settings sidebar folds away.** The settings are a narrow sidebar on the
right with a **⚙ Settings** button in the header. Folding it (the button, or
`Ctrl+H`) takes its width to zero, hides its body and hands the whole width to
the picture and the waterfall; the button stays in the header so it can always
be brought back. Open, the sidebar scrolls, so every control is reachable even
when the window is at its shortest. The state is remembered with everything
else, so a window left with the sidebar folded opens that way. While it is open
the window will not shrink past the controls it is showing, folded or unfolded;
the meter, the reading beside it and the tuned frequency are never squeezed out
of the window.

**Audio** — volume, mute, an audio AGC (worth leaving on for shortwave), and a
squelch in dB. Beside the AGC's switch is its **speed** — *Slow*, *Medium* or
*Fast*. All three level the audio to the same target; the speed decides how
quickly the gain follows a fading signal, so a slow setting lets a fade
breathe while a fast one clamps the level hard. Medium is the behaviour the
AGC has always had.

**Noise blanker** — the **Noise blanker** switch in Settings hides short
clicks and impulse noise (lightning, a fridge switching, a nearby pulse) in
the demodulated audio before the noise reduction sees them. Each pulse is
blanked with about a quarter of a millisecond either side and replaced by a
straight line between the clean samples around it. The **slider** beside it
sets how aggressively a pulse counts as noise: higher catches weaker clicks
and risks chipping a weak signal, lower leaves the signal more intact. A
steady tone never crosses the threshold, so clean audio passes through
bit-for-bit untouched, and the switch off is an exact pass-through.

**Notches** — two ways to take a steady tone out of the audio. **Notch**
switches on a narrow manual notch (Q 30) and its box sets the audio pitch to
put it at, 200 Hz to 8 kHz, for taking out a heterodyne whistle; the notch is
stateful across blocks, so it does not click at a block edge, and retuning it
moves the notch to the new pitch. **Auto notch** finds a steady carrier in the
audio by itself: every block is examined with a 2048-point transform, and a
peak is only believed when it stands 12 dB above the median bin and stays in
the same place for four frames — so speech, keyed CW and broadband noise do
not pull it around. The notched frequency is interpolated between bins, so a
whistle between two bins is still caught; when the tone stops the notch lets
go after eight frames. With nothing steady in the passband the audio is left
exactly as it arrived.

**Noise reduction** — the **NR** checkbox subtracts the hiss from the
demodulated audio, which matters most on weak SSB and CW. The slider next to it
sets how hard it works. It is *transparent when it does not need to do
anything*: a clean signal (and even a steady unmodulated carrier) comes through
measurably untouched, because the noise estimate is taken across the band rather
than from the signal itself. On a noisy keyed carrier, level 75 buys about
**4 dB of signal-to-noise** and drops the noise between words by **13 dB**.
Higher settings keep quieting the gaps, at the cost of a slightly narrowed
tone. NR adds roughly 5 % of one core.

**FT8** — press `FT8` in the mode row and that is the whole of it. The receiver
is put in USB with a 3 kHz filter and the strip along the foot of the window
comes up: a **FT8 band** list of the standard dial frequencies (160 m to 2 m),
the slot clock, and a list of what has been decoded.

FT8 is 15-second slots of text starting on the UTC quarter-minute, and it is not
a mode you listen to. The **FT8 band** list holds the dial frequencies WSJT-X
uses — the signal sits *above* the dial, so on 20 m the dial is 14.074 MHz and a
message decoded at 1500 Hz came from 14.0755 MHz — and picking one tunes the
receiver there. Decoding runs continuously: each slot's audio is sent to WSJT-X's
`jt9` while the next slot is already being received, which is why a slow decoder
drops a slot rather than falling behind the band.

The list has one line per decoded message — UTC, dB, DT, the audio offset, and
the message — newest at the bottom, and **clicking a line tunes to the frequency
that message was heard on**, because the frequency is the only thing about a
decode worth acting on. **Clear** empties the list; unticking **Every slot**
decodes the next slot and stops. The readout beside them says where the slot
clock is ("slot 221315  4.2/15 s"), whether it is decoding, and the totals; if
the decoder is behind, or the receiver is stopped, it says that instead of
counting down to nothing.

Entering the mode also switches **off** six settings that are good for
listening and bad for decoding — noise reduction, the audio AGC, the squelch,
the noise blanker, the manual notch and the auto notch — because each of them
subtracts from or reshapes the signal `jt9` has to correlate against; it
estimates its own noise floor, and what it wants is the passband as it
arrived. A **memory channel** saved while in FT8 mode comes back in it.

FT8 needs WSJT-X's `jt9` (`sudo apt install wsjtx`). Without it the mode still
works as a receiver and says what is missing rather than failing every slot; the
`--check` output names the decoder, or how to get one.

**Nothing has to be set up twice.** Every control is written down as you change
it — the frequency, mode and filter, the CW pitch, the gains, the volume, the
noise reduction and how hard it works, the AGC speed, the squelch, the noise
blanker and its level, the manual notch and its frequency, the auto notch, the
FFT size, the tuning step, the zoom, the waterfall's colours, levels and
detail, the meter's S9 calibration, its peak marker and which face it is drawn
with, the colour scheme, whether the settings sidebar is folded away, the FT8
band and whether it decodes every slot, the two A/B tuning registers and the
per-band stack — and read back the next time the window opens, along with the
window's own size, place and maximised state and the divider between the two
plots. A window that was maximised comes back maximised, and
the size it un-maximises to is the one you chose, not the screen's. The file is `~/.config/rspsdr/settings.json` (honouring
`$XDG_CONFIG_HOME`), written atomically, and a value in it that cannot be used
costs that one setting rather than the window: a half-written or hand-edited
file still opens, on the defaults for whatever it could not supply. Mute is
deliberately *not* remembered — a receiver that comes back silent looks like a
fault. The command line still wins wherever it is used, so
`rspsdr --freq 14074000` goes where it is told while everything else comes back
as it was, and a mode with no `--bw` gets that mode's own filter rather than the
one belonging to the mode being left behind. The headless commands
(`--selftest`, `--wav`, `--ft8`, `--save-memory`) deliberately ignore the file,
so a script gets the same result every time whatever the window last saved.
`rspsdr --reset-settings` clears what was remembered and opens on the defaults.
Six settings are *borrowed* rather than changed: entering FT8 switches off the
noise reduction, the audio AGC, the squelch, the noise blanker, the manual
notch and the auto notch, and leaving the mode puts each of them back — unless
you have changed one in the meantime, which makes it yours — so closing the
window in FT8 does not cost you your listening settings.

**Memory channels** — save the frequency and the settings that suit it (mode,
filter width, CW pitch) and come back to it later. **Save current…** prompts for
a name, **Recall** (or double-clicking the list) retunes to a channel, **Update**
overwrites the selected one with whatever is on screen, and **Delete** removes
it. Saving under an existing name replaces that channel instead of adding a
second one, and the list is kept sorted by frequency.

Channels are stored in `~/.config/rspsdr/memories.json`, written
atomically so an interrupted write cannot corrupt the file — and a missing or
damaged file is treated as "no memories yet" rather than as a fatal error.

**The waterfall** — *Auto levels* tracks the noise floor and keeps the picture
readable as conditions change. Untick it to set **Floor** and **Ceiling**
yourself: the two signal levels mapped to black and to the brightest colour.
With auto on, **Contrast** is how many dB above the tracked floor reach that
brightest colour. **Colour** chooses the palette — nine of them, from the
default spectrum look through viridis and turbo to plain grey — and **Reverse**
swaps the dark and bright ends. A ceiling set below the floor is refused rather
than turned into a blank picture.

**Detail** sets the waterfall's frequency resolution — how many columns
(frequency points) a line is built from. ***Screen***, the default, matches a
line to the plot's own pixel width. That is what SDR++ does, and it is the only
width at which nothing has to be stretched: the picture is 1:1 with the display,
and a narrow carrier lands on its own pixel instead of being averaged with its
neighbours. The fixed sizes ask for *more* columns than the screen has pixels,
which buys a smoother reduction of a large FFT at a proportional cost per
repaint. The status bar says what a column is worth in Hz and how many bins the
FFT had on offer, so it is clear whether the picture or the FFT is the limit.

Two more things follow the display: the history is one row per pixel of plot
height, so the lines are as fine as the screen can show them rather than a fixed
240 stretched over whatever height the window has; and bins are reduced to
columns by **maximum**, as SDR++'s `doZoom` does, so a carrier that falls
between two columns keeps its full strength instead of being averaged into the
noise — ten bins at −90 dB with one at −10 read −10, where a mean would read
−82. A line is never stretched beyond the data behind it: asking for more
columns than there are visible bins leaves the picture alone. Moving the control
resamples the history already on screen onto the new grid instead of blanking
it, because only the resolution changed and the rows still mean what the colour
scale says.

The FFT size is where the resolution ultimately comes from — a bin is the span
divided by `n_fft`, and the waterfall draws the visible slice of those bins — so
the **FFT** list now goes to 32768 and 65536, four times finer than it used to
stop at. That only became affordable when the transform moved to `scipy.fft`:
measured here, sixteen 16384-point transforms of complex64 take 2.1 ms where
`numpy.fft` took 5.2 ms, and the app's share of one core at 2 MSps is 11.8 % at
4096, 13.2 % at 16384 and 17.5 % at 65536.

At 8 MSps the spectrum transform is no longer allowed to hold up the radio: it
runs on its own worker thread, and a frame that arrives while that worker is
busy is skipped instead of queued. With a 65536-point FFT it averages at most
two segments a frame above 7 MSps and raises the temporal smoothing to 0.80
(a stored value above that still wins), which keeps the transform inside the
40 ms frame and the waterfall readable; the RF path measured clean at 8 MSps,
while 2–6 MSps keep the full sixteen-segment averaging.

**Zoom** magnifies both plots about the receiver centre: 1x shows the whole
receiver span, and 256x narrows it to a 7.8 kHz window at 2 MSps — 244 Hz at the
lowest sample rate — in nine doubling steps. Use the **-** and **+** buttons to
step up and down, **Fit** to go back to the whole span, the **Zoom** list to jump
straight to a setting, or the mouse wheel over the waterfall. The `‹` and `›`
buttons over the waterfall's edges page the view left and right by half a
window without moving the dial, which is how the window is moved at the deep end
of the ladder. The label beside them shows the width you are looking at, in Hz,
kHz or MHz as the window gets narrower ("500 kHz", then "244 Hz"), so it is
clear what a click did.

Where the ladder stops is arithmetic rather than taste. The window is the
receiver span divided by the zoom, the FFT divides that span into bins, so the
bins left across the window are the FFT size divided by the zoom: at the
smallest transform the window offers (1024 points) the deepest step still has
four of them, and one step further would be a single column stretched across the
whole plot — which looks like a signal and is not one. The plots are redrawn from
the real spectrum at full resolution rather than a stretched copy, so zooming in
reveals narrow carriers instead of blurring them. Retuning while zoomed brings
the new frequency into view instead of leaving it off-screen, and changing the
zoom blanks the waterfall history — rows already on screen were pooled for a
different span and no longer mean what the colour scale says.

The window opens at a size that fits the display, and its control rows wrap, so
it can be shrunk or maximised on a screen that is narrower than the controls
would otherwise demand. The floor is held inside the screen's work area — the
frame included — so the window manager always honours a maximise request and a
restored window never opens behind the panel. With the FT8 strip up the window
needs 164 px more than without it — measured at 780 wide — and when it cannot
be that tall the decode list shortens from six rows to three, or to one at the
very shortest, and the picture takes what is left: the controls never overlap
and the status bar stays on the screen.

## Command line

```
--check              devices, audio backends, DSP plans, then exit
--selftest           receive for --duration seconds and report
--wav FILE           record demodulated audio to a mono 48 kHz WAV
--freq/--mode/--bw   start on a given frequency, mode and filter
--rate               sample rate (default 2 MSps)
--gain/--agc         RF gain, IF gain in dB, RF AGC
--nr/--nr-level      noise reduction on, and how hard (0..100)
--ft8                decode FT8 headless and print it (see --freq as the dial)
--mode ft8           open the GUI in FT8 mode, decoder armed
--theme NAME         open in a colour scheme (sdrme, night, midnight, ocean,
                     violet, amber, phosphor, slate, mono, paper,
                     daylight); default: the one last used
--reset-settings     forget what was remembered; open on the defaults
--memories           list saved memory channels, then exit
--save-memory NAME   save the given frequency/mode as a memory channel
--audio-backend      auto | pipe | qt
--screenshot FILE    start the GUI, save a picture of its own window, exit
```

```bash
# is the radio there and is the DSP fast enough?
rspsdr --check

# record 30 s of the 41 m broadcast band
rspsdr --wav 41m.wav --duration 30 --freq 7255000 --mode am

# save a channel, then list what is saved
rspsdr --save-memory "20m FT8" --freq 14074000 --mode usb
rspsdr --memories

# listen to 40 m FT8 for a minute and print every message decoded
rspsdr --ft8 --freq 7074000 --duration 60

# back to a known state, having cleared everything the window remembered
rspsdr --reset-settings

# open in the amber scheme for an evening, without changing what is remembered
rspsdr --theme amber
```

## How it works

```
RSP1 ──► IQ @ 2 MSps ──┬─► spectrum (Welch FFT) ──► spectrum + waterfall
                       │
                       └─► mix to baseband ──► decimate chain ──► 48 kHz
                                                      │
               mode filter ──► demod ──► blanker ──► notches ──► NR ──► AGC ──► audio
                                                      │
                                       (FT8)  decimate to 12 kHz ──► 15 s slot
                                                      ──► WAV ──► jt9 ──► list
```

The FT8 tap is taken from the demodulated audio, before the denoiser, AGC,
volume and mute: the decoder wants the passband as it arrived, and with the
mode armed the six settings that would otherwise have processed it — the
blanker, the notches, NR, the AGC and the squelch — are switched off. jt9 runs
in a fourth thread of its own, so a decode in progress never delays the audio.

Three threads: a **reader** owns the SoapySDR handle and performs every device
call (retunes and gain changes are queued to it, so no other thread ever touches
the handle while streaming), a **DSP** thread runs the chain above, and the GUI
paints from the newest frame only.

A few decisions worth knowing about:

- **Resampling is exact and stateful.** `PolyphaseResampler` implements rational
  resampling with explicit sample-grid bookkeeping, so consecutive blocks join
  without clicks and the audio rate is exactly 48 000 Hz (8 s of signal yields
  exactly 384 000 samples). It is verified against `scipy.signal.resample_poly`
  and against a single-shot pass of the same stream.
- **Sideband selection needs a genuinely asymmetric filter.** A real-coefficient
  filter has the same gain at +f and −f, so it cannot separate USB from LSB.
  `SidebandFilter` builds a complex band-pass as
  *shift down → real low-pass → shift back → take real part*, which is
  algebraically identical to filtering with a complex impulse response but far
  cheaper. Measured opposite-sideband rejection is about 45 dB.
- **AM keeps DC.** Its pre-filter is a low-pass, not a band-pass, because the
  carrier is the reference the detector needs.
- **The AGC's time constants come from each block's real duration**, so it
  behaves the same at any block size. (Per-sample constants applied once per
  block give a time constant hundreds of times too long — a classic trap.)
- **Cleanup runs blanker, notches, denoiser, then AGC.** The noise blanker
  judges a sample against the local median deviation (times 1.4826), so a
  steady tone never trips it and a clean signal is an exact pass-through. The
  manual notch is one stateful biquad; the auto notch decides from a 2048-point
  transform of the unfiltered input — so the notch cannot hide the tone it is
  tracking — and only locks after four frames in the same bin, releasing after
  eight without one. Both are exact pass-throughs when off, and reset their
  state while off. The audio AGC's speed only changes its attack, decay and
  gain time constants; the target is the same for all three, and the
  coefficients still come from the real duration of each block.
- **Noise reduction estimates its floor across the band, not per bin.** A
  per-bin running minimum is the obvious approach and it fails two ways: it
  cannot find the floor of a keyed signal (the bin never sits still long enough)
  and it eventually swallows a steady carrier. Taking a low percentile of the
  smoothed power spectrum each frame needs neither assumption, because a carrier
  only occupies a handful of the bins it is measured over.
- **The noise reduction is exactly reconstructing.** A square-root Hann analysis
  and synthesis window at 75 % overlap sums to a constant, so a gain of 1 is a
  bit-exact passthrough, and the denoising runs *before* the AGC so the floor is
  not measured through a gain that keeps changing. Output samples are
  index-aligned with the input; the newest 384 samples (8 ms) are held back
  while the last transform fills.
- **The spectrum is a `scipy.fft`, single-precision transform.** `scipy.fft`
  beats `numpy.fft` by 2.4x on the CPUs this runs on and, unlike numpy before
  2.0, keeps complex64 in complex64 instead of quietly promoting to double and
  doubling the work. scipy was already a dependency (the resampler uses
  `scipy.signal`), so the large FFT sizes cost nothing new to install. The
  window is shifted once on the averaged line rather than once per segment, and
  the test suite pins the result against a plain `numpy.fft` reference so the
  next version of either library cannot quietly change the numbers.
- **The waterfall is drawn over exactly the window the axis shows.** The
  picture is placed by handing the plot the new row and *then* its rectangle:
  an `ImageItem` scales a rectangle by the width of the image it already holds
  (pyqtgraph's own warning is that `setRect` "cannot be used before an image is
  assigned"), so a rectangle applied first came from the previous column count
  and the picture was drawn at the wrong horizontal scale — 37.6 MHz of span
  inside a 2 MHz window on the first frame, and the width ratio out again after
  any resize or detail change. The axis, and every click and drag, stayed
  correct throughout, so what it looked like was a waterfall that tuned to the
  wrong frequency.
- **The waterfall is pixels, not dB values.** Two copies of the history are
  kept: the dB rows, which are the truth, and the RGBA pixels the plot draws.
  Both follow the display: one column per pixel of plot width (so nothing is
  stretched) and one row per pixel of height (so the lines are as fine as the
  screen can show), which is how SDR++ sizes its waterfall too.
  A frame colourises its new row and shifts the rest — about 0.1 ms — where
  re-applying levels to every pixel of every frame measured 21 ms for a
  240x6400 picture. A floor, ceiling, contrast or colour change rebuilds the
  whole picture from the dB rows, so the controls still affect what is already
  on screen, and a row with no data in it yet is drawn black rather than in
  whatever colour sits at the bottom of a reversed palette.
- **Antialiasing is off, deliberately.** On a machine whose display is driven
  by integrated graphics every line is rasterised on the CPU, and Qt's
  antialiased path cost 81 ms a frame against 21 ms without it — two thirds of
  the frame budget, spent smoothing a 1 px grid. The waterfall image, which is
  the one thing that does want interpolation, asks for it by itself.- **Under CPU pressure the radio stays live.** If the DSP cannot keep up,
  the oldest RF is discarded rather than letting latency grow without bound. The
  status bar shows the backlog and a drop count.
- **A stream that dies is noticed and taken up again.** Unplugging the radio,
  restarting the SDRplay service or a driver wedged after a resume all look the
  same from the reader thread: `readStream` stops returning samples, with no
  error to raise. Reading it again is what used to happen for ever, leaving a
  frozen waterfall and a Stop button that stopped nothing. Three seconds of
  silence — hundreds of blocks at the slowest rate the radio offers, and never
  counted while the radio is being stopped on purpose — now ends the stream
  properly: both threads stop, the window releases the device and looks for it
  again with the same retry it uses at startup, and the picture comes back when
  the radio does.

## Verifying it

```bash
./tests/run_all.sh                              # everything, one verdict
./tests/run_all.sh --offline                    # skip anything needing the radio

python3 tests/test_units.py                     # every helper, no radio needed
python3 tests/test_chain.py                     # whole receive chain, no radio
python3 tests/test_dsp.py                       # DSP correctness + throughput
python3 tests/test_memory.py                    # saved-channel store
python3 tests/test_prefs.py                     # settings remembered between runs
python3 tests/test_startup.py                   # device busy at startup, no radio
python3 tests/test_ft8.py                       # FT8 decoding, no radio
python3 tests/gui_smoke.py --shot gui.png       # GUI against the real radio
python3 tests/real_display_check.py             # window manager + installed copy
python3 tests/check_wav.py recording.wav        # is a recording real audio?
rspsdr --selftest --duration 10                 # end-to-end receive report
```

`tests/test_units.py` covers the pieces the other suites take for granted: the
filter design (DC gain, stop-band depth), the sideband filter, the DC blocker,
the resampler's argument checks, the AGC (converges on the target, never clips,
no step at a block edge), the squelch, `Spectrum` (a tone lands in the bin its
frequency says, a full-scale tone reads 0 dBFS, averaging blends frames), the
int16 conversion, the audio output's buffering driven by a stub backend (volume,
mute, overruns, drain, and that a write after `close()` cannot start another
player), the settings, the band plan against the presets, the config
directory migration, the colour schemes (every one complete, every colour
parsing, every one *readable* — the text against the window, and the trace, the
peak marker and the grid against the plot they are drawn on, with the grid
required to stay quieter than the trace — and the style sheet built from each
one balanced and fully filled in), and the signal meter's scale — S9 at
−73 dBm, 6 dB per unit, the standard's 10 dB steps above it, and the readings
an operator would
say — plus its bar (the marks laid out evenly as a printed dial's are, every mark
filled to exactly where it is drawn, a level between two marks filled between
them, the fill monotonic and stopping at either end, half a mark resolved in the
S region and half a 10 dB step above it, and the pixel a level comes to sitting
between the ends of the trough it is given) and its ballistics (63 % of a step in
one attack time, the decay no faster than its constant, a half-second hold, and
the peak never below the fill).

`tests/test_chain.py` drives `Radio._process_frame` — the function the streaming
thread calls — with synthetic IQ, so the whole path runs with no hardware
attached: every sample rate against several FFT sizes, the carrier's bin in the
spectrum, every demodulator mode recovering the tone it should, frames surviving
a change of sample rate, and the level meter agreeing with the spectrum. The
level the meter reads has its own section: 6.02 dB for every halving of the
carrier, one S unit per halving either side of S9, the same level with the noise
reduction on, the audio AGC on at any speed, the noise blanker on, the manual
and auto notches on, the volume at 2 % and the squelch shut (silent audio, and it
still reads the signal), and a carrier 18 kHz away moving the baseband level by
15.7 dB while the meter reads its own passband unchanged.
`tests/gui_smoke.py` is where the window's shape is checked: that the meter is
one widget and not two, that it is the width of the row it is in (a bar is read
by its length, so it grows with the window and gives the width back when it
shrinks), that the light ends where the scale puts S1, S5, S9 and S9+40, that
nothing is lit with the radio stopped, and that the picture is one row of
history per pixel of plot height — asked by parking the spectrum at its floor and
then at its ceiling and requiring the rows to change by exactly what the tuning
aid took.

`tests/test_startup.py` covers starting up with no radio at all, which is the
one case the hardware suites cannot produce: it stands in for the SoapySDR
module and the audio backend, so a device can be made busy to order. It checks
which open failures are worth waiting for (`no available RSP devices found`,
`in use`, `not ready`) and which are reported at once rather than hidden behind
a retry (missing bindings, an unknown driver); that a failure part-way through
`Radio.open()` unmakes the device it had made, leaves no worker threads behind,
and leaves the object able to open normally on the next attempt; that the
retry policy backs off from one second to five, gives up after the budget rather
than hammering the front end, and that the window keeps working while it waits
— Start still starts, Stop cancels the wait, and when the device frees up the
window begins streaming unattended, with the device name back in the header and
the "trying again" message gone from the status bar. It also covers the stream
dying underneath a running receiver: that a stream which is *delivering* samples
is never mistaken for a dead one (the false positive that would reopen the radio
while somebody is listening to it), that silence is reported once, ends both
threads and leaves the device for the owner to release, that stopping the radio
on purpose is not reported as a loss — the rate change that closes and reopens
the stream would otherwise report a loss it caused itself — and that the window
gives the device up, says why, and streams again unattended once it is back.

`tests/test_ft8.py` covers FT8 with neither a radio nor a sound card: the band
presets against the published WSJT-X dial frequencies, the slot arithmetic
(including the microsecond of slack that keeps a block starting a hair early on
the grid), parsing `jt9`'s output (negative SNRs, hashed callsigns, compound
`RR73` messages, trailing spaces, and the lines around a decode that are not
decodes), the WAV handed over (mono, 16-bit, 12 kHz, exactly one slot, one gain
for the whole slot so a weak signal beside a strong one keeps its level), the
48 kHz → 12 kHz decimation (a tone's level and frequency survive, anything above
the new Nyquist is filtered out rather than folded in, and the output does not
depend on the block sizes it is fed), and ten minutes of synthetic audio through
the spotter — forty boundaries, forty slots, none dropped, none twice. The last
section is the honest one: WSJT-X's `ft8sim` encodes a known message, that audio
is handed to the spotter exactly as the receiver would deliver it, and the real
`jt9` decodes it — message, frequency, slot and SNR all checked (it is skipped,
loudly, when WSJT-X is not installed). The window checks include that the
receiver is never handed the mode name "ft8" (which would raise), that selecting
the mode brings the strip up and disarms it again on the way out, that a decoded
slot appears with its frequencies and tunes on a click, and that `--mode ft8`
opens with the decoder already armed.

`tests/test_dsp.py` checks every RSP1 sample rate's decimation plan, that block
processing equals single-shot processing, alias rejection, that each demodulator
recovers the right tone, and USB/LSB sideband rejection. For noise reduction it
checks exact reconstruction, that a clean keyed carrier and an unkeyed carrier
both pass with unity gain, that SNR improves monotonically with the level
setting, and that the cost fits the realtime budget. For the audio cleanup it
checks that each stage is a bit-exact pass-through when off, that the manual
notch removes a tone on its frequency while leaving one well clear alone and
stays continuous across blocks, that the auto notch locks onto a steady tone
after the hold frames and lets go after the release frames while ignoring
broadband noise and a short burst, that the noise blanker removes clicks while
leaving a clean tone exactly untouched and that its level trades rejection
against gentleness, and that a faster AGC speed lifts a quiet signal faster. `tests/test_memory.py`
covers sorting, replacement by name, persistence, atomic writes and damaged
files. `tests/test_prefs.py` is about the *second* run: it changes over thirty
controls of a real (offscreen, unopened) window as a listener would, closes it,
opens it again and requires every one of them back, including the window's size
and place, the borrowed FT8 settings, the meter's calibration, peak marker and
face, the colour scheme, the A/B tuning registers and the per-band stack, and
whether the controls under the picture are folded away (down to the widgets: the level it was calibrated at comes back as S9, the
scheme is on the plots rather than only in its combo box, and a folded window
opens folded and small again); it also covers the ground a restart
cannot show — every value in the table accepted and refused (an out-of-range
number, a NaN, a boolean where an integer belongs, a mode the receiver would
raise on, a transform that is not a power of two), a damaged band-stack entry being dropped rather than
fatal, a file that is not JSON, a
list or an empty file reading as "nothing remembered", one unusable value costing
that value and not the file, no half-written temporary file being left behind,
keys a future version wrote being kept, the command line overriding the file only
where it is typed (a `store_true` flag that was *not* typed leaving the
remembered yes alone), a headless run ignoring the file altogether,
`--reset-settings`, `--screenshot` remembering nothing, and a remembered position
off the edge of every screen being ignored rather than applied.
`tests/gui_smoke.py` opens the real device, waits for frames, exercises
every control (including saving, recalling and deleting a memory, switching NR
on, the waterfall levels/colour/detail/zoom, and retuning while zoomed) and
writes a screenshot. The waterfall's resolution is checked against frames of a
known bin count — that *Screen* equals the plot's own pixel width and follows a
resize, that a fixed setting keeps every column it was asked for, that a line is
never stretched beyond its own data, that a lone carrier survives being pooled
into the picture (maximum, not mean), and that a detail change resamples the
history rather than discarding it. It checks that the drawn pixels really are
the colour map's entry for the dB value behind them, that a level change
recolours the rows already on screen, and that a cleared history is black under
a reversed palette. It times a full repaint of the window — row building, level
tracking, colour mapping and both plots' real rasterised paints — against the
45 ms repaint interval, so a change that makes the display four times more
expensive than it is fails the run instead of being noticed on the radio. It
clicks the waterfall with a real mouse event and checks the
tuning lands on the frequency the axis shows there, that the spectrum and
waterfall put a given frequency at the same pixel, and that each mode's passband
is drawn on the right side of the dial. It also checks the picture against the
axis it is drawn in — the placed rectangle has to cover exactly the window the
axis shows, at *Screen*, at 2400 columns and at 6400, measured from the axis
range and the plot rectangle rather than from the plot's own transform — and
drags a real mouse event across the waterfall to check that the receiver centre
stays put while the button is down, that the tuning follows the pointer, and
that the window follows the dial only once the button is up. It paints the
signal meter with known levels and reads the pixels back: the light has to end
where the scale puts S1, S5, S9 and S9+40, the strip has to be dark from end to
end with the radio stopped, the half-second peak marker has to still be holding
a signal the fill has left behind, and both faces have to take the fill. It
checks where the bar meter *is*, as geometry: a strip across the row above the
picture, and the width *of that row* rather than a fixed width of glass — the
window is made narrower and wider again and the bar has to give the pixels up
and take them back. It requires there to be one bar meter in the window, found
by class, alongside the corner needle when there is room for it. The picture is held to
one row of history per pixel of plot height the harshest way there is: the
spectrum is parked at its floor and then at its ceiling, and the rows have to
change by exactly what the tuning aid took. The tuned frequency is required to be
the largest type in the window, with the whole of its reading inside its box,
because the last digit of a frequency is the thing a narrow box loses. It checks
the settings are one sidebar whose folding really does hand its width to the
picture — the pane goes to zero width, its body hides and the plot column and
waterfall grow by what it gave up — that the fold button stays on screen when
the sidebar is put away, that `Ctrl+H` folds and unfolds it too, and that the
window refuses to shrink past the controls it is showing, folded or unfolded:
the meter, the reading beside it and the tuned frequency are asked about by
name, because those are the things that must never be squeezed out of the
window. It walks every colour scheme and
requires each to reach the plots, the stroked labels and the application's own
style sheet, not just the combo box that names it. It
also checks the window itself: that
it fits and maximises on the screen, and that no wrapping row leaves a label on
one line and its control on the next. It drives the real Qt event loop, because
polling the GUI from a tight `processEvents()` loop starves the DSP thread and
produces misleading timing. It checks the application's own name and mark — the
header label, the tagline, the title bar, the icon's sizes, and that the painted
mark really is drawn rather than an empty rectangle of the right size — that a
sample rate outside the offered list opens the window instead of raising, that
reversing a colour map does not reverse it for the next caller, and that both
displays stay alive at 62.5 kSps, the rate where a hop is shorter than an FFT.
Every phase runs inside a guard, so a mistake in one of them fails the run
instead of being swallowed by Qt's event loop and hanging until the timeout.
`tests/real_display_check.py` fills the two gaps that suite cannot: it opens a
real window so a maximise request goes through the window manager, and it runs
the **installed** copy under `~/.local/share` rather than the source tree,
because that is what the launcher and the menu entry actually start. It skips
itself, with exit 0, when there is no display or no radio.

Measured on the 4-core machine this was tuned for (i5-4590T, Intel HD 4600
graphics, 2 MSps): **11.8 % of one core** for the DSP at the default 4096-point
FFT, 13.2 % at 16384 and 17.5 % at 65536, rising to about **19 %** with noise
reduction at full strength. The whole GUI — both plots, every axis, the controls
and the waterfall at 1444 columns — costs **11.1 ms of CPU per frame**, against
92.5 ms before the display path was reworked, which is 22.7 frames a second
inside a 45 ms budget rather than 11.7. A fixed 6400-column waterfall costs
13.5 ms, and the 65536-point FFT 12.8 ms.

## What the last audit found

Every item below was reproduced first and re-measured afterwards.

- **FT8 decoded the first slot and then stopped for ever.** A slot is 180000
  samples, and the collector worked out where the *next* slot began by asking
  the audio clock again for the next multiple of fifteen seconds. A slot's
  worth of additions of 1/12000 s drifts by a few microseconds, and a few
  microseconds *past* a boundary made that question return the boundary after
  the one it meant — so it skipped to the slot after that, and the one after
  that, discarding fifteen seconds of perfectly good audio each time. Nothing
  reported it: the strip said it was listening to every slot. The grid is now
  advanced by whole slots from the slot just finished, with the clock consulted
  only to find the first one, and a slot that begins a hair late is stamped
  with the boundary it is inside. Measured over ten minutes of synthetic audio:
  **40 boundaries, 40 slots captured**; the version before this change
  captured **one**.

- **The waterfall drew every frequency to the left of where the axis said it
  was.** Pooling bins into columns grouped the first `k·columns` of them and
  dropped the remainder, then stretched what was left across a rectangle that
  claimed the whole span.  With 16384 bins and a 1324 px plot that drew 97 % of
  the span over 100 % of it, putting the middle of the band 20 px — some 30 kHz
  at 2 MSps — to the left of its own pixel, and 57 kHz out at the window's
  edge.  The bins are now shared out evenly among the columns
  (`maximum.reduceat` over computed edges), so the last column is no wider than
  the first and the picture lines up with the scale below it.  The spectrum
  trace was pooled the same way and stopped 2.9 % short of the right-hand edge;
  it reaches it now.
- **The GUI could not keep up with its own repaint interval.** A repaint cost
  92.5 ms of CPU against a 45 ms interval — 11.7 frames a second, with the paint
  competing for the same four cores the DSP runs on.  Antialiasing was two
  thirds of it (every line rasterised on the CPU, on a machine with integrated
  graphics), a third level of grid ticks most of the rest.  The frame now costs
  11.1 ms and the display holds 22.7 fps; the measurements and the reasoning are
  under *How it works*.
- **Both displays were permanently blank at 62.5 and 96 kSps.** A hop is sized
  for the demodulator, not for the FFT: at 62.5 kSps it holds 2500 IQ samples,
  fewer than one 4096-point transform, so `nseg` was always zero and no frame
  was ever handed to the spectrum. (125, 192, 250 and 384 kSps failed the same
  way once the FFT was set to 8192 or 16384.) The spectrum now carries the
  remainder of its transform from one call to the next, with the cost per hop
  still capped at 16 segments (two at 65536 points and 8 MSps), so a big FFT
  cannot outgrow the frame.
- **The window could not be built at a sample rate it did not offer.**
  `--rate 7000000` raised `ValueError: 7000000 is not in list` while the tuning
  row was being assembled. 7 and 9 MSps are now in the list, and any other rate
  is added to it and selected, so what the window shows is what is running.
- **A level readout was in the wrong unit.** `signal_db` and `audio_rms_db`
  computed `20·log10` of a *power*, which doubles every dB: a signal 6 dB
  stronger read as 12 dB, and a full-scale sine read −6 dB instead of −3. They
  are power dB now, so the status bar agrees with the spectrum (measured: both
  move 12.0 dB for two halvings of amplitude), and silence reaches the −200 dB
  "unknown" sentinel instead of −400.
- **Changing the sample rate left the Start/Stop button wrong.** The restart
  told the button the radio had stopped and never told it the radio was back, so
  it offered to *Start* a receiver that was already streaming.
- **A late audio write leaked a player process.** A write reaching the pipe
  backend after `close()` respawned `pacat`, and nothing was left to reap it.
- **`_clip_i16` clipped its argument in place** whenever it was handed a float32
  array — harmless only because the one caller happens to pass a fresh buffer.
- **The FM discriminator's post-detection low-pass ran in complex arithmetic on
  a real signal** and discarded the imaginary part again on every call, warning
  as it did so.

Also removed: `Radio._frame_buf`, `Demodulator._sam_lp`, `set_center`'s unused
`recenter_view` argument and three unused locals. The audio output's buffered
path and the whole receive chain are now covered by tests that need neither a
radio nor a sound card.

## Troubleshooting

**"no SDR found" / `--check` lists no devices** — check `systemctl status sdrplay`
and `SoapySDRUtil --find`. If SoapySDR sees the radio but the app does not, the
Python bindings (`python3-soapysdr`) are probably missing.

**The waterfall freezes and the status bar stops counting** — the radio stopped
streaming, usually because it was unplugged or the SDRplay service restarted.
The window notices within three seconds, says so, closes the device and starts
looking for it again by itself, so plugging it back in is enough — you do not
have to restart the program. If it cannot be found within five minutes it says
so and waits for **Start**.

**"the SDRplay device is busy"** — the RSP1 serves one program at a time, so
another program has it: SDRuno, `SoapySDRUtil`, or a second copy of this one
(`pgrep -a rspsdr`). The app does not give up on it: it says so in the status
bar, keeps asking once a second at first and then every five, and starts
streaming by itself the moment the other program lets go — no restart needed.
It stops asking after five minutes without the device and says so; press
**Start** to begin again. While the device is held it cannot even be listed, so
the header says *busy* rather than *no SDR found*.

**No audio** — `--check` prints the player it will use (`pacat`, `pw-play` or
`aplay`). Try `--audio-backend qt` to use Qt's own audio path instead.

**Everything is quiet on 40 m at noon** — that is propagation, not a bug. Try
WWV on 10.000 or 15.000 MHz (AM) to confirm the receiver works, or 20 m in
daylight.

**High CPU / drops in the status bar** — lower the sample rate (2 MSps is ample
for HF), reduce the FFT size (at 2 MSps that is 11.8 % of one core at 4096 and
17.5 % at 65536), or leave the waterfall **Detail** on *Screen*, which is both
the sharpest and the cheapest setting. A repaint costs 11.1 ms of CPU a frame at
*Screen* and 13.5 ms with a fixed 6400 columns. At 8 MSps the spectrum worker
already skips frames rather than RF, so if drops persist on a busy machine try
6 MSps: it is the best 14-bit setting for HF on the RSP1. Dropping samples is
the designed response to a machine that is too busy; the receiver stays in the
present rather than drifting behind.

**Nothing above 30 MHz sounds right** — the RSP1 covers up to 2 GHz and the
tuning accepts any frequency, but the band plan stops at the top of the
900 MHz land mobile block, 940 MHz. Between the airband and there it names the
weather satellites, 2 m, 70 cm, public safety and business radio, the marine
channels, the NOAA weather channels and the 700/800/900 MHz land mobile
blocks, and the presets jump straight to the channels that are the same
everywhere. Above that the window will not tell you what you have found
(23 cm, the usual utility traffic): tune by frequency and listen. Gain matters
more up there than on HF — raise the IF gain until the noise floor lifts off
the bottom of the waterfall.

## Notes and limitations

- The waterfall holds one line per pixel of plot height (`WF_MIN_ROWS`..
  `WF_MAX_ROWS` — 120 to 600), and on *Screen* builds each line from as many
  frequency columns as the plot has pixels, up to 6400 if you ask for that
  many. Its colour range auto-tracks the noise floor with an adjustable
  contrast (30 dB by default), or you can set the floor and ceiling by hand.
  Its levels are baked into the pixels as each line is drawn, so history that
  is already on screen keeps the levels it was drawn with until a control
  changes — which is when the whole picture is rebuilt from the dB rows.
- `WFM` broadcast FM is not implemented — the audio path is fixed at 48 kHz,
  which suits AM/SSB/CW/NFM but not 200 kHz-wide FM.
- Ham band edges follow the IARU **Region 2** plan.
- Recording (`--wav`) is headless only; the GUI does not record yet.
- A stream that has gone quiet is only declared dead after three seconds —
  long enough that the check cannot fire on a scheduling hiccup, short enough
  that an unplug is noticed while you are still looking at the screen. The
  threshold is one constant in [radio.py](rspsdr/radio.py).
- Noise reduction is a broadband hiss reducer: it cannot remove an interfering
  carrier, an adjacent channel or a heterodyne whistle, and it will not dig a
  signal out of noise it cannot resolve.
- What the window remembers is deliberately not *everything*: mute, the
  band and preset pickers and the plot's peak marker are transient, and a
  remembered setting that makes the receiver look broken (silence, or a
  frequency you cannot explain) is worse than one you have to set again. The
  list of what is stored is one table, [prefs.py](rspsdr/prefs.py)'s
  `RADIO_FIELDS`, and a test requires it to cover every field of the settings
  object, so a new control cannot be added and silently forgotten.
- Memories are one flat list, sorted by frequency, rather than named banks.

## License

MIT — see [LICENSE](LICENSE). Do what you like with it; it comes with no
warranty, and the SDRplay API it drives is licensed separately by SDRplay.
