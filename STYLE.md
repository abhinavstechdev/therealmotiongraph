# Reel 01 · Kinetic type and a rotating brain

The reel explains two modes of thinking in one continuous composition. A small grayscale brain takes the place of the **a** in “brains.” A larger coral version spins in from below, pauses near the middle, then enlarges toward the lower right to make room for the first list. It travels up and left to open space for the second list. The words stay anchored to the screen.

**The timing detail to preserve** is the hesitation in the entrance. The coral brain rises quickly, nearly stops while still sideways, then accelerates again. At the comparison change the illustration and dot grid cross the frame at different speeds. The pale stripe and creator credit stay put.

[Timeline](#timeline) · [Motion curves](#motion-curves) · [Type timing](#type-timing) · [Background](#background) · [Sound](#sound) · [Frame data](#frame-data)

## Source and conventions

Local file `From Klickpin.com- Recreate these beautiful ways to style your garden path youll want to recreate this weekend with aesthetic touches that photogr (2).mp4` · 812,754 bytes. The description above comes from the footage.

| Measured property | Value |
|---|---|
| Picture | 720 × 1280, vertical 9∶16, progressive, 60 fps constant |
| Length | 592 decoded frames, 9.866667 s. First frame 0, last frame 591 at 9.850 s |
| Clock | 1/15360 s time base, every presentation timestamp advances 256 ticks |
| Video stream | MP4, H.264 High level 3.2, 8-bit 4∶2∶0, limited range BT.709, 585.2 kb/s average |
| Audio stream | HE-AAC v2, stereo, 44.1 kHz, 64.0 kb/s, 9.866009 s |

Frames are zero-based. Time in seconds = frame / 60. Ranges in the timeline include both endpoints. An interpolation between keys A and B takes (B − A) / 60 seconds. Coordinates are source pixels from top left, +x right, +y down, positive rotation clockwise. For 1080 × 1920 multiply positions, sizes and pixel velocities by 1.5. Preserve time in seconds.

**Evidence.** Container properties and timestamps are direct readings. Frame changes, feature coordinates, contrast and color come from decoded pixels. Transforms, opacity, easing and component boundaries are estimates derived from those readings. Font suggestions, layer structure and rendering advice are reconstruction choices. The MP4 does not expose authoring keyframes, asset pivots, font files, layer alpha or project settings.

## Timeline

| Frames | Start (s) | Duration | Picture and action |
|---|---:|---:|---|
| 0–43 | 0.000 | 44f | “our” and a small credit are present on frame 0. Gray brain appears on 1. Large black letters and gray stem gain contrast. Edge accents enter. |
| 44–129 | 0.733 | 86f | Four small words lift into place. The larger red final word fades up. Full line is clearest around 120–137, overlapping the next action. |
| 130–156 | 2.167 | 27f | Coral brain enters through bottom edge. Title fades in parts. Gray brain remains through 151. Stripe begins on 151. |
| 157–194 | 2.617 | 38f | Grid appears. Coral brain is upright and centered with a slight vertical drift. Stripe continues drawing behind it. |
| 195–220 | 3.250 | 26f | Fast scale-up and down-right translation. Right contour crops offscreen. First label starts during deceleration. |
| 221–335 | 3.683 | 115f | Upper-left list accumulates. Subtle rocking and vertical float continue under the text. |
| 336–383 | 5.600 | 48f | Diagonal move to upper left with a small scale increase. Grid slides farther left. First list fades around the fastest part. |
| 384–570 | 6.400 | 187f | Lower-right list, beginning just before the move settles. Brain stays cropped on the left and continues rocking. |
| 571–585 | 9.517 | 15f | Last line dims first. Upper two follow together. Brain remains visible. |
| 586–591 | 9.767 | 6f | Brain disappears in one frame. Grid, curved stripe, vignette and credit hold for 100 ms. No fade to black. |

## Motion curves

### How to place the illustration

At frame 180 the colored silhouette spans approximately **x 160–559, y 484–815** using R − B > 35. Use the point (360,650) of that reference frame as the registration point. For any reference pixel P, the estimated screen position is `(x,y) + scale × R(angle) × (P − (360,650))`. This lets the center go outside the frame without changing the apparent scale. Apply the transform to an unclipped layer and crop at the canvas edge last.

| Frame | Seconds | x | y | Scale | Angle ° | Landmark |
|---:|---:|---:|---:|---:|---:|---|
| 130 | 2.167 | 366.5 | 1320.7 | 1.0003 | -145.55 | First coral pixels |
| 131 | 2.183 | 368.0 | 1243.2 | 1.0008 | -128.65 | Fast rise |
| 137 | 2.283 | 369.2 | 1089.5 | 0.9996 | -95.32 | Sideways |
| 144 | 2.400 | 368.2 | 1038.0 | 1.0005 | -83.61 | Slowest part of entrance |
| 151 | 2.517 | 367.1 | 969.9 | 1.0000 | -68.82 | Last gray insert |
| 155 | 2.583 | 364.9 | 832.3 | 1.0005 | -39.39 | Before snap |
| 156 | 2.600 | 361.9 | 705.1 | 0.9992 | -12.68 | Largest step |
| 157 | 2.617 | 360.2 | 647.4 | 0.9997 | -0.65 | Grid appears |
| 180 | 3.000 | 360.0 | 650.0 | 1.0000 | 0.00 | Registration reference |
| 194 | 3.233 | 360.0 | 653.1 | 1.0002 | -0.06 | End of centered drift |
| 195 | 3.250 | 361.4 | 655.0 | 1.0075 | -0.09 | Push begins |
| 200 | 3.333 | 422.0 | 729.7 | 1.3128 | -0.17 | Scale passes 1.3× |
| 205 | 3.417 | 460.7 | 777.0 | 1.5045 | -0.40 | Right crop |
| 210 | 3.500 | 480.8 | 802.0 | 1.6056 | -0.63 | Fast begins |
| 220 | 3.667 | 491.0 | 813.5 | 1.6564 | -1.21 | Push settles |
| 265 | 4.417 | 492.1 | 802.1 | 1.6554 | -4.71 | High point |
| 293 | 4.883 | 492.7 | 807.9 | 1.6563 | -5.53 | Near maximum counterclockwise tilt |
| 320 | 5.333 | 492.1 | 814.1 | 1.6562 | -4.78 | Low point |
| 336 | 5.600 | 491.9 | 812.3 | 1.6562 | -3.86 | Start of diagonal |
| 350 | 5.833 | 455.6 | 777.6 | 1.6643 | -2.50 | First list still visible |
| 360 | 6.000 | 312.9 | 657.2 | 1.7010 | -1.58 | Peak travel |
| 370 | 6.167 | 169.8 | 538.2 | 1.7352 | -0.96 | First list cleared |
| 383 | 6.383 | 133.2 | 508.6 | 1.7440 | -0.31 | Second close-up |
| 400 | 6.667 | 132.7 | 513.1 | 1.7446 | 0.02 | Near upright |
| 430 | 7.167 | 133.0 | 520.3 | 1.7448 | -0.63 | Low point |
| 483 | 8.050 | 134.4 | 507.6 | 1.7454 | -4.70 | High point |
| 510 | 8.500 | 134.6 | 513.3 | 1.7442 | -5.44 | Near maximum tilt |
| 537 | 8.950 | 134.3 | 519.9 | 1.7447 | -4.77 | Low point |
| 585 | 9.750 | 133.2 | 508.5 | 1.7447 | -1.19 | Last visible frame |

The gray insert and coral illustration **coexist for 22 frames** (130–151). At 151 the small version is still visible. At 152 it is gone. Use independent layers. The colored silhouette keeps essentially the same size from 130 to 194, even as more of it comes into view. Its relative red–blue contrast rises from about 55% at 130 to 73% at 140, 76% at 150, 85% at 155, 98% at 156 and 100% at 157. Opacity and saturation cannot be isolated from each other.

### Easing fits

Each tuple is cubic Bézier (x1,y1,x2,y2) fitted to normalized progress. For frame f, set `u = clamp((f − A)/(B − A), 0, 1)`. Solve Bézier **x** for u and read **y** at the same parameter. Interpolate each property between the two endpoint values. The errors below are RMS fractions of the measured travel, rounded. Use the frame data for the sharp turn at 155–157.

| Frames | Property used for fit | Cubic Bézier | RMS | Interpretation |
|---|---|---|---:|---|
| 130–144 | Coral y | (0.1144, 0.6709, 0.5425, 0.9210) | <0.001 | Fast rise, strong ease-out. Covers 82% by halfway. |
| 144–157 | Coral y | (1.0000, 0.1494, 0.7982, 0.7000) | 0.011 | Accelerates late. Only 15% by halfway. |
| 195–220 | Scale | (0.3332, 0.9380, 0.6305, 0.9881) | 0.001 | Strong ease-out. About 86% by halfway. Position follows closely. |
| 336–383 | Coral x | (0.6688, 0.0021, 0.3547, 0.9781) | 0.001 | Steep S curve, slow ends. Also a useful approximation for the small scale change. |
| 336–383 | Coral y | (0.6659, 0.0291, 0.3606, 0.9903) | 0.001 | Similar S curve with a little vertical drift. |
| 339–385 | Grid x | (0.6465, 0.0304, 0.3089, 1.0000) | 0.002 | Independent parallax, based on the reconstructed first dot column. |

- **Entrance.** The rise slows from 77.4 px on 130→131 to 3.9 px on 143→144. Rotation follows the rise, from −145.55° through −83.61° to −0.65°. On 155→156 it travels 127.3 px and turns 26.71° in 16.67 ms. The last step is another 57.7 px. Keep this short burst sharp.
- **Push-in.** The strongest step is 195→196, about 22.3 px and +0.0703 scale. By 220 the subject is about 1.656× its original size. The grid and stripe stay in place during this move.
- **Comparison change.** Total displacement is about (−359, −304) px. Peak step is 359→360, about (−22.4, −18.6) px or 1,747 px/s along the path. Scale increases by about 5.3% relative to the first close-up. No obvious bounce, overshoot, full-screen dissolve or added directional blur.
- **Idle movement.** First close-up y travels 813.5 → 802.1 → 814.1 at 220, 265, 320. Second close-up y travels 508.6 → 520.3 → 507.6 → 519.9 at 383, 430, 483, 537. Approximate float amplitude is 6 px with a 105–110 frame cycle. Rotation rocks from near 0° to about −5.5° over a half-cycle of roughly 110 frames. Keep the phases continuous. The appendix already includes this movement.
- **Gray insert.** Frame 1 silhouette is about 150 × 124 px at (256,589). Over its lifetime the tracked center varies by about ±1 px vertically and under 0.3 px horizontally, with rotation from −1.8° to +2.1° relative to frame 1.

## Type timing

The opening uses a heavy geometric sans with a soft shadow on the headline. The lists use a sharply contrasting italic serif with slanted round bullets. For a local approximation, try Montserrat SemiBold/Bold and a high-contrast italic such as Bodoni Moda Italic. Match the visible ink bounds below before adjusting point size. Exact typefaces and shadow settings are unknown.

**Reading the table.** Bounds are (left, top, width, height) in pixels at rest, including bullets. The headline box excludes the protruding brain. “Visible” is the first frame at about 3% of reference contrast or higher. Faint traces can precede this by 1–3 frames. The three numbers under “Rise” are the first frames reaching 10%, 50% and 90% of reference contrast. “Last >50%” refers to the exit. Thresholds use unrounded measurements. Compression and texture affect the readings.

| Element | Bounds | Visible f / s | Rise 10 / 50 / 90 | Last >50% | Action |
|---|---|---|---|---:|---|
| our | 128,583,40,14 | 0 / 0.000 | 0 / 0 / 0 | 141 | Already present above the bowl of b |
| br[brain]ins | 93,568,540,133 | 1 / 0.017 | 3 / 15 / 35 | 140 | Stationary fade to black |
| operates | 99,723,122,26 | 44 / 0.733 | 45 / 50 / 61 | 143 | Rises 54 px from first clear sample, settles at 66 |
| in | 228,721,22,22 | 65 / 1.083 | 66 / 72 / 81 | 142 | Rises 52 px, settles at 87 |
| two | 257,723,51,20 | 81 / 1.350 | 82 / 88 / 98 | 142 | Rises 52 px, settles at 103 |
| distinct | 314,721,101,23 | 94 / 1.567 | 95 / 101 / 110 | 143 | Rises 54 px across the stem, settles at 116 |
| modes | 422,704,195,45 | 105 / 1.750 | 106 / 109 / 115 | 142 | Red, nearly twice the ink height, fades in place |
| • Fast | 77,244,173,64 | 210 / 3.500 | 212 / 223 / 240 | 360 | Upper left |
| • Automatic | 78,338,375,64 | 232 / 3.867 | 235 / 246 / 264 | 360 | Upper left |
| • Unconscious | 79,439,437,64 | 295 / 4.917 | 296 / 307 / 325 | 358 | Upper left |
| • Slow | 318,803,185,67 | 383 / 6.383 | 385 / 397 / 418 | 574 | Lower right |
| • Conscious | 314,904,357,66 | 437 / 7.283 | 439 / 451 / 476 | 574 | Lower right |
| • Efortfull | 311,1004,311,87 | 497 / 8.283 | 500 / 511 / 530 | 573 | Lower right, descenders extend to y 1090 |

The reference reads “our brains operates in two distinct modes” and appears to spell its last label “Efortfull.” For corrected English use “Our brains operate in two distinct modes” and “Effortful.”

### Reusable type curves

- **Headline.** Contrast on frames 0, 10, 20, 30, 40, 46 is approximately 0%, 35%, 64%, 84%, 95%, 97%. A fitted fade over 0–46 is (0.563,1,0.864,0.921). Hold until 137. The letters lose contrast before the miniature disappears.
- **Word lifts.** Offset samples from 44 through 66 are `54 49 45 41 37 33 30 27 23 21 18 15 13 11 9 7 6 4 3 2 1 1 0` px. Reuse with shifts of 21, 37 and 50 frames. For a smooth approximation start one frame earlier at an inferred +59 px. Use (0.005,0.013,0.434,0.921) for displacement and (0.100,0.074,0.364,0.862) for contrast over about 23–24 frames. Keep x fixed.
- **Red emphasis.** Fitted contrast over 104–120 is (0.137,0,0.237,0.869). From 137–152 the headline and words fade out in overlapping groups. No reverse slide.
- **Lists.** Lines stay still while their contrast builds over roughly 42–46 frames. Measured first-visible gaps are 22f then 63f in list one, 54f then 60f in list two. Fit each line using the next table or replay the appendix samples. The bullets appear with the words.
- **Exit order.** “Unconscious” starts fading around 352 before “Fast” and “Automatic” at 358–359. At 360 the three lines retain about 52%, 53%, 25%. By 368 they are effectively gone. In list two the bottom line fades from 571. The upper pair drop together at 573. At 575 the remaining levels are 46%, 46%, 31%. All are near zero by 582.

| Fade span | Label | Fitted cubic Bézier | RMS |
|---|---|---|---:|
| 208–252 | Fast | (0.075,0,0.350,0.789) | 0.014 |
| 229–274 | Automatic | (0.204,0.037,0.275,0.732) | 0.012 |
| 292–334 | Unconscious | (0.089,0,0.399,0.829) | 0.004 |
| 381–427 | Slow | (0.166,0.139,0.250,0.655) | 0.013 |
| 435–480 | Conscious | (0.579,1,0.937,0.832) | 0.018 |
| 496–540 | Final line | (0.113,0.131,0.439,0.881) | 0.004 |

## Background

**Base and color.** The first frame has a near-white center (#FDFDFD), top center around #F1F1F1 and corners near #E4E4E4. Use a broad elliptical vignette. The title is almost black. Interior red pixels of “modes” have median #FF0000. List ink is dark charcoal around #292929–#303030. The brain is a detailed, softly lit cutout with bright upper ridges, deep red creases and pale edge highlights. The median of the strongly colored area at frame 180 is #DF5D51. Preserve the shading.

**Opening stem and accents.** A soft gray, downward-tapering funnel starts at about (327,718), roughly 66 px across. It narrows into an 11 px vertical stem at x 356–366, extending off the bottom. Stem green-channel readings at y 756–777 go from 251 at 0 to 208 at 15, 165 at 30 and 163 at 120. It lightens through 186 at 130, 218 at 140 and 251 at 151. The lower-right tapered zigzag enters from the right at 14, the upper-left from the left at 16. They slow almost to a stop near 84–104, then retreat quickly. Visible widths peak at 94 and 86 px respectively. Last visible frames at the sampling threshold are 145 and 144. Use tapered dark strokes with approximately 24 px between successive turning points.

**Curved stripe.** A broad gray S-shaped band reveals from upper left toward lower right, beginning at 151. A darker leading section travels down the band and leaves a lighter gradient. The bottom right starts changing near 169 and settles around 188. Approximate edge samples from the unobscured frame 586 follow. Interpolate smooth edges through these horizontal sections. Keep the band fixed through both close-ups.

```csv
y,left,right
80,0,98
160,20,182
240,102,252
320,167,310
400,228,357
480,271,393
560,303,418
640,321,433
720,329,440
800,340,453
880,360,477
960,390,513
1040,430,561
1120,482,626
1200,549,710
1279,629,719
```

**Grid.** Fine gray dotted lines with darker intersections appear at 157. Approximate pitch is 26 px horizontally and 18–19 px vertically. The initial first strong dot is near (538,264). Faint horizontal rules extend left toward x 370, from about y 246 to 1026. Between 339 and 385 the grid translates about (−682,−89) px. At the end the first column has moved off canvas to about x −144 and the last visible strong column is at x 245. The right ends of the faint rules reach x 480. The largest horizontal step is about 44 px at 360→361. Draw behind the brain.

**Fixed credit.** The reference has a small @frameco mark at (490,261), about 134 × 23 px throughout. Treat that as source attribution. For a new piece leave the slot empty or use the appropriate creator credit.

## Sound

The local audio contains a close, clear English voice, a quiet sustained tonal bed, a short low opening accent and a conspicuous springy electronic accent near the first system cue. There is no separate effects track. The following cue times are listening estimates, generally within a few tenths of a second. The visual frames above are more precise.

| Approximate seconds | Spoken cue | Visual relationship |
|---|---|---|
| 0.0–2.4 | Opening sentence about two modes | The emphasized red word arrives before the spoken sentence finishes. |
| 2.4–3.3 | System one | The fast end of the spin and a spring-like sound around 2.7–3.1 s lead into the push-in. |
| 3.3–5.5 | Fast, automatic and unconscious | The first list builds across the phrase. |
| 5.5–6.4 | System two | The diagonal move spans the cue and peaks at 6.000 s. |
| 6.4–8.0 | Deliberate and conscious | The screen condenses “deliberate” to “Slow.” |
| 8.0–9.7 | Requires significant effort | The last line appears early in the phrase. Text clears as the voice ends. |

FFmpeg EBU R128 on the complete original mix measured **−14.3 LUFS integrated**, **0.8 LU loudness range** and **−1.1 dBTP**. The range is based on a very short clip. For a future local voiceover, time the two system cues first, then offset the label fades against the spoken phrases. At 44.1 kHz each 60 fps frame covers 735 samples per channel. The final audio frame is slightly shorter.

## Frame data

All 592 frames were decoded locally with FFmpeg using the BT.709 matrix. Python/OpenCV tracked the large brain with SIFT correspondences to frame 180 and a robust similarity fit. All 456 visible frames yielded transforms, with 19–366 inlier matches and a typical within-frame median reprojection error of 0.76 px. This measures agreement among tracked features. The inferred center is less certain when most of the illustration is offscreen. The miniature uses Lucas–Kanade tracking relative to frame 1.

The tables below are CSV inside collapsible sections. A blank field denotes absence or an unavailable measurement. Stored precision supports interpolation. Small frame-to-frame changes can reflect compression and tracking noise. For a Python or C++ renderer, sample integer frames directly, keep subpixel transforms until rasterization, composite in layer order, then encode with FFmpeg at 60 fps. Do not apply the fitted easing a second time to the measured samples.


<details>
<summary>A · All 592 frames — motion, picture change and mix level</summary>

MAD is mean absolute grayscale change versus the preceding frame, 0–255. Mix is frame RMS in dBFS from a 16 kHz mono analysis copy with a −120 dB floor, distinct from the original stereo loudness measurement. x, y, scale and degrees describe the coral brain. dx and dy are pixels since the preceding frame. N counts matching features retained by the fit. Error is median inlier distance in pixels. Chroma is median R − B relative to corresponding strong-color samples in frame 180, in percent, measured through 194.

```csv
f,sec,MAD,mix_dBFS,x,y,scale,deg,dx,dy,N,err_px,chroma_pct
0,0.00000,0.0000,-120.0,,,,,,,,,
1,0.01667,2.0620,-120.0,,,,,,,,,
2,0.03333,0.2356,-120.0,,,,,,,,,
3,0.05000,0.2528,-120.0,,,,,,,,,
4,0.06667,0.2343,-93.9,,,,,,,,,
5,0.08333,0.2279,-68.7,,,,,,,,,
6,0.10000,0.2816,-35.1,,,,,,,,,
7,0.11667,0.2094,-24.9,,,,,,,,,
8,0.13333,0.2038,-18.1,,,,,,,,,
9,0.15000,0.2211,-20.9,,,,,,,,,
10,0.16667,0.2137,-19.2,,,,,,,,,
11,0.18333,0.2023,-20.0,,,,,,,,,
12,0.20000,0.2468,-24.0,,,,,,,,,
13,0.21667,0.1760,-18.8,,,,,,,,,
14,0.23333,0.1682,-13.6,,,,,,,,,
15,0.25000,0.1998,-14.7,,,,,,,,,
16,0.26667,0.1972,-13.5,,,,,,,,,
17,0.28333,0.1905,-13.9,,,,,,,,,
18,0.30000,0.2359,-15.5,,,,,,,,,
19,0.31667,0.1863,-16.4,,,,,,,,,
20,0.33333,0.1866,-21.1,,,,,,,,,
21,0.35000,0.2052,-20.9,,,,,,,,,
22,0.36667,0.2131,-21.0,,,,,,,,,
23,0.38333,0.2100,-22.7,,,,,,,,,
24,0.40000,0.2478,-16.8,,,,,,,,,
25,0.41667,0.2081,-13.0,,,,,,,,,
26,0.43333,0.1915,-13.0,,,,,,,,,
27,0.45000,0.2154,-12.5,,,,,,,,,
28,0.46667,0.2112,-13.3,,,,,,,,,
29,0.48333,0.2016,-14.8,,,,,,,,,
30,0.50000,0.2274,-13.8,,,,,,,,,
31,0.51667,0.1691,-12.4,,,,,,,,,
32,0.53333,0.1994,-13.4,,,,,,,,,
33,0.55000,0.1061,-14.6,,,,,,,,,
34,0.56667,0.1540,-13.0,,,,,,,,,
35,0.58333,0.1489,-13.4,,,,,,,,,
36,0.60000,0.1617,-13.2,,,,,,,,,
37,0.61667,0.1687,-14.9,,,,,,,,,
38,0.63333,0.1154,-15.3,,,,,,,,,
39,0.65000,0.1014,-13.8,,,,,,,,,
40,0.66667,0.1240,-18.4,,,,,,,,,
41,0.68333,0.1311,-21.6,,,,,,,,,
42,0.70000,0.1140,-20.8,,,,,,,,,
43,0.71667,0.0974,-15.5,,,,,,,,,
44,0.73333,0.1283,-23.7,,,,,,,,,
45,0.75000,0.1382,-19.5,,,,,,,,,
46,0.76667,0.1277,-14.8,,,,,,,,,
47,0.78333,0.1519,-14.7,,,,,,,,,
48,0.80000,0.1745,-15.2,,,,,,,,,
49,0.81667,0.1880,-13.1,,,,,,,,,
50,0.83333,0.2221,-13.2,,,,,,,,,
51,0.85000,0.2137,-13.6,,,,,,,,,
52,0.86667,0.2207,-13.8,,,,,,,,,
53,0.88333,0.2413,-17.8,,,,,,,,,
54,0.90000,0.2472,-22.9,,,,,,,,,
55,0.91667,0.2402,-23.0,,,,,,,,,
56,0.93333,0.2503,-22.5,,,,,,,,,
57,0.95000,0.2345,-21.9,,,,,,,,,
58,0.96667,0.2264,-24.0,,,,,,,,,
59,0.98333,0.2184,-15.6,,,,,,,,,
60,1.00000,0.2144,-13.4,,,,,,,,,
61,1.01667,0.1845,-14.0,,,,,,,,,
62,1.03333,0.1807,-12.2,,,,,,,,,
63,1.05000,0.1502,-13.0,,,,,,,,,
64,1.06667,0.1362,-13.9,,,,,,,,,
65,1.08333,0.1110,-13.3,,,,,,,,,
66,1.10000,0.1075,-12.8,,,,,,,,,
67,1.11667,0.0785,-13.2,,,,,,,,,
68,1.13333,0.0605,-15.9,,,,,,,,,
69,1.15000,0.0529,-22.8,,,,,,,,,
70,1.16667,0.0521,-22.7,,,,,,,,,
71,1.18333,0.0566,-18.4,,,,,,,,,
72,1.20000,0.0601,-17.4,,,,,,,,,
73,1.21667,0.0546,-16.0,,,,,,,,,
74,1.23333,0.0594,-18.4,,,,,,,,,
75,1.25000,0.0548,-16.3,,,,,,,,,
76,1.26667,0.0460,-15.8,,,,,,,,,
77,1.28333,0.0449,-15.1,,,,,,,,,
78,1.30000,0.0436,-18.0,,,,,,,,,
79,1.31667,0.0387,-23.2,,,,,,,,,
80,1.33333,0.0436,-23.8,,,,,,,,,
81,1.35000,0.0501,-23.5,,,,,,,,,
82,1.36667,0.0546,-22.3,,,,,,,,,
83,1.38333,0.0618,-17.7,,,,,,,,,
84,1.40000,0.0709,-19.0,,,,,,,,,
85,1.41667,0.0740,-20.5,,,,,,,,,
86,1.43333,0.0844,-21.9,,,,,,,,,
87,1.45000,0.0790,-22.3,,,,,,,,,
88,1.46667,0.0779,-13.5,,,,,,,,,
89,1.48333,0.0842,-11.2,,,,,,,,,
90,1.50000,0.0858,-9.9,,,,,,,,,
91,1.51667,0.0827,-9.7,,,,,,,,,
92,1.53333,0.0910,-10.1,,,,,,,,,
93,1.55000,0.0827,-10.2,,,,,,,,,
94,1.56667,0.0972,-18.0,,,,,,,,,
95,1.58333,0.1113,-17.9,,,,,,,,,
96,1.60000,0.1322,-20.4,,,,,,,,,
97,1.61667,0.1366,-18.7,,,,,,,,,
98,1.63333,0.1554,-14.0,,,,,,,,,
99,1.65000,0.1565,-12.3,,,,,,,,,
100,1.66667,0.1587,-17.2,,,,,,,,,
101,1.68333,0.1595,-18.2,,,,,,,,,
102,1.70000,0.1690,-20.8,,,,,,,,,
103,1.71667,0.1661,-22.1,,,,,,,,,
104,1.73333,0.1754,-20.3,,,,,,,,,
105,1.75000,0.2229,-21.7,,,,,,,,,
106,1.76667,0.2461,-21.9,,,,,,,,,
107,1.78333,0.2440,-22.4,,,,,,,,,
108,1.80000,0.2466,-20.8,,,,,,,,,
109,1.81667,0.2059,-16.9,,,,,,,,,
110,1.83333,0.2216,-14.5,,,,,,,,,
111,1.85000,0.1846,-15.8,,,,,,,,,
112,1.86667,0.1760,-15.0,,,,,,,,,
113,1.88333,0.1757,-16.3,,,,,,,,,
114,1.90000,0.1640,-15.8,,,,,,,,,
115,1.91667,0.1341,-18.4,,,,,,,,,
116,1.93333,0.0964,-22.5,,,,,,,,,
117,1.95000,0.1117,-22.1,,,,,,,,,
118,1.96667,0.0723,-18.5,,,,,,,,,
119,1.98333,0.0870,-20.7,,,,,,,,,
120,2.00000,0.4592,-21.6,,,,,,,,,
121,2.01667,0.0811,-22.5,,,,,,,,,
122,2.03333,0.1206,-17.8,,,,,,,,,
123,2.05000,0.1213,-16.2,,,,,,,,,
124,2.06667,0.1014,-16.2,,,,,,,,,
125,2.08333,0.1234,-15.2,,,,,,,,,
126,2.10000,0.1408,-17.3,,,,,,,,,
127,2.11667,0.1420,-16.8,,,,,,,,,
128,2.13333,0.1279,-17.5,,,,,,,,,
129,2.15000,0.1595,-18.5,,,,,,,,,
130,2.16667,2.3933,-18.4,366.51,1320.66,1.00034,-145.55,,,19,0.79,55
131,2.18333,3.1456,-18.9,368.01,1243.23,1.00083,-128.65,1.50,-77.43,38,0.63,62
132,2.20000,2.9624,-18.9,369.13,1198.44,1.00221,-118.93,1.12,-44.79,55,0.60,63
133,2.21667,2.9279,-19.4,369.34,1165.48,1.00047,-111.90,0.21,-32.96,71,0.48,65
134,2.23333,2.9275,-20.4,369.41,1140.55,1.00050,-106.49,0.07,-24.93,78,0.42,67
135,2.25000,3.0782,-22.1,369.47,1120.26,1.00078,-102.00,0.06,-20.30,94,0.54,68
136,2.26667,3.0772,-21.7,369.28,1103.34,1.00123,-98.29,-0.20,-16.92,110,0.65,69
137,2.28333,2.9177,-23.2,369.22,1089.52,0.99961,-95.32,-0.05,-13.82,106,0.61,70
138,2.30000,3.5007,-25.2,368.98,1077.77,0.99959,-92.72,-0.25,-11.75,100,0.65,70
139,2.31667,3.4130,-23.2,368.80,1067.89,1.00009,-90.41,-0.18,-9.88,112,0.51,72
140,2.33333,3.2620,-24.2,368.66,1059.59,0.99989,-88.50,-0.14,-8.30,127,0.61,73
141,2.35000,2.9196,-22.8,368.49,1052.51,0.99979,-86.97,-0.17,-7.07,120,0.47,73
142,2.36667,2.6944,-20.8,368.30,1046.78,0.99984,-85.60,-0.19,-5.73,125,0.53,74
143,2.38333,2.4757,-20.4,368.15,1041.91,1.00042,-84.49,-0.15,-4.88,135,0.56,74
144,2.40000,1.9048,-20.7,368.19,1038.01,1.00045,-83.61,0.04,-3.90,127,0.53,73
145,2.41667,2.0832,-20.9,368.05,1033.28,0.99987,-82.56,-0.14,-4.73,132,0.56,74
146,2.43333,2.2457,-24.4,367.90,1027.30,0.99994,-81.24,-0.15,-5.97,116,0.40,74
147,2.45000,2.2780,-25.2,367.89,1019.91,0.99981,-79.63,-0.01,-7.39,114,0.55,74
148,2.46667,2.5383,-25.5,367.59,1011.04,1.00004,-77.61,-0.30,-8.87,119,0.57,76
149,2.48333,2.7798,-23.5,367.59,999.96,0.99974,-75.25,0.00,-11.07,118,0.44,76
150,2.50000,2.9179,-23.1,367.35,986.49,1.00007,-72.35,-0.24,-13.47,116,0.53,76
151,2.51667,4.1799,-26.3,367.06,969.92,1.00003,-68.82,-0.29,-16.57,110,0.57,78
152,2.53333,5.6108,-23.9,366.77,949.03,1.00059,-64.24,-0.29,-20.89,119,0.66,79
153,2.55000,4.2171,-25.4,366.39,922.35,1.00065,-58.51,-0.38,-26.68,110,0.74,79
154,2.56667,4.9715,-21.6,366.02,886.49,1.00002,-50.91,-0.37,-35.86,99,0.80,81
155,2.58333,6.3409,-20.7,364.92,832.30,1.00049,-39.39,-1.11,-54.19,100,0.78,85
156,2.60000,12.5432,-21.4,361.90,705.05,0.99919,-12.68,-3.02,-127.25,104,0.68,98
157,2.61667,8.6148,-22.0,360.17,647.35,0.99971,-0.65,-1.73,-57.70,182,0.36,100
158,2.63333,0.2661,-16.1,360.14,647.35,1.00001,-0.60,-0.03,0.00,176,0.35,100
159,2.65000,0.2638,-12.8,360.16,647.39,1.00010,-0.56,0.02,0.04,175,0.35,100
160,2.66667,0.2175,-13.2,360.09,647.42,0.99993,-0.52,-0.07,0.02,175,0.35,100
161,2.68333,0.2471,-14.6,360.08,647.44,1.00008,-0.46,-0.01,0.02,182,0.31,100
162,2.70000,0.2646,-18.8,360.09,647.48,0.99993,-0.44,0.01,0.04,182,0.32,100
163,2.71667,0.3063,-19.0,360.05,647.51,0.99989,-0.40,-0.03,0.03,183,0.33,100
164,2.73333,0.3371,-20.0,360.05,647.59,0.99979,-0.34,0.00,0.08,186,0.28,100
165,2.75000,0.3193,-22.9,360.02,647.68,0.99984,-0.29,-0.03,0.09,204,0.31,100
166,2.76667,0.2594,-22.7,359.99,647.79,0.99975,-0.27,-0.02,0.11,199,0.28,100
167,2.78333,0.2904,-23.2,360.00,647.85,0.99965,-0.23,0.01,0.06,197,0.28,100
168,2.80000,0.2448,-20.8,360.02,647.98,0.99971,-0.21,0.02,0.12,212,0.26,100
169,2.81667,0.2611,-14.3,360.03,648.09,0.99970,-0.19,0.01,0.12,213,0.27,100
170,2.83333,0.2762,-12.9,360.02,648.19,1.00007,-0.15,-0.01,0.10,218,0.22,100
171,2.85000,0.3250,-12.3,360.01,648.32,0.99990,-0.13,-0.01,0.13,231,0.20,100
172,2.86667,0.2747,-13.9,360.00,648.48,0.99989,-0.11,-0.01,0.16,223,0.21,100
173,2.88333,0.3028,-12.3,359.99,648.64,0.99986,-0.10,-0.01,0.16,238,0.19,100
174,2.90000,0.2608,-13.8,360.00,648.80,0.99985,-0.08,0.01,0.16,248,0.19,100
175,2.91667,0.2542,-14.6,359.99,648.99,1.00005,-0.06,-0.01,0.19,229,0.19,100
176,2.93333,0.2784,-14.5,359.98,649.18,0.99994,-0.05,-0.02,0.19,229,0.16,100
177,2.95000,0.2878,-15.2,360.00,649.40,0.99996,-0.03,0.02,0.22,238,0.13,100
178,2.96667,0.2761,-16.2,360.01,649.59,0.99999,-0.02,0.01,0.19,251,0.13,100
179,2.98333,0.2762,-16.1,359.98,649.77,0.99991,-0.01,-0.03,0.18,262,0.09,100
180,3.00000,0.2901,-14.8,360.00,650.00,1.00000,0.00,0.02,0.23,366,0.00,100
181,3.01667,0.2503,-15.9,359.99,650.22,1.00003,0.01,-0.01,0.22,243,0.08,100
182,3.03333,0.2645,-16.8,360.01,650.46,1.00019,0.01,0.02,0.23,254,0.12,100
183,3.05000,0.3245,-18.1,360.00,650.73,1.00004,0.02,-0.01,0.28,242,0.15,100
184,3.06667,0.2369,-16.8,359.98,651.02,1.00016,0.00,-0.02,0.29,244,0.13,100
185,3.08333,0.2526,-18.3,359.99,651.25,1.00016,0.00,0.01,0.23,201,0.17,100
186,3.10000,0.3074,-18.6,360.00,651.50,1.00014,0.01,0.01,0.25,232,0.15,100
187,3.11667,0.2337,-17.6,360.01,651.77,0.99998,0.01,0.02,0.27,220,0.14,100
188,3.13333,0.1774,-20.5,359.98,651.97,1.00019,0.00,-0.03,0.20,248,0.13,100
189,3.15000,0.2029,-21.8,360.00,652.17,1.00005,-0.01,0.02,0.20,241,0.16,100
190,3.16667,0.1669,-22.4,360.00,652.41,0.99994,-0.02,0.00,0.24,231,0.19,100
191,3.18333,0.1482,-23.1,359.98,652.60,1.00012,-0.03,-0.02,0.19,246,0.20,100
192,3.20000,0.1683,-22.8,360.00,652.79,0.99994,-0.02,0.01,0.19,229,0.22,100
193,3.21667,0.1601,-21.8,359.99,653.01,1.00027,-0.03,-0.01,0.22,212,0.20,100
194,3.23333,0.1257,-17.6,360.00,653.14,1.00022,-0.06,0.01,0.14,204,0.23,100
195,3.25000,1.5842,-20.9,361.37,654.95,1.00746,-0.09,1.38,1.81,210,0.31,
196,3.26667,6.0804,-23.9,375.46,672.28,1.07772,-0.08,14.08,17.33,173,0.45,
197,3.28333,6.6086,-25.1,388.60,688.34,1.14392,-0.10,13.15,16.06,144,0.55,
198,3.30000,7.0479,-26.7,400.82,703.37,1.20452,-0.12,12.21,15.02,135,0.49,
199,3.31667,7.3199,-24.3,411.89,717.08,1.26065,-0.21,11.08,13.72,135,0.53,
200,3.33333,7.4729,-17.9,422.01,729.73,1.31278,-0.17,10.12,12.65,149,0.69,
201,3.35000,7.6984,-17.1,431.56,741.33,1.35872,-0.23,9.55,11.60,148,0.60,
202,3.36667,7.5923,-23.4,439.98,751.75,1.40170,-0.28,8.42,10.42,143,0.50,
203,3.38333,7.4360,-25.5,447.64,761.17,1.44018,-0.32,7.66,9.42,129,0.56,
204,3.40000,7.1044,-24.0,454.65,769.66,1.47468,-0.38,7.00,8.49,129,0.55,
205,3.41667,6.5309,-21.3,460.68,776.99,1.50451,-0.40,6.03,7.33,116,0.59,
206,3.43333,6.0527,-15.2,466.04,783.57,1.53098,-0.47,5.36,6.58,106,0.67,
207,3.45000,5.6018,-20.9,470.33,789.24,1.55337,-0.44,4.29,5.67,117,0.49,
208,3.46667,5.0219,-18.4,474.48,794.21,1.57330,-0.48,4.15,4.97,105,0.58,
209,3.48333,4.4645,-20.1,477.96,798.27,1.58994,-0.58,3.49,4.06,106,0.53,
210,3.50000,4.0111,-23.7,480.84,801.97,1.60563,-0.63,2.88,3.70,97,0.60,
211,3.51667,3.3774,-23.7,483.17,804.75,1.61723,-0.66,2.33,2.78,103,0.61,
212,3.53333,2.9828,-21.3,485.13,807.13,1.62687,-0.72,1.96,2.38,101,0.60,
213,3.55000,2.5607,-21.7,486.71,809.16,1.63620,-0.78,1.58,2.04,94,0.62,
214,3.56667,2.0717,-18.5,488.09,810.59,1.64129,-0.82,1.38,1.42,92,0.50,
215,3.58333,1.6242,-21.1,489.08,811.90,1.64746,-0.94,0.99,1.31,85,0.61,
216,3.60000,1.2565,-22.1,489.69,812.43,1.64789,-0.94,0.61,0.53,93,0.74,
217,3.61667,0.8771,-25.5,490.32,813.04,1.65212,-1.01,0.63,0.60,80,0.54,
218,3.63333,0.5405,-20.8,490.67,813.27,1.65415,-1.07,0.35,0.24,94,0.50,
219,3.65000,0.4323,-21.7,490.84,813.38,1.65468,-1.15,0.17,0.10,100,0.59,
220,3.66667,0.3280,-17.1,490.96,813.54,1.65645,-1.21,0.12,0.16,97,0.62,
221,3.68333,0.3531,-13.7,491.09,813.42,1.65604,-1.27,0.13,-0.12,89,0.57,
222,3.70000,0.3879,-15.6,491.05,813.29,1.65611,-1.34,-0.04,-0.12,94,0.49,
223,3.71667,0.4460,-14.4,491.10,813.09,1.65638,-1.40,0.05,-0.20,99,0.53,
224,3.73333,0.4251,-14.5,491.08,812.86,1.65494,-1.49,-0.02,-0.24,89,0.59,
225,3.75000,0.4946,-14.3,491.17,812.65,1.65518,-1.54,0.09,-0.21,94,0.63,
226,3.76667,0.4807,-14.7,491.10,812.46,1.65550,-1.63,-0.07,-0.19,92,0.54,
227,3.78333,0.5048,-15.0,491.24,812.08,1.65549,-1.65,0.14,-0.38,91,0.68,
228,3.80000,0.4998,-13.8,491.40,811.89,1.65696,-1.77,0.16,-0.20,98,0.66,
229,3.81667,0.6001,-14.6,491.27,811.58,1.65736,-1.81,-0.13,-0.31,89,0.61,
230,3.83333,0.5592,-14.7,491.17,811.23,1.65580,-1.93,-0.10,-0.35,103,0.60,
231,3.85000,0.6174,-15.4,491.17,810.86,1.65550,-2.02,-0.00,-0.38,98,0.69,
232,3.86667,0.6686,-16.7,491.30,810.66,1.65700,-2.14,0.14,-0.20,102,0.59,
233,3.88333,0.6751,-20.1,491.26,810.28,1.65704,-2.17,-0.04,-0.38,98,0.62,
234,3.90000,0.6771,-22.1,491.41,809.93,1.65644,-2.28,0.15,-0.35,96,0.60,
235,3.91667,0.7736,-22.7,491.43,809.62,1.65635,-2.43,0.02,-0.32,88,0.57,
236,3.93333,0.7426,-24.5,491.49,809.15,1.65668,-2.47,0.06,-0.47,99,0.56,
237,3.95000,0.7476,-24.2,491.49,808.79,1.65676,-2.56,0.00,-0.35,101,0.59,
238,3.96667,0.7758,-21.8,491.56,808.41,1.65775,-2.64,0.07,-0.38,94,0.66,
239,3.98333,0.8306,-19.6,491.50,807.88,1.65608,-2.77,-0.07,-0.53,100,0.63,
240,4.00000,1.3637,-23.0,491.64,807.57,1.65748,-2.91,0.14,-0.31,90,0.59,
241,4.01667,0.7491,-23.9,491.46,807.06,1.65720,-2.94,-0.18,-0.51,86,0.63,
242,4.03333,0.7219,-22.0,491.73,806.86,1.65675,-3.08,0.26,-0.20,83,0.65,
243,4.05000,0.7292,-15.1,491.53,806.34,1.65687,-3.15,-0.19,-0.51,86,0.60,
244,4.06667,0.6655,-14.6,491.58,805.94,1.65675,-3.25,0.05,-0.41,99,0.58,
245,4.08333,0.6429,-14.5,491.71,805.68,1.65650,-3.38,0.12,-0.26,92,0.58,
246,4.10000,0.7261,-13.5,491.72,805.26,1.65594,-3.49,0.01,-0.41,96,0.60,
247,4.11667,0.5876,-13.7,491.85,805.04,1.65567,-3.56,0.13,-0.22,93,0.61,
248,4.13333,0.6089,-14.8,491.82,804.65,1.65700,-3.61,-0.03,-0.39,100,0.61,
249,4.15000,0.5772,-21.0,491.72,804.32,1.65633,-3.69,-0.10,-0.34,92,0.57,
250,4.16667,0.5301,-16.2,491.91,804.07,1.65531,-3.80,0.20,-0.25,85,0.63,
251,4.18333,0.4954,-14.0,491.96,803.94,1.65683,-3.90,0.05,-0.13,90,0.69,
252,4.20000,0.5982,-13.8,491.89,803.61,1.65551,-3.94,-0.08,-0.33,92,0.65,
253,4.21667,0.4583,-15.3,492.05,803.49,1.65784,-4.01,0.16,-0.12,83,0.72,
254,4.23333,0.4633,-14.3,492.01,803.24,1.65641,-4.09,-0.04,-0.25,96,0.65,
255,4.25000,0.4435,-14.0,492.10,802.99,1.65533,-4.19,0.09,-0.25,103,0.60,
256,4.26667,0.3882,-12.7,492.00,802.87,1.65561,-4.20,-0.10,-0.12,92,0.58,
257,4.28333,0.3853,-13.4,492.07,802.71,1.65566,-4.29,0.07,-0.16,92,0.57,
258,4.30000,0.4389,-14.3,492.02,802.60,1.65620,-4.36,-0.05,-0.11,92,0.66,
259,4.31667,0.3412,-15.6,491.84,802.45,1.65651,-4.35,-0.18,-0.15,88,0.71,
260,4.33333,0.3612,-15.8,492.24,802.37,1.65610,-4.50,0.40,-0.07,97,0.62,
261,4.35000,0.3101,-15.3,492.19,802.17,1.65655,-4.56,-0.05,-0.20,99,0.59,
262,4.36667,0.2839,-15.1,492.27,802.21,1.65672,-4.62,0.07,0.04,85,0.59,
263,4.38333,0.2673,-15.6,492.26,802.05,1.65555,-4.67,-0.00,-0.16,92,0.64,
264,4.40000,0.3278,-16.3,492.33,802.02,1.65589,-4.72,0.07,-0.03,95,0.62,
265,4.41667,0.2182,-15.2,492.11,802.09,1.65543,-4.71,-0.22,0.07,95,0.65,
266,4.43333,0.2814,-16.7,492.16,802.02,1.65523,-4.81,0.05,-0.07,104,0.71,
267,4.45000,0.2236,-20.8,492.23,802.00,1.65595,-4.85,0.07,-0.02,96,0.68,
268,4.46667,0.1877,-17.9,492.40,802.02,1.65490,-4.92,0.17,0.02,89,0.65,
269,4.48333,0.1984,-13.5,492.29,802.03,1.65546,-4.95,-0.11,0.01,93,0.70,
270,4.50000,0.2463,-13.3,491.93,802.18,1.65509,-4.93,-0.36,0.15,84,0.69,
271,4.51667,0.1707,-13.6,492.24,802.14,1.65600,-5.03,0.31,-0.04,90,0.63,
272,4.53333,0.2402,-15.8,492.33,802.27,1.65556,-5.08,0.09,0.13,95,0.64,
273,4.55000,0.1828,-20.1,492.26,802.38,1.65587,-5.10,-0.07,0.10,95,0.65,
274,4.56667,0.1670,-23.6,492.09,802.53,1.65683,-5.09,-0.17,0.15,87,0.62,
275,4.58333,0.2006,-23.5,492.36,802.75,1.65626,-5.19,0.27,0.22,95,0.62,
276,4.60000,0.2127,-23.1,492.42,802.85,1.65655,-5.26,0.05,0.10,93,0.68,
277,4.61667,0.2361,-22.3,492.33,802.91,1.65606,-5.27,-0.09,0.06,89,0.75,
278,4.63333,0.3143,-21.6,492.49,803.29,1.65578,-5.27,0.16,0.38,94,0.63,
279,4.65000,0.2317,-19.3,492.55,803.40,1.65717,-5.34,0.06,0.11,94,0.62,
280,4.66667,0.2908,-20.8,492.52,803.56,1.65439,-5.36,-0.03,0.16,83,0.64,
281,4.68333,0.3469,-18.3,492.41,803.90,1.65366,-5.36,-0.11,0.34,88,0.67,
282,4.70000,0.3390,-17.5,492.49,804.16,1.65679,-5.41,0.08,0.27,94,0.71,
283,4.71667,0.3723,-17.3,492.53,804.45,1.65693,-5.39,0.04,0.28,101,0.70,
284,4.73333,0.4368,-17.2,492.58,804.76,1.65626,-5.45,0.04,0.31,99,0.62,
285,4.75000,0.3856,-14.6,492.49,805.03,1.65716,-5.46,-0.08,0.28,92,0.68,
286,4.76667,0.4069,-15.5,492.52,805.20,1.65614,-5.42,0.02,0.17,89,0.76,
287,4.78333,0.4968,-15.8,492.40,805.61,1.65606,-5.48,-0.12,0.41,104,0.68,
288,4.80000,0.4809,-16.9,492.44,806.09,1.65611,-5.52,0.04,0.48,99,0.69,
289,4.81667,0.4896,-16.2,492.61,806.34,1.65647,-5.56,0.17,0.25,102,0.71,
290,4.83333,0.5624,-17.6,492.49,806.76,1.65589,-5.54,-0.12,0.42,95,0.66,
291,4.85000,0.5399,-18.8,492.66,807.24,1.65636,-5.55,0.16,0.48,91,0.74,
292,4.86667,0.6143,-21.1,492.46,807.50,1.65710,-5.50,-0.20,0.26,95,0.76,
293,4.88333,0.5809,-21.8,492.65,807.93,1.65633,-5.53,0.20,0.43,99,0.73,
294,4.90000,0.7297,-17.3,492.31,808.50,1.65513,-5.52,-0.35,0.57,94,0.70,
295,4.91667,0.6913,-14.7,492.36,808.93,1.65762,-5.51,0.05,0.43,102,0.70,
296,4.93333,0.6391,-21.2,492.14,809.36,1.65494,-5.49,-0.22,0.44,88,0.71,
297,4.95000,0.6209,-21.2,491.99,809.75,1.65582,-5.45,-0.15,0.39,74,0.71,
298,4.96667,0.5640,-20.0,492.48,809.90,1.65610,-5.49,0.49,0.15,86,0.77,
299,4.98333,0.6117,-16.3,492.35,810.35,1.65569,-5.48,-0.13,0.45,85,0.84,
300,5.00000,0.5576,-15.1,492.39,810.71,1.65653,-5.45,0.04,0.37,85,0.61,
301,5.01667,0.5285,-12.5,492.43,811.11,1.65685,-5.46,0.03,0.40,87,0.73,
302,5.03333,0.5606,-12.3,492.53,811.32,1.65694,-5.40,0.11,0.21,97,0.73,
303,5.05000,0.4784,-14.0,492.69,811.78,1.65732,-5.49,0.16,0.46,86,0.72,
304,5.06667,0.4365,-13.7,492.61,811.98,1.65679,-5.42,-0.09,0.20,83,0.60,
305,5.08333,0.4577,-15.0,492.28,812.28,1.65751,-5.33,-0.32,0.30,93,0.66,
306,5.10000,0.4652,-15.6,492.62,812.44,1.65674,-5.41,0.34,0.16,93,0.74,
307,5.11667,0.3611,-19.8,492.48,812.69,1.65757,-5.32,-0.14,0.25,99,0.66,
308,5.13333,0.4406,-20.2,492.41,812.78,1.65518,-5.29,-0.07,0.09,95,0.66,
309,5.15000,0.3337,-23.5,492.45,812.97,1.65616,-5.27,0.04,0.19,93,0.61,
310,5.16667,0.3200,-21.5,492.26,812.99,1.65533,-5.16,-0.20,0.02,88,0.74,
311,5.18333,0.3428,-19.8,492.35,813.40,1.65554,-5.20,0.09,0.41,103,0.69,
312,5.20000,0.3493,-22.3,492.36,813.54,1.65560,-5.18,0.02,0.13,103,0.77,
313,5.21667,0.2461,-24.8,492.35,813.61,1.65564,-5.12,-0.01,0.07,103,0.75,
314,5.23333,0.3122,-21.6,492.38,813.72,1.65558,-5.11,0.03,0.11,96,0.80,
315,5.25000,0.2460,-22.6,492.52,813.88,1.65518,-5.10,0.14,0.16,93,0.81,
316,5.26667,0.2381,-20.4,491.98,813.98,1.65579,-4.97,-0.54,0.10,83,0.71,
317,5.28333,0.2518,-20.0,492.22,813.90,1.65538,-4.89,0.24,-0.08,83,0.76,
318,5.30000,0.2926,-22.7,492.13,814.08,1.65568,-4.91,-0.09,0.18,85,0.76,
319,5.31667,0.2416,-22.7,492.38,814.14,1.65603,-4.92,0.24,0.06,90,0.71,
320,5.33333,0.2797,-24.4,492.13,814.08,1.65619,-4.78,-0.25,-0.05,107,0.83,
321,5.35000,0.2343,-24.2,491.96,814.12,1.65562,-4.76,-0.17,0.03,99,0.68,
322,5.36667,0.2409,-23.0,492.03,814.09,1.65542,-4.75,0.07,-0.03,95,0.65,
323,5.38333,0.2408,-23.2,492.34,814.03,1.65713,-4.70,0.31,-0.06,99,0.62,
324,5.40000,0.2996,-22.8,492.13,814.06,1.65585,-4.62,-0.21,0.03,97,0.75,
325,5.41667,0.2662,-24.3,491.98,813.83,1.65472,-4.55,-0.16,-0.23,91,0.72,
326,5.43333,0.2963,-23.0,492.18,813.87,1.65621,-4.52,0.21,0.04,96,0.69,
327,5.45000,0.2864,-24.3,492.16,813.79,1.65601,-4.48,-0.02,-0.08,97,0.66,
328,5.46667,0.2650,-24.1,492.14,813.70,1.65617,-4.40,-0.02,-0.09,100,0.69,
329,5.48333,0.2759,-25.7,492.14,813.49,1.65630,-4.33,-0.00,-0.21,102,0.69,
330,5.50000,0.3586,-24.1,491.99,813.34,1.65665,-4.23,-0.16,-0.15,94,0.66,
331,5.51667,0.3034,-22.2,491.81,813.27,1.65466,-4.19,-0.18,-0.07,91,0.73,
332,5.53333,0.3400,-20.4,492.07,813.05,1.65623,-4.14,0.26,-0.22,83,0.63,
333,5.55000,0.3489,-18.8,491.92,812.87,1.65547,-4.06,-0.14,-0.18,89,0.66,
334,5.56667,0.3464,-19.7,491.78,812.58,1.65508,-3.96,-0.14,-0.29,93,0.73,
335,5.58333,0.3425,-16.2,491.99,812.42,1.65633,-3.95,0.21,-0.16,97,0.71,
336,5.60000,0.4373,-17.0,491.94,812.29,1.65617,-3.86,-0.05,-0.13,90,0.77,
337,5.61667,0.4666,-18.5,491.82,811.97,1.65693,-3.77,-0.12,-0.31,99,0.81,
338,5.63333,0.8924,-21.3,491.17,811.30,1.65633,-3.66,-0.66,-0.68,82,0.69,
339,5.65000,1.2051,-21.2,490.58,810.42,1.65776,-3.56,-0.59,-0.87,97,0.63,
340,5.66667,1.7397,-21.4,489.77,809.52,1.65806,-3.52,-0.81,-0.90,85,0.74,
341,5.68333,2.1524,-19.8,488.52,808.04,1.65812,-3.46,-1.25,-1.47,88,0.75,
342,5.70000,2.7323,-19.2,486.69,806.34,1.65767,-3.29,-1.83,-1.70,89,0.77,
343,5.71667,3.0756,-19.8,484.66,804.35,1.65708,-3.18,-2.03,-1.99,93,0.71,
344,5.73333,3.4654,-15.8,482.37,802.06,1.65851,-3.14,-2.29,-2.29,91,0.79,
345,5.75000,4.0449,-12.4,479.17,799.28,1.66030,-3.01,-3.20,-2.78,92,0.74,
346,5.76667,4.5591,-12.2,475.87,796.00,1.66094,-2.93,-3.30,-3.28,104,0.83,
347,5.78333,5.1704,-14.9,471.82,792.32,1.66123,-2.80,-4.05,-3.68,94,0.85,
348,5.80000,5.8126,-19.2,467.18,788.05,1.66251,-2.71,-4.64,-4.26,103,0.70,
349,5.81667,6.4727,-23.4,461.73,783.29,1.66416,-2.61,-5.45,-4.76,97,0.79,
350,5.83333,7.1731,-23.1,455.59,777.63,1.66428,-2.50,-6.14,-5.66,94,0.73,
351,5.85000,7.9715,-25.5,448.15,771.33,1.66670,-2.38,-7.44,-6.30,106,0.78,
352,5.86667,8.7827,-24.1,439.77,763.91,1.66773,-2.28,-8.39,-7.42,108,0.86,
353,5.88333,9.6267,-25.2,430.30,755.76,1.67128,-2.25,-9.46,-8.15,101,0.73,
354,5.90000,10.6479,-22.7,419.00,746.19,1.67446,-2.14,-11.30,-9.57,99,0.79,
355,5.91667,11.4785,-19.1,406.24,735.30,1.67744,-2.04,-12.76,-10.89,121,0.85,
356,5.93333,12.3459,-17.8,391.23,722.69,1.68205,-1.95,-15.01,-12.61,92,0.77,
357,5.95000,13.2543,-15.5,374.58,708.68,1.68527,-1.87,-16.66,-14.02,112,0.76,
358,5.96667,13.9333,-17.3,356.32,693.47,1.68964,-1.81,-18.25,-15.21,101,0.80,
359,5.98333,14.7659,-17.6,335.25,675.82,1.69444,-1.73,-21.08,-17.64,88,0.75,
360,6.00000,15.1411,-16.1,312.87,657.19,1.70099,-1.58,-22.37,-18.63,95,0.78,
361,6.01667,14.4982,-21.6,291.60,639.55,1.70488,-1.55,-21.27,-17.64,86,0.81,
362,6.03333,14.3240,-21.7,270.00,621.75,1.70995,-1.50,-21.60,-17.80,92,0.91,
363,6.05000,13.7383,-20.7,251.78,606.36,1.71316,-1.40,-18.23,-15.39,86,0.89,
364,6.06667,13.3385,-20.6,234.81,591.62,1.71892,-1.12,-16.97,-14.75,88,1.03,
365,6.08333,12.5603,-19.3,219.73,579.81,1.72304,-1.24,-15.09,-11.81,100,0.88,
366,6.10000,11.7730,-19.3,206.68,568.73,1.72484,-1.16,-13.05,-11.07,105,0.83,
367,6.11667,10.7149,-21.5,195.29,559.57,1.72920,-1.15,-11.39,-9.16,96,0.91,
368,6.13333,9.8525,-23.3,185.65,551.05,1.72965,-1.02,-9.64,-8.53,101,0.91,
369,6.15000,8.9998,-13.8,176.96,544.26,1.73369,-0.98,-8.69,-6.78,98,0.76,
370,6.16667,8.1541,-13.6,169.82,538.16,1.73522,-0.96,-7.14,-6.11,109,0.78,
371,6.18333,7.3250,-13.6,163.28,532.82,1.73748,-0.86,-6.53,-5.34,98,0.80,
372,6.20000,6.6233,-15.0,157.88,528.20,1.73599,-0.85,-5.40,-4.62,89,0.74,
373,6.21667,5.9080,-13.7,153.24,524.46,1.73848,-0.83,-4.64,-3.74,93,0.76,
374,6.23333,5.2133,-16.8,149.06,520.93,1.73955,-0.70,-4.18,-3.52,90,0.74,
375,6.25000,4.6152,-16.8,145.76,517.94,1.73948,-0.63,-3.30,-2.99,86,0.84,
376,6.26667,4.0953,-20.3,142.59,515.61,1.74191,-0.55,-3.18,-2.32,79,0.77,
377,6.28333,3.4881,-20.2,140.10,513.68,1.74147,-0.56,-2.49,-1.93,75,0.82,
378,6.30000,3.1076,-21.9,138.16,511.94,1.74242,-0.50,-1.93,-1.75,96,0.91,
379,6.31667,2.5518,-22.1,136.50,510.67,1.74296,-0.44,-1.66,-1.27,93,0.74,
380,6.33333,2.2077,-21.8,135.03,509.68,1.74348,-0.40,-1.48,-1.00,87,0.83,
381,6.35000,1.7527,-22.5,134.18,508.85,1.74383,-0.33,-0.85,-0.83,88,0.82,
382,6.36667,1.3432,-21.7,133.14,508.36,1.74544,-0.26,-1.04,-0.49,93,0.84,
383,6.38333,0.7985,-23.5,133.17,508.58,1.74402,-0.31,0.04,0.22,92,0.84,
384,6.40000,0.4003,-26.2,133.02,508.50,1.74383,-0.27,-0.15,-0.08,94,0.91,
385,6.41667,0.3800,-25.0,132.84,508.43,1.74387,-0.22,-0.18,-0.07,93,0.88,
386,6.43333,0.4552,-25.2,132.69,508.64,1.74474,-0.20,-0.15,0.22,94,0.88,
387,6.45000,0.4019,-26.1,132.90,508.83,1.74329,-0.16,0.21,0.18,100,0.80,
388,6.46667,0.4111,-22.9,132.99,509.24,1.74331,-0.16,0.09,0.42,98,0.81,
389,6.48333,0.4602,-17.4,132.93,509.43,1.74374,-0.13,-0.06,0.19,96,0.87,
390,6.50000,0.4692,-13.2,132.72,509.82,1.74494,-0.09,-0.21,0.39,85,0.73,
391,6.51667,0.4833,-13.2,132.73,509.75,1.74390,-0.03,0.01,-0.07,90,0.87,
392,6.53333,0.5287,-14.2,132.86,510.26,1.74405,-0.07,0.12,0.51,95,0.81,
393,6.55000,0.4858,-21.5,132.90,510.67,1.74477,-0.04,0.04,0.41,84,0.87,
394,6.56667,0.5309,-24.7,132.83,510.66,1.74445,0.00,-0.08,-0.00,90,0.76,
395,6.58333,0.5191,-23.2,132.81,511.16,1.74428,-0.06,-0.02,0.50,88,0.84,
396,6.60000,0.5667,-15.9,132.82,511.51,1.74439,-0.04,0.01,0.35,91,0.81,
397,6.61667,0.5631,-16.7,132.83,511.71,1.74474,0.07,0.01,0.20,84,0.78,
398,6.63333,0.6679,-21.0,132.70,512.45,1.74509,0.02,-0.12,0.74,98,0.80,
399,6.65000,0.5579,-16.1,132.78,512.84,1.74487,0.02,0.07,0.38,92,0.84,
400,6.66667,0.5732,-16.2,132.65,513.14,1.74462,0.02,-0.12,0.30,99,0.84,
401,6.68333,0.6693,-18.0,132.65,513.40,1.74500,0.08,-0.01,0.27,99,0.87,
402,6.70000,0.7080,-17.7,132.74,513.91,1.74463,0.07,0.10,0.50,95,0.79,
403,6.71667,0.6512,-21.0,132.78,514.55,1.74393,0.04,0.04,0.65,84,0.79,
404,6.73333,0.6425,-20.5,132.78,515.01,1.74487,0.01,-0.00,0.46,84,0.78,
405,6.75000,0.5842,-25.8,132.74,515.29,1.74471,0.05,-0.04,0.28,90,0.77,
406,6.76667,0.5553,-23.1,132.74,515.61,1.74483,0.04,-0.01,0.32,98,0.79,
407,6.78333,0.5291,-21.7,132.85,516.11,1.74413,0.03,0.11,0.49,91,0.78,
408,6.80000,0.5007,-20.4,132.74,516.54,1.74455,0.03,-0.11,0.43,91,0.86,
409,6.81667,0.4861,-15.6,132.72,516.71,1.74443,0.04,-0.02,0.17,87,0.82,
410,6.83333,0.4677,-14.7,132.77,517.21,1.74418,0.01,0.05,0.50,85,0.84,
411,6.85000,0.4129,-15.4,132.82,517.68,1.74443,-0.03,0.05,0.47,80,0.85,
412,6.86667,0.3638,-15.9,132.61,517.72,1.74401,-0.01,-0.21,0.03,87,0.88,
413,6.88333,0.3677,-17.4,132.68,518.13,1.74446,-0.04,0.07,0.42,79,0.89,
414,6.90000,0.3658,-18.6,132.76,518.43,1.74427,-0.07,0.08,0.30,90,0.91,
415,6.91667,0.2775,-17.0,132.75,518.66,1.74379,-0.13,-0.01,0.22,87,0.84,
416,6.93333,0.3282,-16.2,132.68,518.86,1.74372,-0.15,-0.07,0.20,92,0.83,
417,6.95000,0.2652,-11.6,132.86,519.12,1.74369,-0.17,0.18,0.26,97,0.92,
418,6.96667,0.1635,-9.4,132.85,519.18,1.74267,-0.17,-0.01,0.06,92,0.93,
419,6.98333,0.1854,-9.9,132.58,519.31,1.74365,-0.17,-0.26,0.13,82,0.88,
420,7.00000,0.2164,-9.9,132.86,519.54,1.74323,-0.26,0.27,0.23,94,0.85,
421,7.01667,0.1422,-9.6,132.85,519.68,1.74354,-0.28,-0.01,0.14,90,0.89,
422,7.03333,0.1891,-14.8,132.77,519.86,1.74361,-0.30,-0.08,0.17,85,0.87,
423,7.05000,0.1349,-19.7,132.73,520.00,1.74359,-0.35,-0.04,0.15,84,0.78,
424,7.06667,0.1396,-18.8,132.84,520.11,1.74437,-0.39,0.12,0.11,88,0.86,
425,7.08333,0.1571,-22.6,132.88,520.22,1.74413,-0.42,0.04,0.10,89,0.82,
426,7.10000,0.1845,-18.6,132.80,520.15,1.74423,-0.44,-0.08,-0.07,91,0.81,
427,7.11667,0.1737,-15.2,132.99,520.18,1.74383,-0.48,0.19,0.03,90,0.82,
428,7.13333,0.2427,-12.2,132.85,520.27,1.74496,-0.53,-0.14,0.09,89,0.80,
429,7.15000,0.2031,-12.5,132.94,520.36,1.74469,-0.58,0.09,0.09,94,0.89,
430,7.16667,0.2312,-12.1,132.95,520.28,1.74481,-0.63,0.02,-0.08,88,0.76,
431,7.18333,0.2487,-11.4,133.19,520.42,1.74398,-0.77,0.24,0.13,83,0.84,
432,7.20000,0.3023,-12.6,133.07,520.17,1.74248,-0.74,-0.12,-0.25,75,0.82,
433,7.21667,0.3089,-12.8,132.99,520.31,1.74392,-0.81,-0.08,0.14,79,0.81,
434,7.23333,0.3559,-15.7,133.12,520.23,1.74310,-0.92,0.13,-0.08,82,0.81,
435,7.25000,0.3469,-20.9,132.99,520.17,1.74394,-0.93,-0.13,-0.06,87,0.80,
436,7.26667,0.4235,-19.6,133.13,520.13,1.74431,-1.00,0.14,-0.04,88,0.82,
437,7.28333,0.4561,-18.2,133.17,519.93,1.74401,-1.07,0.04,-0.20,87,0.87,
438,7.30000,0.5217,-17.0,133.19,519.73,1.74294,-1.12,0.02,-0.20,83,0.83,
439,7.31667,0.5208,-17.7,133.11,519.59,1.74448,-1.16,-0.09,-0.14,87,0.87,
440,7.33333,0.5614,-19.0,133.07,519.38,1.74410,-1.24,-0.04,-0.21,76,0.86,
441,7.35000,0.5783,-19.0,133.24,519.34,1.74514,-1.35,0.17,-0.04,77,0.88,
442,7.36667,0.6027,-20.6,133.24,519.06,1.74526,-1.39,0.00,-0.28,84,0.86,
443,7.38333,0.6078,-18.3,133.25,518.85,1.74448,-1.48,0.01,-0.21,93,0.77,
444,7.40000,0.7145,-23.7,133.35,518.47,1.74427,-1.53,0.10,-0.38,97,0.88,
445,7.41667,0.6694,-21.3,133.24,518.30,1.74485,-1.60,-0.11,-0.17,91,0.80,
446,7.43333,0.7135,-24.1,133.21,518.28,1.74572,-1.76,-0.03,-0.02,87,0.91,
447,7.45000,0.7524,-17.0,133.41,517.52,1.74373,-1.76,0.20,-0.76,93,0.81,
448,7.46667,0.7650,-18.2,133.52,517.45,1.74415,-1.87,0.11,-0.07,85,0.80,
449,7.48333,0.7942,-21.5,133.51,516.97,1.74395,-1.94,-0.01,-0.48,96,0.78,
450,7.50000,0.8750,-22.9,133.45,516.67,1.74329,-2.05,-0.06,-0.30,88,0.75,
451,7.51667,0.8411,-21.4,133.45,516.29,1.74363,-2.14,-0.00,-0.38,81,0.85,
452,7.53333,0.8760,-21.5,133.50,516.11,1.74472,-2.25,0.05,-0.19,81,0.82,
453,7.55000,0.8730,-16.0,133.60,515.59,1.74346,-2.32,0.11,-0.52,78,0.86,
454,7.56667,0.8894,-14.4,133.52,515.24,1.74413,-2.45,-0.08,-0.35,88,0.88,
455,7.58333,0.9715,-14.1,133.68,514.95,1.74382,-2.58,0.16,-0.29,80,0.78,
456,7.60000,1.0239,-13.4,133.65,514.35,1.74466,-2.61,-0.03,-0.60,82,0.80,
457,7.61667,0.9852,-13.6,133.65,513.78,1.74394,-2.71,-0.00,-0.57,87,0.84,
458,7.63333,0.9676,-13.8,133.77,513.45,1.74318,-2.83,0.12,-0.33,89,0.82,
459,7.65000,0.9371,-13.5,133.70,513.00,1.74488,-2.92,-0.07,-0.45,88,0.84,
460,7.66667,0.9044,-14.9,133.75,512.68,1.74453,-3.01,0.05,-0.33,98,0.86,
461,7.68333,0.8970,-15.7,133.77,512.48,1.74558,-3.16,0.02,-0.20,80,0.91,
462,7.70000,0.9239,-16.5,133.74,511.98,1.74613,-3.20,-0.03,-0.50,92,0.80,
463,7.71667,0.8365,-21.2,133.72,511.18,1.74465,-3.21,-0.02,-0.80,93,0.95,
464,7.73333,0.8336,-25.4,133.84,510.99,1.74369,-3.36,0.12,-0.19,95,0.87,
465,7.75000,0.7671,-20.2,134.01,510.78,1.74470,-3.50,0.17,-0.20,91,0.75,
466,7.76667,0.7435,-20.8,133.92,510.29,1.74398,-3.51,-0.09,-0.49,97,0.87,
467,7.78333,0.7188,-21.7,133.94,510.02,1.74440,-3.62,0.01,-0.28,96,0.89,
468,7.80000,0.7545,-23.1,134.13,509.78,1.74299,-3.71,0.20,-0.24,90,0.76,
469,7.81667,0.6397,-20.4,133.96,509.73,1.74544,-3.79,-0.17,-0.05,82,0.91,
470,7.83333,0.6518,-21.5,133.92,509.27,1.74430,-3.86,-0.03,-0.45,89,0.87,
471,7.85000,0.6012,-20.3,133.92,509.15,1.74531,-3.95,-0.01,-0.12,79,0.87,
472,7.86667,0.6019,-22.0,133.94,509.19,1.74594,-4.08,0.02,0.04,81,0.82,
473,7.88333,0.5204,-23.3,134.06,508.54,1.74451,-4.06,0.13,-0.65,85,0.92,
474,7.90000,0.5726,-24.9,134.05,508.37,1.74384,-4.11,-0.01,-0.17,80,0.91,
475,7.91667,0.4978,-22.4,134.09,508.46,1.74476,-4.22,0.04,0.09,87,0.84,
476,7.93333,0.4516,-23.8,134.11,508.31,1.74518,-4.29,0.02,-0.15,83,0.87,
477,7.95000,0.4175,-24.8,134.12,508.05,1.74459,-4.32,0.01,-0.26,87,0.83,
478,7.96667,0.4079,-28.2,134.19,508.04,1.74512,-4.42,0.07,-0.02,87,0.86,
479,7.98333,0.4219,-24.4,134.21,507.85,1.74585,-4.44,0.01,-0.19,97,0.83,
480,8.00000,1.1314,-23.2,134.18,507.65,1.74444,-4.51,-0.03,-0.20,88,0.88,
481,8.01667,0.2755,-16.3,134.16,507.51,1.74449,-4.56,-0.02,-0.14,82,0.86,
482,8.03333,0.3162,-11.8,134.31,507.84,1.74565,-4.69,0.15,0.33,90,0.86,
483,8.05000,0.2687,-15.8,134.35,507.59,1.74542,-4.70,0.04,-0.25,91,0.82,
484,8.06667,0.2298,-15.8,134.22,507.50,1.74510,-4.72,-0.13,-0.09,91,0.88,
485,8.08333,0.2161,-20.9,134.30,507.55,1.74424,-4.79,0.08,0.05,91,0.91,
486,8.10000,0.2589,-21.5,134.31,507.54,1.74431,-4.82,0.02,-0.01,90,0.84,
487,8.11667,0.1510,-23.3,134.43,507.73,1.74467,-4.90,0.12,0.20,97,0.77,
488,8.13333,0.2171,-22.2,134.37,507.80,1.74473,-4.94,-0.06,0.07,94,0.82,
489,8.15000,0.1527,-19.3,134.45,507.73,1.74413,-4.96,0.08,-0.07,91,0.82,
490,8.16667,0.1125,-16.4,134.47,507.72,1.74320,-5.00,0.02,-0.01,85,0.80,
491,8.18333,0.1317,-16.5,134.53,507.99,1.74428,-5.03,0.06,0.27,90,0.81,
492,8.20000,0.1527,-18.7,134.56,507.97,1.74270,-5.07,0.03,-0.02,84,0.86,
493,8.21667,0.1418,-22.6,134.51,508.24,1.74422,-5.14,-0.05,0.27,87,0.83,
494,8.23333,0.2179,-20.9,134.46,508.68,1.74535,-5.18,-0.05,0.44,86,0.85,
495,8.25000,0.1552,-21.3,134.52,508.51,1.74310,-5.17,0.07,-0.17,80,0.74,
496,8.26667,0.1905,-17.9,134.28,508.84,1.74510,-5.19,-0.24,0.33,83,0.77,
497,8.28333,0.2781,-21.9,134.49,509.07,1.74452,-5.24,0.21,0.23,91,0.79,
498,8.30000,0.2963,-25.0,134.56,509.18,1.74395,-5.28,0.07,0.10,90,0.81,
499,8.31667,0.3298,-23.1,134.40,509.49,1.74569,-5.27,-0.16,0.31,85,0.83,
500,8.33333,0.4010,-17.0,134.59,509.70,1.74324,-5.34,0.19,0.21,85,0.89,
501,8.35000,0.3225,-11.1,134.33,509.88,1.74534,-5.30,-0.26,0.18,89,0.90,
502,8.36667,0.3992,-13.6,134.42,510.16,1.74520,-5.33,0.09,0.28,97,0.86,
503,8.38333,0.4617,-13.5,134.48,510.57,1.74515,-5.36,0.06,0.42,94,0.87,
504,8.40000,0.4718,-14.1,134.44,511.10,1.74546,-5.41,-0.04,0.52,91,0.84,
505,8.41667,0.4678,-15.2,134.75,511.01,1.74274,-5.34,0.31,-0.08,87,0.93,
506,8.43333,0.5400,-15.1,134.55,511.67,1.74492,-5.41,-0.20,0.65,91,0.83,
507,8.45000,0.5129,-16.3,134.55,511.95,1.74420,-5.41,-0.01,0.28,91,0.94,
508,8.46667,0.5694,-17.1,134.59,512.56,1.74485,-5.46,0.04,0.62,90,0.91,
509,8.48333,0.5494,-14.0,134.70,512.74,1.74353,-5.42,0.11,0.18,96,0.91,
510,8.50000,0.7048,-14.5,134.60,513.34,1.74422,-5.44,-0.10,0.59,86,0.94,
511,8.51667,0.6654,-15.2,134.64,513.68,1.74222,-5.44,0.04,0.34,89,0.92,
512,8.53333,0.6828,-15.5,134.67,514.23,1.74304,-5.48,0.03,0.55,81,0.88,
513,8.55000,0.6402,-15.0,134.65,514.51,1.74269,-5.45,-0.02,0.28,89,0.89,
514,8.56667,0.6093,-15.5,134.59,515.17,1.74495,-5.49,-0.06,0.66,89,0.89,
515,8.58333,0.5897,-17.0,134.58,515.54,1.74314,-5.44,-0.01,0.37,74,0.83,
516,8.60000,0.6422,-19.7,134.44,516.11,1.74571,-5.46,-0.14,0.57,83,0.83,
517,8.61667,0.6092,-20.9,134.54,516.41,1.74471,-5.44,0.10,0.31,85,0.88,
518,8.63333,0.5555,-22.3,134.59,516.64,1.74394,-5.44,0.05,0.22,95,0.89,
519,8.65000,0.4892,-23.7,134.68,516.90,1.74341,-5.41,0.08,0.26,89,0.88,
520,8.66667,0.5733,-23.4,134.53,517.13,1.74412,-5.33,-0.14,0.22,88,0.84,
521,8.68333,0.4935,-22.9,134.63,517.55,1.74345,-5.37,0.09,0.42,100,0.86,
522,8.70000,0.4918,-22.7,134.61,517.77,1.74289,-5.33,-0.02,0.22,92,0.86,
523,8.71667,0.4718,-19.0,134.44,518.30,1.74560,-5.34,-0.16,0.53,98,0.91,
524,8.73333,0.5005,-18.2,134.64,518.51,1.74455,-5.32,0.20,0.21,102,0.89,
525,8.75000,0.4124,-23.1,134.52,518.75,1.74451,-5.32,-0.12,0.24,93,0.89,
526,8.76667,0.4032,-23.5,134.53,518.84,1.74378,-5.26,0.01,0.09,94,0.86,
527,8.78333,0.4323,-21.1,134.46,519.30,1.74521,-5.26,-0.07,0.46,92,0.81,
528,8.80000,0.4294,-21.3,134.36,519.51,1.74553,-5.24,-0.10,0.21,87,0.88,
529,8.81667,0.3358,-16.9,134.24,519.73,1.74618,-5.21,-0.12,0.22,87,0.92,
530,8.83333,0.3984,-12.5,134.56,519.60,1.74398,-5.13,0.32,-0.12,103,0.84,
531,8.85000,0.3318,-10.7,134.58,519.69,1.74433,-5.08,0.02,0.08,91,0.83,
532,8.86667,0.3057,-10.4,134.44,519.74,1.74423,-5.04,-0.14,0.06,90,0.85,
533,8.88333,0.3102,-11.4,134.64,520.28,1.74408,-5.07,0.20,0.53,86,0.77,
534,8.90000,0.3419,-13.6,134.45,520.19,1.74508,-5.00,-0.19,-0.08,94,0.81,
535,8.91667,0.2613,-16.4,134.62,520.12,1.74365,-4.94,0.17,-0.08,95,0.82,
536,8.93333,0.3105,-20.2,134.53,520.18,1.74323,-4.90,-0.09,0.06,91,0.81,
537,8.95000,0.2649,-22.8,134.31,519.90,1.74470,-4.77,-0.22,-0.28,75,0.90,
538,8.96667,0.2315,-24.8,134.27,520.31,1.74463,-4.81,-0.04,0.41,89,0.90,
539,8.98333,0.2427,-23.5,134.46,520.70,1.74480,-4.83,0.19,0.39,75,0.86,
540,9.00000,0.2780,-18.4,134.24,520.25,1.74523,-4.71,-0.22,-0.45,86,0.84,
541,9.01667,0.2126,-20.6,134.34,520.36,1.74501,-4.70,0.11,0.12,87,0.78,
542,9.03333,0.2754,-22.4,134.16,520.13,1.74419,-4.56,-0.18,-0.24,89,0.79,
543,9.05000,0.2295,-24.9,134.32,519.91,1.74458,-4.46,0.16,-0.22,72,0.72,
544,9.06667,0.2092,-18.8,134.25,519.90,1.74379,-4.45,-0.07,-0.00,96,0.86,
545,9.08333,0.2203,-21.5,134.29,519.91,1.74346,-4.41,0.04,0.01,96,0.82,
546,9.10000,0.2673,-17.5,134.18,519.99,1.74441,-4.38,-0.11,0.07,91,0.76,
547,9.11667,0.2234,-17.1,134.38,519.88,1.74310,-4.36,0.20,-0.10,91,0.77,
548,9.13333,0.2737,-18.9,134.23,519.58,1.74356,-4.25,-0.15,-0.30,93,0.76,
549,9.15000,0.2389,-18.7,134.09,519.35,1.74352,-4.17,-0.13,-0.24,91,0.77,
550,9.16667,0.2454,-18.9,134.09,519.14,1.74433,-4.08,-0.00,-0.20,99,0.84,
551,9.18333,0.2460,-20.1,133.99,519.17,1.74470,-4.03,-0.10,0.02,98,0.75,
552,9.20000,0.2999,-17.2,133.88,519.02,1.74586,-3.95,-0.11,-0.14,91,0.80,
553,9.21667,0.2547,-15.4,134.06,518.38,1.74285,-3.84,0.17,-0.65,89,0.76,
554,9.23333,0.3062,-16.0,134.05,518.25,1.74351,-3.77,-0.01,-0.13,82,0.78,
555,9.25000,0.2942,-15.1,134.00,518.04,1.74420,-3.69,-0.05,-0.21,81,0.82,
556,9.26667,0.2813,-16.7,133.99,517.76,1.74412,-3.62,-0.01,-0.28,82,0.74,
557,9.28333,0.2925,-18.3,133.98,517.43,1.74415,-3.53,-0.00,-0.33,91,0.75,
558,9.30000,0.3593,-19.6,133.95,517.15,1.74432,-3.45,-0.04,-0.28,96,0.75,
559,9.31667,0.3309,-21.7,133.91,516.76,1.74440,-3.38,-0.03,-0.39,88,0.77,
560,9.33333,0.3698,-22.7,133.82,516.57,1.74481,-3.32,-0.10,-0.19,87,0.79,
561,9.35000,0.3598,-23.8,133.79,516.04,1.74355,-3.18,-0.03,-0.53,78,0.79,
562,9.36667,0.3575,-23.2,133.90,515.78,1.74363,-3.14,0.12,-0.26,84,0.84,
563,9.38333,0.3788,-23.7,133.74,515.36,1.74429,-3.04,-0.17,-0.42,88,0.86,
564,9.40000,0.4572,-23.0,133.84,514.83,1.74416,-2.91,0.10,-0.53,91,0.82,
565,9.41667,0.4180,-19.7,133.72,514.71,1.74559,-2.86,-0.12,-0.12,82,0.76,
566,9.43333,0.4483,-21.7,133.66,514.14,1.74524,-2.74,-0.06,-0.57,87,0.75,
567,9.45000,0.4340,-21.9,133.76,513.61,1.74414,-2.63,0.10,-0.52,82,0.77,
568,9.46667,0.3906,-21.4,133.62,513.16,1.74503,-2.54,-0.14,-0.45,79,0.80,
569,9.48333,0.3943,-23.9,133.52,512.67,1.74480,-2.44,-0.10,-0.49,87,0.73,
570,9.50000,0.4296,-22.9,133.71,512.40,1.74343,-2.37,0.19,-0.27,81,0.71,
571,9.51667,0.5961,-22.7,133.63,511.91,1.74406,-2.27,-0.08,-0.49,81,0.68,
572,9.53333,0.6026,-23.9,133.44,511.44,1.74460,-2.13,-0.18,-0.47,84,0.72,
573,9.55000,1.1016,-22.8,133.37,511.28,1.74498,-2.11,-0.08,-0.16,88,0.70,
574,9.56667,0.7602,-24.3,133.52,510.77,1.74337,-1.97,0.16,-0.51,81,0.76,
575,9.58333,0.7950,-23.3,133.51,510.42,1.74307,-1.86,-0.01,-0.35,95,0.73,
576,9.60000,0.8175,-23.3,133.40,510.14,1.74321,-1.83,-0.11,-0.28,87,0.80,
577,9.61667,0.5016,-23.6,133.26,509.70,1.74445,-1.71,-0.14,-0.44,90,0.75,
578,9.63333,0.5834,-24.3,133.43,509.54,1.74325,-1.63,0.17,-0.16,92,0.68,
579,9.65000,0.4943,-24.9,133.30,509.41,1.74382,-1.56,-0.13,-0.13,87,0.80,
580,9.66667,0.3650,-26.0,133.19,509.25,1.74450,-1.50,-0.11,-0.16,97,0.76,
581,9.68333,0.3807,-23.8,133.21,508.97,1.74484,-1.39,0.02,-0.28,94,0.81,
582,9.70000,0.3697,-25.9,133.12,508.74,1.74451,-1.34,-0.09,-0.23,89,0.80,
583,9.71667,0.2669,-28.0,133.16,508.50,1.74387,-1.27,0.05,-0.25,83,0.66,
584,9.73333,0.2489,-59.5,133.32,508.50,1.74444,-1.21,0.15,0.01,85,0.78,
585,9.75000,0.1526,-69.9,133.21,508.46,1.74474,-1.19,-0.11,-0.05,80,0.78,
586,9.76667,24.7182,-82.4,,,,,,,,,
587,9.78333,0.0032,-96.1,,,,,,,,,
588,9.80000,0.0058,-120.0,,,,,,,,,
589,9.81667,0.0039,-120.0,,,,,,,,,
590,9.83333,0.0034,-120.0,,,,,,,,,
591,9.85000,0.0049,-120.0,,,,,,,,,
```

</details>

<details>
<summary>B · Opener — gray insert, stem and two edge accents</summary>

The gray registration point is (330,650) at frame 1. Stem is mean green level near the center of the shaft, 0–255. L and R give visible rectangles (x,y,w,h) for upper-left and lower-right strokes, thresholded below 170 and 175 in the green channel. Their rectangles change as the frame clips each stroke.

```csv
f,gray_x,gray_y,gray_scale,gray_deg,stem_G,Lx,Ly,Lw,Lh,Rx,Ry,Rw,Rh
0,,,,,251,,,,,,,,
1,330.00,650.00,1.0000,0.00,249,,,,,,,,
2,329.98,649.91,0.9992,0.10,246,,,,,,,,
3,329.97,649.83,0.9986,0.19,243,,,,,,,,
4,329.96,649.79,0.9987,0.25,241,,,,,,,,
5,329.96,649.73,0.9986,0.31,238,,,,,,,,
6,329.95,649.68,0.9986,0.37,235,,,,,,,,
7,329.95,649.62,0.9986,0.43,231,,,,,,,,
8,329.94,649.57,0.9985,0.49,229,,,,,,,,
9,329.94,649.52,0.9986,0.56,225,,,,,,,,
10,329.93,649.46,0.9985,0.63,222,,,,,,,,
11,329.93,649.41,0.9985,0.70,219,,,,,,,,
12,329.92,649.35,0.9986,0.77,215,,,,,,,,
13,329.92,649.32,0.9985,0.82,213,,,,,,,,
14,329.91,649.28,0.9983,0.88,211,,,,,717,1097,3,4
15,329.90,649.24,0.9982,0.93,208,,,,,712,1096,8,10
16,329.90,649.21,0.9981,0.98,205,0,304,6,6,707,1096,13,15
17,329.89,649.17,0.9980,1.04,202,0,304,10,12,703,1096,17,20
18,329.88,649.15,0.9981,1.08,200,0,304,14,17,699,1096,21,24
19,329.88,649.12,0.9980,1.13,197,0,304,18,21,694,1095,26,28
20,329.88,649.10,0.9980,1.17,195,0,304,21,26,691,1095,29,29
21,329.87,649.08,0.9980,1.21,192,0,303,25,28,688,1095,32,29
22,329.87,649.08,0.9984,1.24,189,0,303,29,28,684,1094,36,29
23,329.87,649.07,0.9989,1.27,187,0,303,32,28,681,1094,39,29
24,329.89,649.01,0.9986,1.36,184,0,303,34,28,678,1090,42,33
25,329.87,649.06,0.9991,1.35,180,0,303,37,28,675,1086,45,37
26,329.86,649.05,0.9990,1.39,178,0,303,40,29,673,1085,47,38
27,329.85,649.05,0.9989,1.43,174,0,303,43,29,671,1084,49,38
28,329.85,649.04,0.9988,1.46,171,0,302,45,30,668,1084,52,38
29,329.85,649.04,0.9986,1.51,168,0,300,47,32,666,1084,54,38
30,329.84,649.03,0.9985,1.55,165,0,300,49,32,664,1084,56,38
31,329.84,649.06,0.9987,1.58,165,0,300,51,32,662,1083,58,39
32,329.84,649.06,0.9986,1.61,165,0,300,53,32,660,1083,60,39
33,329.84,649.07,0.9985,1.63,165,0,300,55,32,658,1083,62,38
34,329.83,649.09,0.9986,1.65,165,0,300,57,32,657,1083,63,38
35,329.83,649.10,0.9987,1.68,165,0,300,58,32,655,1083,65,38
36,329.89,649.05,0.9985,1.75,165,0,301,60,31,653,1083,67,38
37,329.90,649.07,0.9987,1.79,165,0,301,61,32,652,1082,68,39
38,329.90,649.09,0.9986,1.81,165,0,301,62,32,651,1082,69,38
39,329.80,649.16,0.9964,1.87,165,0,301,64,32,649,1082,71,38
40,329.80,649.19,0.9964,1.90,165,0,301,65,32,648,1082,72,38
41,329.80,649.21,0.9963,1.92,165,0,301,66,32,647,1082,73,38
42,329.80,649.23,0.9963,1.95,164,0,301,67,32,646,1082,74,38
43,329.79,649.30,0.9962,1.95,164,0,301,68,32,645,1081,75,39
44,329.79,649.35,0.9959,1.97,165,0,301,69,33,644,1081,76,38
45,329.79,649.40,0.9959,1.98,165,0,301,70,34,643,1081,77,38
46,329.79,649.45,0.9960,1.99,165,0,302,71,34,642,1081,78,38
47,329.79,649.50,0.9960,1.99,165,0,302,72,33,641,1081,79,38
48,329.79,649.54,0.9961,2.00,165,0,302,72,34,640,1081,80,38
49,329.79,649.61,0.9960,2.01,165,0,302,73,34,640,1080,80,38
50,329.79,649.68,0.9958,2.01,165,0,302,74,35,639,1080,81,38
51,329.78,649.75,0.9959,2.01,165,0,302,74,35,638,1080,82,38
52,329.85,649.82,0.9969,1.97,165,0,302,75,35,638,1080,82,38
53,329.77,649.89,0.9960,2.03,165,0,302,76,35,637,1080,83,38
54,329.78,649.95,0.9963,2.03,165,0,303,76,34,636,1079,84,39
55,329.78,650.02,0.9967,2.02,165,0,303,77,34,636,1079,84,38
56,329.86,650.10,0.9970,1.97,165,0,303,77,34,635,1079,85,38
57,329.84,650.15,0.9977,1.99,165,0,303,78,35,635,1079,85,38
58,329.83,650.21,0.9978,2.01,165,0,303,78,34,634,1079,86,38
59,329.83,650.29,0.9981,2.01,165,0,303,79,35,634,1079,86,37
60,329.82,650.36,0.9982,2.01,165,0,303,79,35,633,1078,87,38
61,329.73,650.43,0.9959,2.11,165,0,303,80,35,633,1078,87,38
62,329.85,650.48,0.9974,1.96,165,0,304,80,34,632,1078,88,38
63,329.83,650.51,0.9979,1.98,165,0,304,81,34,632,1078,88,38
64,329.83,650.56,0.9978,1.97,165,0,304,81,34,632,1078,88,38
65,329.84,650.62,0.9977,1.96,165,0,304,82,34,631,1078,89,37
66,329.84,650.67,0.9976,1.96,165,0,304,82,35,631,1077,89,38
67,329.84,650.70,0.9977,1.95,165,0,304,82,35,631,1077,89,38
68,329.85,650.74,0.9977,1.92,165,0,304,83,35,630,1077,90,38
69,329.81,650.79,0.9978,1.94,165,0,304,83,35,630,1077,90,38
70,329.82,650.82,0.9979,1.92,165,0,304,83,35,629,1077,91,38
71,329.82,650.86,0.9979,1.90,165,0,304,83,35,629,1077,91,37
72,329.82,650.90,0.9980,1.89,165,0,305,84,34,629,1076,91,38
73,329.83,650.91,0.9982,1.86,165,0,305,84,34,628,1076,92,38
74,329.84,650.93,0.9982,1.82,165,0,305,84,35,628,1076,92,38
75,329.84,650.95,0.9982,1.80,165,0,305,85,35,628,1076,92,38
76,329.84,650.97,0.9982,1.77,165,0,305,85,35,628,1076,92,38
77,329.86,650.98,0.9983,1.74,165,0,305,85,35,627,1076,93,37
78,329.85,651.01,0.9982,1.72,165,0,305,86,35,627,1075,93,38
79,329.85,651.01,0.9983,1.69,165,0,305,86,35,627,1075,93,38
80,329.85,651.02,0.9982,1.65,165,0,305,86,35,627,1075,93,38
81,329.85,651.03,0.9982,1.63,165,0,305,86,35,627,1075,93,38
82,329.86,651.04,0.9985,1.60,165,0,306,86,35,627,1075,93,38
83,329.86,651.05,0.9984,1.58,165,0,306,86,35,627,1074,93,38
84,329.86,651.06,0.9986,1.56,165,0,306,86,35,627,1074,93,38
85,329.87,651.05,0.9987,1.54,165,0,306,86,35,627,1074,93,38
86,329.84,651.04,0.9986,1.46,165,0,306,86,35,627,1074,93,38
87,329.85,651.03,0.9984,1.43,165,0,306,86,35,627,1074,93,38
88,329.86,651.01,0.9984,1.40,165,0,306,86,35,627,1074,93,38
89,329.86,651.00,0.9984,1.37,165,0,306,86,35,626,1073,94,38
90,329.86,650.98,0.9985,1.33,165,0,307,86,35,626,1073,94,38
91,329.87,650.95,0.9986,1.26,165,0,307,86,35,626,1073,94,38
92,329.87,650.91,0.9985,1.20,165,0,307,86,35,626,1073,94,38
93,329.88,650.88,0.9984,1.15,165,0,307,86,35,626,1073,94,38
94,329.88,650.85,0.9984,1.10,164,0,307,86,35,626,1073,94,38
95,329.88,650.82,0.9984,1.05,163,0,307,86,35,626,1072,94,39
96,329.89,650.79,0.9984,1.00,156,0,307,86,35,626,1072,94,38
97,329.89,650.75,0.9985,0.94,151,0,307,86,35,626,1072,94,38
98,329.89,650.71,0.9985,0.89,143,0,307,86,35,626,1072,94,38
99,329.90,650.66,0.9988,0.83,131,0,307,86,36,626,1072,94,38
100,329.90,650.62,0.9987,0.78,130,0,308,86,35,626,1072,94,38
101,329.90,650.58,0.9988,0.73,135,0,308,86,35,627,1071,93,39
102,329.90,650.52,0.9989,0.67,139,0,308,86,35,627,1071,93,38
103,329.91,650.47,0.9989,0.58,142,0,308,86,35,627,1071,93,38
104,329.92,650.40,0.9989,0.49,145,0,308,86,35,627,1071,93,38
105,329.92,650.35,0.9989,0.41,151,0,308,86,35,627,1071,93,38
106,329.93,650.29,0.9989,0.34,163,0,308,85,35,627,1070,93,39
107,329.93,650.23,0.9989,0.26,164,0,308,85,36,628,1070,92,39
108,329.94,650.17,0.9990,0.18,164,0,308,85,36,628,1070,92,38
109,329.94,650.10,0.9990,0.11,164,0,308,85,36,628,1070,92,38
110,329.95,650.02,0.9990,0.04,164,0,309,84,35,629,1070,91,38
111,329.95,649.95,0.9989,-0.02,164,0,309,84,35,629,1070,91,38
112,329.96,649.87,0.9992,-0.12,164,0,309,83,35,629,1069,91,39
113,329.97,649.79,0.9993,-0.19,164,0,309,83,35,630,1069,90,39
114,329.97,649.72,0.9996,-0.26,164,0,309,83,35,630,1069,90,38
115,329.97,649.67,0.9995,-0.32,164,0,309,82,36,631,1069,89,38
116,329.97,649.62,0.9996,-0.38,164,0,309,82,36,631,1069,89,38
117,329.97,649.57,0.9996,-0.46,164,0,309,81,36,632,1069,88,38
118,329.97,649.52,0.9998,-0.53,164,0,309,80,36,632,1068,88,39
119,329.96,649.47,1.0000,-0.60,164,0,310,80,35,633,1068,87,39
120,329.99,649.40,0.9996,-0.58,163,0,310,79,35,634,1068,86,39
121,329.99,649.36,0.9997,-0.63,163,0,310,78,35,635,1068,85,39
122,330.00,649.31,0.9997,-0.69,165,0,310,77,35,636,1068,84,38
123,330.02,649.26,0.9999,-0.77,170,0,310,76,36,637,1067,83,39
124,330.04,649.21,0.9999,-0.83,172,0,310,75,36,638,1067,82,39
125,330.04,649.17,1.0000,-0.88,174,0,310,74,36,639,1067,81,39
126,330.05,649.12,1.0001,-0.93,175,0,310,72,36,641,1067,79,39
127,330.05,649.10,1.0000,-0.98,179,0,310,71,36,642,1066,78,39
128,330.04,649.07,1.0000,-1.02,181,0,310,69,36,643,1066,77,39
129,330.04,649.05,1.0002,-1.07,184,0,310,67,34,645,1066,75,39
130,330.03,649.02,1.0003,-1.11,186,0,310,65,32,647,1066,73,39
131,330.04,649.03,1.0004,-1.14,190,0,310,63,31,649,1066,71,38
132,330.04,649.02,1.0004,-1.17,194,0,310,61,31,652,1066,68,37
133,330.05,649.00,1.0001,-1.25,196,0,310,58,31,655,1065,65,37
134,330.03,649.01,1.0009,-1.27,202,0,311,56,30,657,1065,63,37
135,330.06,648.99,1.0008,-1.36,202,0,310,52,31,660,1065,60,37
136,330.05,648.99,1.0008,-1.37,205,0,311,49,31,664,1065,56,37
137,330.06,648.99,1.0010,-1.39,208,0,311,45,31,668,1065,52,37
138,330.05,649.01,1.0012,-1.42,211,0,311,41,31,672,1065,48,37
139,330.05,649.02,1.0012,-1.45,215,0,311,37,31,676,1067,44,34
140,330.04,649.02,1.0017,-1.51,218,0,311,32,31,681,1069,39,32
141,330.09,648.99,1.0005,-1.50,221,0,310,26,32,687,1069,33,32
142,330.08,648.99,1.0004,-1.53,225,0,311,20,29,693,1069,27,32
143,330.08,649.00,1.0004,-1.55,228,0,311,13,19,700,1069,20,27
144,330.08,649.02,1.0006,-1.58,230,0,311,5,8,708,1068,12,17
145,330.09,649.03,1.0006,-1.61,234,,,,,717,1068,3,5
146,330.09,649.05,1.0007,-1.63,236,,,,,,,,
147,330.09,649.06,1.0007,-1.67,238,,,,,,,,
148,330.09,649.07,1.0006,-1.71,242,,,,,,,,
149,330.04,649.14,1.0019,-1.76,244,,,,,,,,
150,330.07,649.17,1.0013,-1.81,246,,,,,,,,
151,330.12,649.13,1.0003,-1.76,251,,,,,,,,
```

</details>

<details>
<summary>C · All 592 frames — per-word contrast and lift offsets</summary>

Values are effective ink contrast in percent. A high-pass green-channel template of each settled word was aligned and projected onto each frame. Reference frames are 124, 335 and 548. Contrast is rounded and clipped to 0–100. Unrounded values below 3% are treated as noise. Small changes near 120, 240 and 480 may reflect encoding. Offset columns are positive pixels below resting y. The last column corresponds to the final effort label.

```csv
f,our,title,operates,in,two,distinct,modes,dy_operates,dy_in,dy_two,dy_distinct,Fast,Automatic,Unconscious,Slow,Conscious,Effort
0,99,0,0,0,0,0,0,,,,,0,0,0,0,0,0
1,99,4,0,0,0,0,0,,,,,0,0,0,0,0,0
2,99,7,0,0,0,0,0,,,,,0,0,0,0,0,0
3,99,11,0,0,0,0,0,,,,,0,0,0,0,0,0
4,99,15,0,0,0,0,0,,,,,0,0,0,0,0,0
5,99,18,0,0,0,0,0,,,,,0,0,0,0,0,0
6,99,22,0,0,0,0,0,,,,,0,0,0,0,0,0
7,99,25,0,0,0,0,0,,,,,0,0,0,0,0,0
8,100,29,0,0,0,0,0,,,,,0,0,0,0,0,0
9,100,32,0,0,0,0,0,,,,,0,0,0,0,0,0
10,100,35,0,0,0,0,0,,,,,0,0,0,0,0,0
11,100,39,0,0,0,0,0,,,,,0,0,0,0,0,0
12,100,42,0,0,0,0,0,,,,,0,0,0,0,0,0
13,100,45,0,0,0,0,0,,,,,0,0,0,0,0,0
14,100,48,0,0,0,0,0,,,,,0,0,0,0,0,0
15,100,51,0,0,0,0,0,,,,,0,0,0,0,0,0
16,100,53,0,0,0,0,0,,,,,0,0,0,0,0,0
17,100,56,0,0,0,0,0,,,,,0,0,0,0,0,0
18,100,59,0,0,0,0,0,,,,,0,0,0,0,0,0
19,100,62,0,0,0,0,0,,,,,0,0,0,0,0,0
20,100,64,0,0,0,0,0,,,,,0,0,0,0,0,0
21,100,66,0,0,0,0,0,,,,,0,0,0,0,0,0
22,100,68,0,0,0,0,0,,,,,0,0,0,0,0,0
23,100,71,0,0,0,0,0,,,,,0,0,0,0,0,0
24,100,73,0,0,0,0,0,,,,,0,0,0,0,0,0
25,100,75,0,0,0,0,0,,,,,0,0,0,0,0,0
26,100,77,0,0,0,0,0,,,,,0,0,0,0,0,0
27,100,78,0,0,0,0,0,,,,,0,0,0,0,0,0
28,100,80,0,0,0,0,0,,,,,0,0,0,0,0,0
29,100,82,0,0,0,0,0,,,,,0,0,0,0,0,0
30,100,84,0,0,0,0,0,,,,,0,0,0,0,0,0
31,100,85,0,0,0,0,0,,,,,0,0,0,0,0,0
32,100,87,0,0,0,0,0,,,,,0,0,0,0,0,0
33,100,88,0,0,0,0,0,,,,,0,0,0,0,0,0
34,100,89,0,0,0,0,0,,,,,0,0,0,0,0,0
35,100,90,0,0,0,0,0,,,,,0,0,0,0,0,0
36,100,92,0,0,0,0,0,,,,,0,0,0,0,0,0
37,100,94,0,0,0,0,0,,,,,0,0,0,0,0,0
38,100,94,0,0,0,0,0,,,,,0,0,0,0,0,0
39,100,94,0,0,0,0,0,,,,,0,0,0,0,0,0
40,100,95,0,0,0,0,0,,,,,0,0,0,0,0,0
41,100,96,0,0,0,0,0,,,,,0,0,0,0,0,0
42,100,97,0,0,0,0,0,,,,,0,0,0,0,0,0
43,100,97,0,0,0,0,0,,,,,0,0,0,0,0,0
44,100,97,5,0,0,0,0,54,,,,0,0,0,0,0,0
45,100,97,12,0,0,0,0,49,,,,0,0,0,0,0,0
46,100,97,19,0,0,0,0,45,,,,0,0,0,0,0,0
47,100,97,27,0,0,0,0,41,,,,0,0,0,0,0,0
48,100,97,35,0,0,0,0,37,,,,0,0,0,0,0,0
49,100,97,40,0,0,0,0,33,,,,0,0,0,0,0,0
50,100,97,50,0,0,0,0,30,,,,0,0,0,0,0,0
51,100,97,49,0,0,0,0,27,,,,0,0,0,0,0,0
52,100,97,54,0,0,0,0,23,,,,0,0,0,0,0,0
53,100,97,65,0,0,0,0,21,,,,0,0,0,0,0,0
54,100,97,68,0,0,0,0,18,,,,0,0,0,0,0,0
55,100,97,70,0,0,0,0,15,,,,0,0,0,0,0,0
56,100,98,77,0,0,0,0,13,,,,0,0,0,0,0,0
57,100,98,78,0,0,0,0,11,,,,0,0,0,0,0,0
58,100,98,85,0,0,0,0,9,,,,0,0,0,0,0,0
59,100,98,86,0,0,0,0,7,,,,0,0,0,0,0,0
60,100,98,86,0,0,0,0,6,,,,0,0,0,0,0,0
61,100,98,91,0,0,0,0,4,,,,0,0,0,0,0,0
62,100,98,94,0,0,0,0,3,,,,0,0,0,0,0,0
63,100,98,94,0,0,0,0,2,,,,0,0,0,0,0,0
64,100,98,97,0,0,0,0,1,,,,0,0,0,0,0,0
65,100,98,96,9,0,0,0,1,52,,,0,0,0,0,0,0
66,100,98,97,17,0,0,0,0,47,,,0,0,0,0,0,0
67,100,98,99,24,0,0,0,0,43,,,0,0,0,0,0,0
68,100,98,99,36,0,0,0,0,39,,,0,0,0,0,0,0
69,100,98,99,36,0,0,0,0,36,,,0,0,0,0,0,0
70,100,98,99,43,0,0,0,0,32,,,0,0,0,0,0,0
71,100,98,99,50,0,0,0,0,29,,,0,0,0,0,0,0
72,100,98,99,56,0,0,0,0,25,,,0,0,0,0,0,0
73,100,98,99,60,0,0,0,0,22,,,0,0,0,0,0,0
74,100,98,99,67,0,0,0,0,20,,,0,0,0,0,0,0
75,100,98,99,69,0,0,0,0,17,,,0,0,0,0,0,0
76,100,98,99,72,0,0,0,0,14,,,0,0,0,0,0,0
77,100,98,99,83,0,0,0,0,12,,,0,0,0,0,0,0
78,100,98,99,83,0,0,0,0,10,,,0,0,0,0,0,0
79,100,98,99,86,0,0,0,0,8,,,0,0,0,0,0,0
80,100,98,99,88,0,0,0,0,7,,,0,0,0,0,0,0
81,100,98,99,91,6,0,0,0,5,52,,0,0,0,0,0,0
82,100,98,99,96,14,0,0,0,4,48,,0,0,0,0,0,0
83,100,98,99,95,23,0,0,0,3,44,,0,0,0,0,0,0
84,100,98,99,96,31,0,0,0,2,40,,0,0,0,0,0,0
85,100,98,99,99,36,0,0,0,1,36,,0,0,0,0,0,0
86,100,98,99,95,47,0,0,0,1,32,,0,0,0,0,0,0
87,100,98,99,98,48,0,0,0,0,29,,0,0,0,0,0,0
88,100,98,99,99,53,0,0,0,0,26,,0,0,0,0,0,0
89,100,98,99,99,61,0,0,0,0,23,,0,0,0,0,0,0
90,100,98,99,99,65,0,0,0,0,20,,0,0,0,0,0,0
91,100,98,99,99,68,0,0,0,0,17,,0,0,0,0,0,0
92,100,98,99,99,75,0,0,0,0,15,,0,0,0,0,0,0
93,100,98,99,99,74,0,0,0,0,12,,0,0,0,0,0,0
94,100,98,99,99,78,5,0,0,0,10,54,0,0,0,0,0,0
95,100,98,99,99,84,13,0,0,0,9,50,0,0,0,0,0,0
96,100,98,99,99,87,23,0,0,0,7,45,0,0,0,0,0,0
97,100,98,99,99,90,29,0,0,0,5,41,0,0,0,0,0,0
98,100,98,99,100,92,38,0,0,0,4,37,0,0,0,0,0,0
99,100,98,99,100,93,42,0,0,0,3,34,0,0,0,0,0,0
100,100,98,99,100,96,50,0,0,0,2,30,0,0,0,0,0,0
101,100,98,99,100,98,56,0,0,0,1,27,0,0,0,0,0,0
102,100,98,99,100,96,63,0,0,0,1,24,0,0,0,0,0,0
103,100,98,99,100,97,68,0,0,0,0,21,0,0,0,0,0,0
104,100,98,99,100,99,74,0,0,0,0,18,0,0,0,0,0,0
105,100,98,99,100,99,75,5,0,0,0,16,0,0,0,0,0,0
106,100,98,99,100,99,79,18,0,0,0,13,0,0,0,0,0,0
107,100,98,99,100,99,85,31,0,0,0,11,0,0,0,0,0,0
108,100,98,99,100,99,88,44,0,0,0,9,0,0,0,0,0,0
109,100,98,99,100,99,87,51,0,0,0,7,0,0,0,0,0,0
110,100,98,99,100,99,91,61,0,0,0,6,0,0,0,0,0,0
111,100,98,99,100,99,89,67,0,0,0,4,0,0,0,0,0,0
112,100,98,99,100,99,92,74,0,0,0,3,0,0,0,0,0,0
113,100,98,99,100,99,95,81,0,0,0,2,0,0,0,0,0,0
114,100,98,99,100,99,94,88,0,0,0,1,0,0,0,0,0,0
115,100,98,99,100,99,93,91,0,0,0,1,0,0,0,0,0,0
116,100,98,99,100,99,94,92,0,0,0,0,0,0,0,0,0,0
117,100,98,99,100,99,96,94,0,0,0,0,0,0,0,0,0,0
118,100,98,99,100,99,96,94,0,0,0,0,0,0,0,0,0,0
119,100,98,99,100,99,96,95,0,0,0,0,0,0,0,0,0,0
120,100,100,100,100,100,100,100,0,0,0,0,0,0,0,0,0,0
121,100,100,100,100,100,100,100,0,0,0,0,0,0,0,0,0,0
122,100,100,100,100,100,100,100,0,0,0,0,0,0,0,0,0,0
123,100,100,100,100,100,100,100,0,0,0,0,0,0,0,0,0,0
124,100,100,100,100,100,100,100,0,0,0,0,0,0,0,0,0,0
125,100,100,100,100,100,100,100,0,0,0,0,0,0,0,0,0,0
126,100,100,100,100,100,100,100,0,0,0,0,0,0,0,0,0,0
127,100,100,100,100,100,100,100,0,0,0,0,0,0,0,0,0,0
128,100,100,100,100,100,100,100,0,0,0,0,0,0,0,0,0,0
129,100,100,100,100,100,100,100,0,0,0,0,0,0,0,0,0,0
130,100,100,100,100,100,100,100,0,0,0,0,0,0,0,0,0,0
131,100,100,100,100,100,100,100,0,0,0,0,0,0,0,0,0,0
132,100,100,100,100,100,100,100,0,0,0,0,0,0,0,0,0,0
133,100,100,100,100,100,100,100,0,0,0,0,0,0,0,0,0,0
134,100,100,100,100,100,100,100,0,0,0,0,0,0,0,0,0,0
135,100,100,100,100,100,100,100,0,0,0,0,0,0,0,0,0,0
136,100,100,100,100,100,100,100,0,0,0,0,0,0,0,0,0,0
137,100,100,100,100,100,100,100,0,0,0,0,0,0,0,0,0,0
138,90,87,100,100,100,100,100,0,0,0,0,0,0,0,0,0,0
139,78,72,100,87,86,100,100,0,0,0,0,0,0,0,0,0,0
140,67,58,100,73,71,96,96,0,0,0,0,0,0,0,0,0,0
141,55,46,87,63,61,83,81,0,0,0,0,0,0,0,0,0,0
142,44,34,71,54,50,69,66,0,0,0,0,0,0,0,0,0,0
143,32,22,56,44,40,55,50,0,0,0,0,0,0,0,0,0,0
144,27,16,46,37,33,47,41,0,0,0,0,0,0,0,0,0,0
145,21,10,36,30,25,38,32,0,0,0,0,0,0,0,0,0,0
146,16,5,26,23,18,29,24,0,0,0,0,0,0,0,0,0,0
147,11,0,18,17,12,22,17,0,0,0,0,0,0,0,0,0,0
148,6,0,10,11,7,14,10,0,0,0,0,0,0,0,0,0,0
149,0,0,0,4,0,6,0,,0,,0,0,0,0,0,0,0
150,0,0,0,0,0,4,0,,,,0,0,0,0,0,0,0
151,0,0,0,0,0,0,0,,,,,0,0,0,0,0,0
152,0,0,0,0,0,0,0,,,,,0,0,0,0,0,0
153,0,0,0,0,0,0,0,,,,,0,0,0,0,0,0
154,0,0,0,0,0,0,0,,,,,0,0,0,0,0,0
155,0,0,0,0,0,0,0,,,,,0,0,0,0,0,0
156,0,0,0,0,0,0,0,,,,,0,0,0,0,0,0
157,0,0,0,0,0,0,0,,,,,0,0,0,0,0,0
158,0,0,0,0,0,0,0,,,,,0,0,0,0,0,0
159,0,0,0,0,0,0,0,,,,,0,0,0,0,0,0
160,0,0,0,0,0,0,0,,,,,0,0,0,0,0,0
161,0,0,0,0,0,0,0,,,,,0,0,0,0,0,0
162,0,0,0,0,0,0,0,,,,,0,0,0,0,0,0
163,0,0,0,0,0,0,0,,,,,0,0,0,0,0,0
164,0,0,0,0,0,0,0,,,,,0,0,0,0,0,0
165,0,0,0,0,0,0,0,,,,,0,0,0,0,0,0
166,0,0,0,0,0,0,0,,,,,0,0,0,0,0,0
167,0,0,0,0,0,0,0,,,,,0,0,0,0,0,0
168,0,0,0,0,0,0,0,,,,,0,0,0,0,0,0
169,0,0,0,0,0,0,0,,,,,0,0,0,0,0,0
170,0,0,0,0,0,0,0,,,,,0,0,0,0,0,0
171,0,0,0,0,0,0,0,,,,,0,0,0,0,0,0
172,0,0,0,0,0,0,0,,,,,0,0,0,0,0,0
173,0,0,0,0,0,0,0,,,,,0,0,0,0,0,0
174,0,0,0,0,0,0,0,,,,,0,0,0,0,0,0
175,0,0,0,0,0,0,0,,,,,0,0,0,0,0,0
176,0,0,0,0,0,0,0,,,,,0,0,0,0,0,0
177,0,0,0,0,0,0,0,,,,,0,0,0,0,0,0
178,0,0,0,0,0,0,0,,,,,0,0,0,0,0,0
179,0,0,0,0,0,0,0,,,,,0,0,0,0,0,0
180,0,0,0,0,0,0,0,,,,,0,0,0,0,0,0
181,0,0,0,0,0,0,0,,,,,0,0,0,0,0,0
182,0,0,0,0,0,0,0,,,,,0,0,0,0,0,0
183,0,0,0,0,0,0,0,,,,,0,0,0,0,0,0
184,0,0,0,0,0,0,0,,,,,0,0,0,0,0,0
185,0,0,0,0,0,0,0,,,,,0,0,0,0,0,0
186,0,0,0,0,0,0,0,,,,,0,0,0,0,0,0
187,0,0,0,0,0,0,0,,,,,0,0,0,0,0,0
188,0,0,0,0,0,0,0,,,,,0,0,0,0,0,0
189,0,0,0,0,0,0,0,,,,,0,0,0,0,0,0
190,0,0,0,0,0,0,0,,,,,0,0,0,0,0,0
191,0,0,0,0,0,0,0,,,,,0,0,0,0,0,0
192,0,0,0,0,0,0,0,,,,,0,0,0,0,0,0
193,0,0,0,0,0,0,0,,,,,0,0,0,0,0,0
194,0,0,0,0,0,0,0,,,,,0,0,0,0,0,0
195,0,0,0,0,0,0,0,,,,,0,0,0,0,0,0
196,0,0,0,0,0,0,0,,,,,0,0,0,0,0,0
197,0,0,0,0,0,0,0,,,,,0,0,0,0,0,0
198,0,0,0,0,0,0,0,,,,,0,0,0,0,0,0
199,0,0,0,0,0,0,0,,,,,0,0,0,0,0,0
200,0,0,0,0,0,0,0,,,,,0,0,0,0,0,0
201,0,0,0,0,0,0,0,,,,,0,0,0,0,0,0
202,0,0,0,0,0,0,0,,,,,0,0,0,0,0,0
203,0,0,0,0,0,0,0,,,,,0,0,0,0,0,0
204,0,0,0,0,0,0,0,,,,,0,0,0,0,0,0
205,0,0,0,0,0,0,0,,,,,0,0,0,0,0,0
206,0,0,0,0,0,0,0,,,,,0,0,0,0,0,0
207,0,0,0,0,0,0,0,,,,,0,0,0,0,0,0
208,0,0,0,0,0,0,0,,,,,0,0,0,0,0,0
209,0,0,0,0,0,0,0,,,,,0,0,0,0,0,0
210,0,0,0,0,0,0,0,,,,,5,0,0,0,0,0
211,0,0,0,0,0,0,0,,,,,7,0,0,0,0,0
212,0,0,0,0,0,0,0,,,,,11,0,0,0,0,0
213,0,0,0,0,0,0,0,,,,,15,0,0,0,0,0
214,0,0,0,0,0,0,0,,,,,19,0,0,0,0,0
215,0,0,0,0,0,0,0,,,,,23,0,0,0,0,0
216,0,0,0,0,0,0,0,,,,,27,0,0,0,0,0
217,0,0,0,0,0,0,0,,,,,31,0,0,0,0,0
218,0,0,0,0,0,0,0,,,,,34,0,0,0,0,0
219,0,0,0,0,0,0,0,,,,,37,0,0,0,0,0
220,0,0,0,0,0,0,0,,,,,41,0,0,0,0,0
221,0,0,0,0,0,0,0,,,,,44,0,0,0,0,0
222,0,0,0,0,0,0,0,,,,,47,0,0,0,0,0
223,0,0,0,0,0,0,0,,,,,50,0,0,0,0,0
224,0,0,0,0,0,0,0,,,,,53,0,0,0,0,0
225,0,0,0,0,0,0,0,,,,,56,0,0,0,0,0
226,0,0,0,0,0,0,0,,,,,58,0,0,0,0,0
227,0,0,0,0,0,0,0,,,,,61,0,0,0,0,0
228,0,0,0,0,0,0,0,,,,,63,0,0,0,0,0
229,0,0,0,0,0,0,0,,,,,66,0,0,0,0,0
230,0,0,0,0,0,0,0,,,,,68,0,0,0,0,0
231,0,0,0,0,0,0,0,,,,,70,0,0,0,0,0
232,0,0,0,0,0,0,0,,,,,72,5,0,0,0,0
233,0,0,0,0,0,0,0,,,,,74,7,0,0,0,0
234,0,0,0,0,0,0,0,,,,,76,10,0,0,0,0
235,0,0,0,0,0,0,0,,,,,78,12,0,0,0,0
236,0,0,0,0,0,0,0,,,,,78,16,0,0,0,0
237,0,0,0,0,0,0,0,,,,,79,18,0,0,0,0
238,0,0,0,0,0,0,0,,,,,80,21,0,0,0,0
239,0,0,0,0,0,0,0,,,,,81,24,0,0,0,0
240,0,0,0,0,0,0,0,,,,,91,35,0,0,0,0
241,0,0,0,0,0,0,0,,,,,92,38,0,0,0,0
242,0,0,0,0,0,0,0,,,,,92,41,0,0,0,0
243,0,0,0,0,0,0,0,,,,,93,43,0,0,0,0
244,0,0,0,0,0,0,0,,,,,94,46,0,0,0,0
245,0,0,0,0,0,0,0,,,,,94,49,0,0,0,0
246,0,0,0,0,0,0,0,,,,,95,51,0,0,0,0
247,0,0,0,0,0,0,0,,,,,96,54,0,0,0,0
248,0,0,0,0,0,0,0,,,,,96,57,0,0,0,0
249,0,0,0,0,0,0,0,,,,,97,60,0,0,0,0
250,0,0,0,0,0,0,0,,,,,98,63,0,0,0,0
251,0,0,0,0,0,0,0,,,,,99,66,0,0,0,0
252,0,0,0,0,0,0,0,,,,,100,68,0,0,0,0
253,0,0,0,0,0,0,0,,,,,100,70,0,0,0,0
254,0,0,0,0,0,0,0,,,,,100,72,0,0,0,0
255,0,0,0,0,0,0,0,,,,,100,74,0,0,0,0
256,0,0,0,0,0,0,0,,,,,100,76,0,0,0,0
257,0,0,0,0,0,0,0,,,,,100,78,0,0,0,0
258,0,0,0,0,0,0,0,,,,,100,80,0,0,0,0
259,0,0,0,0,0,0,0,,,,,100,83,0,0,0,0
260,0,0,0,0,0,0,0,,,,,100,84,0,0,0,0
261,0,0,0,0,0,0,0,,,,,100,85,0,0,0,0
262,0,0,0,0,0,0,0,,,,,100,87,0,0,0,0
263,0,0,0,0,0,0,0,,,,,100,88,0,0,0,0
264,0,0,0,0,0,0,0,,,,,100,90,0,0,0,0
265,0,0,0,0,0,0,0,,,,,100,91,0,0,0,0
266,0,0,0,0,0,0,0,,,,,100,92,0,0,0,0
267,0,0,0,0,0,0,0,,,,,100,93,0,0,0,0
268,0,0,0,0,0,0,0,,,,,100,94,0,0,0,0
269,0,0,0,0,0,0,0,,,,,100,95,0,0,0,0
270,0,0,0,0,0,0,0,,,,,100,96,0,0,0,0
271,0,0,0,0,0,0,0,,,,,100,97,0,0,0,0
272,0,0,0,0,0,0,0,,,,,100,98,0,0,0,0
273,0,0,0,0,0,0,0,,,,,100,99,0,0,0,0
274,0,0,0,0,0,0,0,,,,,100,99,0,0,0,0
275,0,0,0,0,0,0,0,,,,,100,99,0,0,0,0
276,0,0,0,0,0,0,0,,,,,100,99,0,0,0,0
277,0,0,0,0,0,0,0,,,,,100,99,0,0,0,0
278,0,0,0,0,0,0,0,,,,,100,99,0,0,0,0
279,0,0,0,0,0,0,0,,,,,100,99,0,0,0,0
280,0,0,0,0,0,0,0,,,,,100,100,0,0,0,0
281,0,0,0,0,0,0,0,,,,,100,100,0,0,0,0
282,0,0,0,0,0,0,0,,,,,100,100,0,0,0,0
283,0,0,0,0,0,0,0,,,,,100,100,0,0,0,0
284,0,0,0,0,0,0,0,,,,,100,100,0,0,0,0
285,0,0,0,0,0,0,0,,,,,100,100,0,0,0,0
286,0,0,0,0,0,0,0,,,,,100,100,0,0,0,0
287,0,0,0,0,0,0,0,,,,,100,100,0,0,0,0
288,0,0,0,0,0,0,0,,,,,100,100,0,0,0,0
289,0,0,0,0,0,0,0,,,,,100,100,0,0,0,0
290,0,0,0,0,0,0,0,,,,,100,100,0,0,0,0
291,0,0,0,0,0,0,0,,,,,100,100,0,0,0,0
292,0,0,0,0,0,0,0,,,,,100,100,0,0,0,0
293,0,0,0,0,0,0,0,,,,,100,100,0,0,0,0
294,0,0,0,0,0,0,0,,,,,100,100,0,0,0,0
295,0,0,0,0,0,0,0,,,,,100,100,7,0,0,0
296,0,0,0,0,0,0,0,,,,,100,100,11,0,0,0
297,0,0,0,0,0,0,0,,,,,100,100,15,0,0,0
298,0,0,0,0,0,0,0,,,,,100,100,19,0,0,0
299,0,0,0,0,0,0,0,,,,,100,100,23,0,0,0
300,0,0,0,0,0,0,0,,,,,100,100,27,0,0,0
301,0,0,0,0,0,0,0,,,,,100,100,30,0,0,0
302,0,0,0,0,0,0,0,,,,,100,100,34,0,0,0
303,0,0,0,0,0,0,0,,,,,100,100,37,0,0,0
304,0,0,0,0,0,0,0,,,,,100,100,40,0,0,0
305,0,0,0,0,0,0,0,,,,,100,100,44,0,0,0
306,0,0,0,0,0,0,0,,,,,100,100,47,0,0,0
307,0,0,0,0,0,0,0,,,,,100,100,50,0,0,0
308,0,0,0,0,0,0,0,,,,,100,100,54,0,0,0
309,0,0,0,0,0,0,0,,,,,100,100,56,0,0,0
310,0,0,0,0,0,0,0,,,,,100,100,59,0,0,0
311,0,0,0,0,0,0,0,,,,,100,100,62,0,0,0
312,0,0,0,0,0,0,0,,,,,100,100,65,0,0,0
313,0,0,0,0,0,0,0,,,,,100,100,67,0,0,0
314,0,0,0,0,0,0,0,,,,,100,100,70,0,0,0
315,0,0,0,0,0,0,0,,,,,100,100,71,0,0,0
316,0,0,0,0,0,0,0,,,,,100,100,74,0,0,0
317,0,0,0,0,0,0,0,,,,,100,100,76,0,0,0
318,0,0,0,0,0,0,0,,,,,100,100,78,0,0,0
319,0,0,0,0,0,0,0,,,,,100,100,81,0,0,0
320,0,0,0,0,0,0,0,,,,,100,100,82,0,0,0
321,0,0,0,0,0,0,0,,,,,100,100,84,0,0,0
322,0,0,0,0,0,0,0,,,,,100,100,86,0,0,0
323,0,0,0,0,0,0,0,,,,,100,100,87,0,0,0
324,0,0,0,0,0,0,0,,,,,100,100,89,0,0,0
325,0,0,0,0,0,0,0,,,,,100,100,92,0,0,0
326,0,0,0,0,0,0,0,,,,,100,100,93,0,0,0
327,0,0,0,0,0,0,0,,,,,100,100,94,0,0,0
328,0,0,0,0,0,0,0,,,,,100,100,95,0,0,0
329,0,0,0,0,0,0,0,,,,,100,100,96,0,0,0
330,0,0,0,0,0,0,0,,,,,100,100,97,0,0,0
331,0,0,0,0,0,0,0,,,,,100,100,98,0,0,0
332,0,0,0,0,0,0,0,,,,,100,100,99,0,0,0
333,0,0,0,0,0,0,0,,,,,100,100,99,0,0,0
334,0,0,0,0,0,0,0,,,,,100,100,100,0,0,0
335,0,0,0,0,0,0,0,,,,,100,100,100,0,0,0
336,0,0,0,0,0,0,0,,,,,100,100,100,0,0,0
337,0,0,0,0,0,0,0,,,,,100,100,100,0,0,0
338,0,0,0,0,0,0,0,,,,,100,100,100,0,0,0
339,0,0,0,0,0,0,0,,,,,100,100,100,0,0,0
340,0,0,0,0,0,0,0,,,,,100,100,100,0,0,0
341,0,0,0,0,0,0,0,,,,,100,100,100,0,0,0
342,0,0,0,0,0,0,0,,,,,100,100,100,0,0,0
343,0,0,0,0,0,0,0,,,,,100,100,100,0,0,0
344,0,0,0,0,0,0,0,,,,,100,100,100,0,0,0
345,0,0,0,0,0,0,0,,,,,100,100,100,0,0,0
346,0,0,0,0,0,0,0,,,,,100,100,100,0,0,0
347,0,0,0,0,0,0,0,,,,,100,100,100,0,0,0
348,0,0,0,0,0,0,0,,,,,100,100,100,0,0,0
349,0,0,0,0,0,0,0,,,,,100,100,100,0,0,0
350,0,0,0,0,0,0,0,,,,,100,100,100,0,0,0
351,0,0,0,0,0,0,0,,,,,100,100,100,0,0,0
352,0,0,0,0,0,0,0,,,,,100,100,99,0,0,0
353,0,0,0,0,0,0,0,,,,,100,100,97,0,0,0
354,0,0,0,0,0,0,0,,,,,100,99,96,0,0,0
355,0,0,0,0,0,0,0,,,,,100,100,92,0,0,0
356,0,0,0,0,0,0,0,,,,,100,99,87,0,0,0
357,0,0,0,0,0,0,0,,,,,100,99,75,0,0,0
358,0,0,0,0,0,0,0,,,,,88,99,54,0,0,0
359,0,0,0,0,0,0,0,,,,,77,88,35,0,0,0
360,0,0,0,0,0,0,0,,,,,52,53,25,0,0,0
361,0,0,0,0,0,0,0,,,,,41,35,12,0,0,0
362,0,0,0,0,0,0,0,,,,,29,18,7,0,0,0
363,0,0,0,0,0,0,0,,,,,21,10,3,0,0,0
364,0,0,0,0,0,0,0,,,,,12,4,0,0,0,0
365,0,0,0,0,0,0,0,,,,,0,0,0,0,0,0
366,0,0,0,0,0,0,0,,,,,0,0,0,0,0,0
367,0,0,0,0,0,0,0,,,,,0,0,0,0,0,0
368,0,0,0,0,0,0,0,,,,,0,0,0,0,0,0
369,0,0,0,0,0,0,0,,,,,0,0,0,0,0,0
370,0,0,0,0,0,0,0,,,,,0,0,0,0,0,0
371,0,0,0,0,0,0,0,,,,,0,0,0,0,0,0
372,0,0,0,0,0,0,0,,,,,0,0,0,0,0,0
373,0,0,0,0,0,0,0,,,,,0,0,0,0,0,0
374,0,0,0,0,0,0,0,,,,,0,0,0,0,0,0
375,0,0,0,0,0,0,0,,,,,0,0,0,0,0,0
376,0,0,0,0,0,0,0,,,,,0,0,0,0,0,0
377,0,0,0,0,0,0,0,,,,,0,0,0,0,0,0
378,0,0,0,0,0,0,0,,,,,0,0,0,0,0,0
379,0,0,0,0,0,0,0,,,,,0,0,0,0,0,0
380,0,0,0,0,0,0,0,,,,,0,0,0,0,0,0
381,0,0,0,0,0,0,0,,,,,0,0,0,0,0,0
382,0,0,0,0,0,0,0,,,,,0,0,0,0,0,0
383,0,0,0,0,0,0,0,,,,,0,0,0,5,0,0
384,0,0,0,0,0,0,0,,,,,0,0,0,7,0,0
385,0,0,0,0,0,0,0,,,,,0,0,0,11,0,0
386,0,0,0,0,0,0,0,,,,,0,0,0,15,0,0
387,0,0,0,0,0,0,0,,,,,0,0,0,19,0,0
388,0,0,0,0,0,0,0,,,,,0,0,0,22,0,0
389,0,0,0,0,0,0,0,,,,,0,0,0,26,0,0
390,0,0,0,0,0,0,0,,,,,0,0,0,30,0,0
391,0,0,0,0,0,0,0,,,,,0,0,0,33,0,0
392,0,0,0,0,0,0,0,,,,,0,0,0,36,0,0
393,0,0,0,0,0,0,0,,,,,0,0,0,39,0,0
394,0,0,0,0,0,0,0,,,,,0,0,0,42,0,0
395,0,0,0,0,0,0,0,,,,,0,0,0,45,0,0
396,0,0,0,0,0,0,0,,,,,0,0,0,48,0,0
397,0,0,0,0,0,0,0,,,,,0,0,0,50,0,0
398,0,0,0,0,0,0,0,,,,,0,0,0,53,0,0
399,0,0,0,0,0,0,0,,,,,0,0,0,56,0,0
400,0,0,0,0,0,0,0,,,,,0,0,0,58,0,0
401,0,0,0,0,0,0,0,,,,,0,0,0,61,0,0
402,0,0,0,0,0,0,0,,,,,0,0,0,63,0,0
403,0,0,0,0,0,0,0,,,,,0,0,0,65,0,0
404,0,0,0,0,0,0,0,,,,,0,0,0,69,0,0
405,0,0,0,0,0,0,0,,,,,0,0,0,69,0,0
406,0,0,0,0,0,0,0,,,,,0,0,0,71,0,0
407,0,0,0,0,0,0,0,,,,,0,0,0,73,0,0
408,0,0,0,0,0,0,0,,,,,0,0,0,75,0,0
409,0,0,0,0,0,0,0,,,,,0,0,0,77,0,0
410,0,0,0,0,0,0,0,,,,,0,0,0,79,0,0
411,0,0,0,0,0,0,0,,,,,0,0,0,80,0,0
412,0,0,0,0,0,0,0,,,,,0,0,0,82,0,0
413,0,0,0,0,0,0,0,,,,,0,0,0,83,0,0
414,0,0,0,0,0,0,0,,,,,0,0,0,84,0,0
415,0,0,0,0,0,0,0,,,,,0,0,0,86,0,0
416,0,0,0,0,0,0,0,,,,,0,0,0,88,0,0
417,0,0,0,0,0,0,0,,,,,0,0,0,89,0,0
418,0,0,0,0,0,0,0,,,,,0,0,0,90,0,0
419,0,0,0,0,0,0,0,,,,,0,0,0,91,0,0
420,0,0,0,0,0,0,0,,,,,0,0,0,91,0,0
421,0,0,0,0,0,0,0,,,,,0,0,0,93,0,0
422,0,0,0,0,0,0,0,,,,,0,0,0,93,0,0
423,0,0,0,0,0,0,0,,,,,0,0,0,93,0,0
424,0,0,0,0,0,0,0,,,,,0,0,0,94,0,0
425,0,0,0,0,0,0,0,,,,,0,0,0,94,0,0
426,0,0,0,0,0,0,0,,,,,0,0,0,95,0,0
427,0,0,0,0,0,0,0,,,,,0,0,0,95,0,0
428,0,0,0,0,0,0,0,,,,,0,0,0,95,0,0
429,0,0,0,0,0,0,0,,,,,0,0,0,95,0,0
430,0,0,0,0,0,0,0,,,,,0,0,0,95,0,0
431,0,0,0,0,0,0,0,,,,,0,0,0,95,0,0
432,0,0,0,0,0,0,0,,,,,0,0,0,95,0,0
433,0,0,0,0,0,0,0,,,,,0,0,0,95,0,0
434,0,0,0,0,0,0,0,,,,,0,0,0,95,0,0
435,0,0,0,0,0,0,0,,,,,0,0,0,95,0,0
436,0,0,0,0,0,0,0,,,,,0,0,0,95,0,0
437,0,0,0,0,0,0,0,,,,,0,0,0,95,5,0
438,0,0,0,0,0,0,0,,,,,0,0,0,95,8,0
439,0,0,0,0,0,0,0,,,,,0,0,0,95,12,0
440,0,0,0,0,0,0,0,,,,,0,0,0,95,16,0
441,0,0,0,0,0,0,0,,,,,0,0,0,95,19,0
442,0,0,0,0,0,0,0,,,,,0,0,0,95,23,0
443,0,0,0,0,0,0,0,,,,,0,0,0,95,27,0
444,0,0,0,0,0,0,0,,,,,0,0,0,95,30,0
445,0,0,0,0,0,0,0,,,,,0,0,0,95,33,0
446,0,0,0,0,0,0,0,,,,,0,0,0,95,37,0
447,0,0,0,0,0,0,0,,,,,0,0,0,95,40,0
448,0,0,0,0,0,0,0,,,,,0,0,0,95,43,0
449,0,0,0,0,0,0,0,,,,,0,0,0,95,46,0
450,0,0,0,0,0,0,0,,,,,0,0,0,96,49,0
451,0,0,0,0,0,0,0,,,,,0,0,0,96,52,0
452,0,0,0,0,0,0,0,,,,,0,0,0,96,55,0
453,0,0,0,0,0,0,0,,,,,0,0,0,96,57,0
454,0,0,0,0,0,0,0,,,,,0,0,0,96,59,0
455,0,0,0,0,0,0,0,,,,,0,0,0,96,62,0
456,0,0,0,0,0,0,0,,,,,0,0,0,96,64,0
457,0,0,0,0,0,0,0,,,,,0,0,0,96,66,0
458,0,0,0,0,0,0,0,,,,,0,0,0,96,70,0
459,0,0,0,0,0,0,0,,,,,0,0,0,96,70,0
460,0,0,0,0,0,0,0,,,,,0,0,0,96,72,0
461,0,0,0,0,0,0,0,,,,,0,0,0,96,75,0
462,0,0,0,0,0,0,0,,,,,0,0,0,96,76,0
463,0,0,0,0,0,0,0,,,,,0,0,0,96,78,0
464,0,0,0,0,0,0,0,,,,,0,0,0,96,80,0
465,0,0,0,0,0,0,0,,,,,0,0,0,96,80,0
466,0,0,0,0,0,0,0,,,,,0,0,0,96,82,0
467,0,0,0,0,0,0,0,,,,,0,0,0,96,83,0
468,0,0,0,0,0,0,0,,,,,0,0,0,96,84,0
469,0,0,0,0,0,0,0,,,,,0,0,0,96,85,0
470,0,0,0,0,0,0,0,,,,,0,0,0,96,86,0
471,0,0,0,0,0,0,0,,,,,0,0,0,96,87,0
472,0,0,0,0,0,0,0,,,,,0,0,0,96,89,0
473,0,0,0,0,0,0,0,,,,,0,0,0,96,89,0
474,0,0,0,0,0,0,0,,,,,0,0,0,96,90,0
475,0,0,0,0,0,0,0,,,,,0,0,0,96,90,0
476,0,0,0,0,0,0,0,,,,,0,0,0,96,90,0
477,0,0,0,0,0,0,0,,,,,0,0,0,96,90,0
478,0,0,0,0,0,0,0,,,,,0,0,0,96,90,0
479,0,0,0,0,0,0,0,,,,,0,0,0,96,90,0
480,0,0,0,0,0,0,0,,,,,0,0,0,100,100,0
481,0,0,0,0,0,0,0,,,,,0,0,0,100,100,0
482,0,0,0,0,0,0,0,,,,,0,0,0,100,100,0
483,0,0,0,0,0,0,0,,,,,0,0,0,100,100,0
484,0,0,0,0,0,0,0,,,,,0,0,0,100,100,0
485,0,0,0,0,0,0,0,,,,,0,0,0,100,100,0
486,0,0,0,0,0,0,0,,,,,0,0,0,100,100,0
487,0,0,0,0,0,0,0,,,,,0,0,0,100,100,0
488,0,0,0,0,0,0,0,,,,,0,0,0,100,100,0
489,0,0,0,0,0,0,0,,,,,0,0,0,100,100,0
490,0,0,0,0,0,0,0,,,,,0,0,0,100,100,0
491,0,0,0,0,0,0,0,,,,,0,0,0,100,100,0
492,0,0,0,0,0,0,0,,,,,0,0,0,100,100,0
493,0,0,0,0,0,0,0,,,,,0,0,0,100,100,0
494,0,0,0,0,0,0,0,,,,,0,0,0,100,100,0
495,0,0,0,0,0,0,0,,,,,0,0,0,100,100,0
496,0,0,0,0,0,0,0,,,,,0,0,0,100,100,0
497,0,0,0,0,0,0,0,,,,,0,0,0,100,100,3
498,0,0,0,0,0,0,0,,,,,0,0,0,100,100,6
499,0,0,0,0,0,0,0,,,,,0,0,0,100,100,10
500,0,0,0,0,0,0,0,,,,,0,0,0,100,100,14
501,0,0,0,0,0,0,0,,,,,0,0,0,100,100,18
502,0,0,0,0,0,0,0,,,,,0,0,0,100,100,21
503,0,0,0,0,0,0,0,,,,,0,0,0,100,100,25
504,0,0,0,0,0,0,0,,,,,0,0,0,100,100,29
505,0,0,0,0,0,0,0,,,,,0,0,0,100,100,32
506,0,0,0,0,0,0,0,,,,,0,0,0,100,100,36
507,0,0,0,0,0,0,0,,,,,0,0,0,100,100,39
508,0,0,0,0,0,0,0,,,,,0,0,0,100,100,42
509,0,0,0,0,0,0,0,,,,,0,0,0,100,100,45
510,0,0,0,0,0,0,0,,,,,0,0,0,100,100,48
511,0,0,0,0,0,0,0,,,,,0,0,0,100,100,51
512,0,0,0,0,0,0,0,,,,,0,0,0,100,100,55
513,0,0,0,0,0,0,0,,,,,0,0,0,100,100,57
514,0,0,0,0,0,0,0,,,,,0,0,0,100,100,60
515,0,0,0,0,0,0,0,,,,,0,0,0,100,100,63
516,0,0,0,0,0,0,0,,,,,0,0,0,100,100,65
517,0,0,0,0,0,0,0,,,,,0,0,0,100,100,68
518,0,0,0,0,0,0,0,,,,,0,0,0,100,100,71
519,0,0,0,0,0,0,0,,,,,0,0,0,100,100,72
520,0,0,0,0,0,0,0,,,,,0,0,0,100,100,74
521,0,0,0,0,0,0,0,,,,,0,0,0,100,100,77
522,0,0,0,0,0,0,0,,,,,0,0,0,100,100,79
523,0,0,0,0,0,0,0,,,,,0,0,0,100,100,81
524,0,0,0,0,0,0,0,,,,,0,0,0,100,100,83
525,0,0,0,0,0,0,0,,,,,0,0,0,100,100,84
526,0,0,0,0,0,0,0,,,,,0,0,0,100,100,86
527,0,0,0,0,0,0,0,,,,,0,0,0,100,100,87
528,0,0,0,0,0,0,0,,,,,0,0,0,100,100,89
529,0,0,0,0,0,0,0,,,,,0,0,0,100,100,90
530,0,0,0,0,0,0,0,,,,,0,0,0,100,100,91
531,0,0,0,0,0,0,0,,,,,0,0,0,100,100,92
532,0,0,0,0,0,0,0,,,,,0,0,0,100,100,94
533,0,0,0,0,0,0,0,,,,,0,0,0,100,100,95
534,0,0,0,0,0,0,0,,,,,0,0,0,100,100,96
535,0,0,0,0,0,0,0,,,,,0,0,0,100,100,97
536,0,0,0,0,0,0,0,,,,,0,0,0,100,100,97
537,0,0,0,0,0,0,0,,,,,0,0,0,100,100,98
538,0,0,0,0,0,0,0,,,,,0,0,0,100,100,99
539,0,0,0,0,0,0,0,,,,,0,0,0,100,100,99
540,0,0,0,0,0,0,0,,,,,0,0,0,100,100,100
541,0,0,0,0,0,0,0,,,,,0,0,0,100,100,100
542,0,0,0,0,0,0,0,,,,,0,0,0,100,100,100
543,0,0,0,0,0,0,0,,,,,0,0,0,100,100,100
544,0,0,0,0,0,0,0,,,,,0,0,0,100,100,100
545,0,0,0,0,0,0,0,,,,,0,0,0,100,100,100
546,0,0,0,0,0,0,0,,,,,0,0,0,100,100,100
547,0,0,0,0,0,0,0,,,,,0,0,0,100,100,100
548,0,0,0,0,0,0,0,,,,,0,0,0,100,100,100
549,0,0,0,0,0,0,0,,,,,0,0,0,100,100,100
550,0,0,0,0,0,0,0,,,,,0,0,0,100,100,100
551,0,0,0,0,0,0,0,,,,,0,0,0,100,100,100
552,0,0,0,0,0,0,0,,,,,0,0,0,100,100,100
553,0,0,0,0,0,0,0,,,,,0,0,0,100,100,100
554,0,0,0,0,0,0,0,,,,,0,0,0,100,100,100
555,0,0,0,0,0,0,0,,,,,0,0,0,100,100,100
556,0,0,0,0,0,0,0,,,,,0,0,0,100,100,100
557,0,0,0,0,0,0,0,,,,,0,0,0,100,100,100
558,0,0,0,0,0,0,0,,,,,0,0,0,100,100,100
559,0,0,0,0,0,0,0,,,,,0,0,0,100,100,100
560,0,0,0,0,0,0,0,,,,,0,0,0,100,100,100
561,0,0,0,0,0,0,0,,,,,0,0,0,100,100,100
562,0,0,0,0,0,0,0,,,,,0,0,0,100,100,100
563,0,0,0,0,0,0,0,,,,,0,0,0,100,100,100
564,0,0,0,0,0,0,0,,,,,0,0,0,100,100,100
565,0,0,0,0,0,0,0,,,,,0,0,0,100,100,100
566,0,0,0,0,0,0,0,,,,,0,0,0,100,100,100
567,0,0,0,0,0,0,0,,,,,0,0,0,100,100,100
568,0,0,0,0,0,0,0,,,,,0,0,0,100,100,100
569,0,0,0,0,0,0,0,,,,,0,0,0,100,100,100
570,0,0,0,0,0,0,0,,,,,0,0,0,100,100,100
571,0,0,0,0,0,0,0,,,,,0,0,0,100,100,85
572,0,0,0,0,0,0,0,,,,,0,0,0,100,100,71
573,0,0,0,0,0,0,0,,,,,0,0,0,71,72,56
574,0,0,0,0,0,0,0,,,,,0,0,0,60,60,43
575,0,0,0,0,0,0,0,,,,,0,0,0,46,46,31
576,0,0,0,0,0,0,0,,,,,0,0,0,33,33,18
577,0,0,0,0,0,0,0,,,,,0,0,0,27,26,13
578,0,0,0,0,0,0,0,,,,,0,0,0,19,19,7
579,0,0,0,0,0,0,0,,,,,0,0,0,14,13,0
580,0,0,0,0,0,0,0,,,,,0,0,0,10,9,0
581,0,0,0,0,0,0,0,,,,,0,0,0,5,4,0
582,0,0,0,0,0,0,0,,,,,0,0,0,0,0,0
583,0,0,0,0,0,0,0,,,,,0,0,0,0,0,0
584,0,0,0,0,0,0,0,,,,,0,0,0,0,0,0
585,0,0,0,0,0,0,0,,,,,0,0,0,0,0,0
586,0,0,0,0,0,0,0,,,,,0,0,0,0,0,0
587,0,0,0,0,0,0,0,,,,,0,0,0,0,0,0
588,0,0,0,0,0,0,0,,,,,0,0,0,0,0,0
589,0,0,0,0,0,0,0,,,,,0,0,0,0,0,0
590,0,0,0,0,0,0,0,,,,,0,0,0,0,0,0
591,0,0,0,0,0,0,0,,,,,0,0,0,0,0,0
```

</details>

<details>
<summary>D · Stripe reveal — contrast by position</summary>

Mean darkening in the green channel relative to frame 0, measured in 7 × 7 px patches along the stripe. Column names give x and y. The foreground obscures the fifth probe at first. These levels include faint grid texture. Use the peak moving down the columns to time the reveal.

```csv
f,p40_40,p120_120,p250_300,p305_480,p470_901,p615_1170,p694_1240
151,33.4,35.0,0,0,,0,0
152,33.4,35.0,0,0,,0,0
153,33.4,35.0,0,0,,0,0
154,33.4,35.0,1.1,0,,0,0
155,33.4,35.0,7.1,0,,0,0
156,33.4,35.0,13.1,1.2,0,0,0
157,33.4,35.0,20.1,7.9,2.1,0,0
158,33.4,35.0,21.1,12.0,2.4,0,0
159,29.2,35.0,23.1,15.4,2.5,0,0
160,26.7,35.0,23.1,19.7,3.4,0,0
161,24.0,33.0,28.0,21.7,4.4,0,0
162,21.8,30.0,28.0,23.4,4.5,0,0
163,20.4,29.0,28.1,26.6,5.5,0,0
164,17.8,27.0,28.3,26.9,10.7,0,0
165,14.9,25.0,28.3,27.0,10.7,1.0,0
166,13.1,23.0,29.3,27.6,10.7,3.0,0
167,13.1,22.0,29.3,28.2,16.4,4.0,0
168,13.1,20.0,28.3,28.2,16.4,4.0,0
169,13.1,19.0,28.0,28.5,16.4,5.0,1.0
170,12.2,18.0,27.0,28.4,17.2,6.0,2.0
171,10.4,16.0,26.0,28.3,18.0,7.0,5.0
172,10.1,15.0,24.0,28.0,18.9,8.0,5.0
173,9.2,14.0,23.0,27.6,19.7,10.0,6.0
174,8.2,13.0,22.0,26.6,21.1,11.0,7.0
175,8.2,13.0,21.0,26.4,22.3,13.0,8.0
176,8.2,13.0,20.0,24.7,24.1,14.0,10.0
177,8.2,12.0,19.0,23.3,24.1,14.0,12.0
178,8.2,12.0,17.0,22.7,24.1,15.0,14.0
179,8.2,12.0,16.0,21.7,25.0,17.0,14.0
180,8.2,11.0,15.0,20.7,25.3,17.0,14.0
181,8.2,11.0,15.0,19.8,26.4,18.0,14.0
182,7.2,10.1,14.9,18.9,25.6,18.0,14.3
183,6.1,8.6,13.9,17.3,24.5,18.0,14.3
184,5.5,8.6,13.9,16.8,24.5,19.0,15.3
185,5.5,8.6,13.9,16.8,24.4,20.0,16.3
186,5.5,7.6,12.9,16.0,23.4,20.0,16.3
187,5.5,7.6,12.9,16.1,23.4,21.0,17.6
188,5.5,7.6,12.9,16.1,23.4,21.0,17.6
189,5.5,7.6,12.9,16.0,23.4,21.0,17.0
190,5.5,7.6,12.9,16.2,23.4,21.0,17.0
```

</details>

<details>
<summary>E · Grid travel — first strong intersection</summary>

Position of the first strong dot in the top row, in source pixels. x is estimated from visible columns spaced about 26 px apart, extrapolating when the first column goes offscreen. y is the median of detected dot positions within 3 px of the expected top row. Hold the first value for 157–338 and the last for 386–591.

```csv
f,grid_x,grid_y_est
339,538,264.0
340,537,264.0
341,536,264.0
342,534,263.0
343,532,263.0
344,528,263.0
345,524,262.0
346,519,261.5
347,512,260.0
348,505,260.0
349,497,258.0
350,486,257.0
351,475,256.0
352,461,254.0
353,446,252.0
354,428,250.0
355,406,247.0
356,382,244.0
357,353,240.0
358,320,236.0
359,285,231.0
360,243,226.0
361,199,220.0
362,157,215.0
363,116,209.0
364,79,204.0
365,46,200.0
366,16,196.0
367,-8,193.0
368,-30,190.0
369,-49,188.0
370,-65,186.0
371,-79,184.0
372,-91,182.0
373,-101,181.0
374,-109,180.0
375,-116,179.0
376,-123,178.0
377,-128,177.0
378,-132,177.0
379,-136,176.0
380,-139,176.0
381,-141,176.0
382,-142,175.5
383,-143,176.0
384,-144,175.0
385,-144,175.0
```

</details>
