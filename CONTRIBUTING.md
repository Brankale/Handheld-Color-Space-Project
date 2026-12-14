> [!NOTE]
> This guide is an independent technical project, not an authoritative reference. Despite the research and experimental work behind it, some interpretations or conclusions may be incomplete or incorrect. Corrections supported by measurements, primary sources, or reproducible tests are welcome.

# Index

- [Choosing the right measurement tool](#choosing-the-right-measurement-tool)
  - [Display types](#display-types)
  - [Measurement tool types](#measurement-tool-types)
  - [Recommendations by display type](#recommendations-by-display-type)
- [Do the measurements](#do-the-measurements)
   - [Introduction](#introduction)
   - [Measurements guide for emissive and transmissive displays](#measurements-guide-for-emissive-and-transmissive-displays)
  - [Measurements guide for reflective displays](#measurements-guide-for-reflective-displays)
   - [Measurements report (template)](#measurements-report-template)
- [Measurements Validation](#measurements-validation)
- [Technical notes for reflective displays](#technical-notes-for-reflective-displays)
  - [Spectral reflectance and XYZ calculation](#spectral-reflectance-and-xyz-calculation)
  - [Instrumental spectral limitations](#instrumental-spectral-limitations)
  - [XYZ additivity and gamma extraction](#xyz-additivity-and-gamma-extraction)
- [Sources](#sources)


# Choosing the right measurement tool

## Display types

- `Emissive`: the display **emits its own light** (no external illumination needed).
- `Transmissive`: the display uses a separate backlight and modulates the light passing through the panel. A backlit LCD is therefore transmissive, whereas an OLED is emissive. Although the physical principles differ, both are measured from the viewing side using an instrument's emissive mode.
- `Reflective`: the display **does not emit light**; it reflects ambient light. Pixels modulate reflection, rather than emitting light.
- `Transflective`: **hybrid** of transmissive and reflective. A backlight is present, but the display can also use ambient light (via a partially reflective layer).

## Measurement tool types

> [!WARNING]
> **Marketing terms used for instruments can sometimes be misleading.** Product names often describe an instrument's main market or use, not every measurement it can perform. For example, some portable optical spectrometers, such as the i1Pro and ColorMunki Photo/Design, work as a **spectrophotometer** in reflective mode, with their lamp on, and as a **spectroradiometer** in emissive mode, with the lamp off. “Colorimeter” can also refer to two different instruments: a **display colorimeter** measures light from a display, while a **reflective colorimeter** measures a surface. Check the instrument’s supported modes and outputs before choosing it.

### Colorimeter

A colorimeter estimates color from three measurements of the incoming light, each taken through a differently colored filter. The filters are designed so that the three readings correspond to **CIE XYZ**, a standardized model of how people match colors [1]. Unlike a spectrometer, **a colorimeter does not record the light at each wavelength (spectrum)**. Because there is no spectrum, the readings cannot be recalculated for a different illuminant.

**Best for:** emissive and transmissive displays. Colorimeters are generally fast, and suitable models can perform well on dim patches [1]. Their accuracy depends on the display spectrum, so it is strongly recommended to **use an appropriate display-specific correction** (**CCMX** or a **CCSS**) [1].

**Reflective colorimeters:** these have a built-in light source. They are strongly discouraged for this project and should be used only as a last resort when a spectrophotometer is unavailable. See [Recommendations by display type](#recommendations-by-display-type) for their limitations.


### Spectrophotometer

A spectrophotometer is an optical spectrometer with its own built-in light source. It illuminates the sample and measures the returned light at each wavelength (**spectral reflectance**) [1] by comparing it with a white reference tile. Follow the instrument’s instructions to calibrate it against the tile; in `spotread`, press `k` to repeat the calibration. Keeping the spectrum allows software to calculate XYZ values for different illuminants. 

**Best for:** reflective displays, because this project’s workflow requires spectral reflectance. Typical low cost instruments are not well compensated for temperature changes (making reliable black measurement somewhat tricky), and may take longer, or be less accurate at measuring low light levels than the best colorimeters [1]. The usable wavelength range depend on the instrument, so inspect the readings and retain the full spectrum for post-processing (see [Instrumental spectral limitations](#Instrumental-spectral-limitations)).

**Emissive mode:** some portable spectrometers, such as the i1Pro and ColorMunki Photo/Design, can also measure light from a source with their lamp off. In this mode, they work as spectroradiometers.


#### Measurement geometry

Geometry describes the angles at which light reaches the sample and the instrument measures it, written as *illumination/viewing*. It matters because reflective LCDs can reflect light differently depending on direction, due to their polarizers, color filters and rear reflector. Measurements made with different geometries or orientations (see [Instrument Orientation](#instrument-orientation)) are therefore not directly comparable. Record the instrument model, geometry and, for directional setups, orientation.

> [!WARNING]
> **These geometry recommendations are provisional**: the available data are limited, and few user measurements have been collected. Measurements using any geometry are welcome, provided the geometry and orientation are recorded.

| Geometry | How it works | Use in this project |
| --- | --- | --- |
| 45°/0° or 0°/45°, directional | Light at 45° from one direction, reading perpendicular to the sample (or the reverse). Excludes the mirror-like (specular) reflection. | ✅ **OK**: reproduces a single directional light source, including its effect on contrast. Results depend on how the instrument is oriented. |
| 45°/0° or 0°/45°, annular | Light at 45° from a ring all around the sample, reading perpendicular (or the reverse). Excludes the specular reflection. | ✅ **OK**: an average over all light directions; reproducible, but does not reproduce the effect of a single light source. |
| d/8° SCE (sphere) | Diffuse light from all directions inside a white sphere; reading at 8°; specular reflection excluded. | ✅ **OK**: represents very diffuse light; not directly comparable with 45°/0° measurements. |
| d/8° SCI (sphere) | As above, but the specular reflection is included. | ⚠️ **OK with limitations**: includes the glare from the screen surface, which inflates dark patches and lowers the measured contrast. |
| Multi-angle | Light from one angle; readings from several angles. | ✅ **OK**, and the best option when available: measure as many angles as possible, always including a 45°/0° reading for comparison with other measurements. Multi-angle data also help shaders simulate the screen under different geometries and orientations. |


### Spectroradiometer

A spectroradiometer is an optical spectrometer without its own light source. It measures incoming light and records its spectrum: how much light it receives at each wavelength. Its factory calibration allows it to report absolute spectral radiance in mW/(m²·sr·nm); software can use the spectrum to calculate XYZ values.

**Suitable for:** measuring emissive and transmissive displays (including their spectrum), absolute light output (cd/m2), or spectral data for a colorimeter correction. Some portable spectrophotometers, such as the i1Pro and ColorMunki Photo/Design, also work as spectroradiometers in emissive mode, with their built-in lamp off. They may be slower or less reliable on dim patches than a good, corrected colorimeter, and are not necessarily equivalent to reference-grade instruments.

**Reflective displays:** a spectroradiometer has no built-in light source, so the display must be lit by a separate, stable lamp with a well-known illuminant. Reflectance can be calculated by comparing the display and a white reference measured under the same lighting and geometry. **This method has not been tested by this project and requires extra equipment and careful control of the illumination**. 

> [!NOTE]
> A spectroradiometer with external illumination may allow a measurement geometry closer to real use, but this method has not been tested by the project and requires extra equipment and careful control of the lighting. See [Measurements guide for reflective displays](#measurements-guide-for-reflective-displays).

### Functional names and measurement modes

This table maps each measurement mode to the functional name used in this guide and lists its output and example instruments.

| Functional name | Mode and illumination | Output | Example instruments |
| --- | --- | --- | --- |
| Spectrophotometer | Reflective; built-in light illuminates the sample and the instrument measures the returned light against a white reference | spectrum (spectral reflectance) | i1Pro, ColorMunki Photo (reflective mode) |
| Spectroradiometer | Emissive; measures light from the source. On a multi-mode instrument, its reflective lamp is off | spectrum (spectral radiance) | **consumer-grade examples**: i1Pro, ColorMunki Photo  (emissive mode);<br>**reference-grade examples**: JETI specbos, Photo Research, Konica Minolta CS-2000 |
| Display colorimeter | Emissive; measures light from the source | CIE XYZ values | i1Display Pro, ColorMunki Display, Spyder |
| Reflective colorimeter | Reflective; built-in light illuminates the sample | CIE XYZ values | DTP51, SwatchMate Cube |

## Recommendations by display type

#### Emissive or transmissive displays

| Instrument and mode | Emissive or transmissive display |
| --- | --- |
| Display colorimeter | ✅ **OK** with a display-specific correction based on spectral data. It can perform well on dim patches.<br>⚠️ **Unpredictable** without a display-specific correction; readings may be inaccurate. |
| Reflective colorimeter | ❌ **KO**. It illuminates the sample and measures reflected light, not the light emitted or transmitted by the screen. |
| Spectrophotometer | ❌ **KO**. It illuminates the sample and measures reflected light, not the light emitted or transmitted by the screen. |
| Spectroradiometer | ✅ **OK**. It can also provide spectral data for a colorimeter correction. Consumer grade instrument, may be slower or less reliable at low light than a good corrected colorimeter. |


#### Reflective displays

| Instrument and mode | Reflective display |
| --- | --- |
| Display colorimeter | ❌ **KO**: it has no light source and reports XYZ values, not the spectral reflectance required by this project's workflow. |
| Reflective colorimeter | ⚠️ **OK with limitations**: a fallback when no spectrophotometer is available. Its built-in light illuminates the surface and it reports color values, but:<br>• it does not record spectral reflectance, so its XYZ values apply only to its built-in light source and cannot be recalculated for another illuminant;<br>• noisy wavelength regions cannot be inspected or discarded;<br>• its calibration targets ordinary surfaces and has not been verified on reflective LCDs; without a spectrophotometer it cannot be corrected;<br>• the output scale depends on the instrument and software. |
| Spectrophotometer | ✅ **OK**: measures spectral reflectance. Calibrate against the white tile and keep the full spectrum; check the instrument's low-light and wavelength limitations. |
| Spectroradiometer with external illumination | ❓ **Not tested by this project**. Possible setup: light the display with a stable external lamp, then measure the display and a white reference under the same lighting; reflectance = display ÷ white reference, wavelength by wavelength. It requires extra equipment and careful control of the illumination, which makes the setup more complex and costly. |

#### Transflective displays

**Measure the transmissive and reflective components separately** using the decision tables for emissive/transmissive displays and reflective displays, respectively. Measure the transmissive component with the backlight on and the reflective component with it off.

# Do the measurements

## Introduction

Handheld LCD screens present several challenges:
- color variations depending on the **viewing angle** (especially on TN panels).
- variation in **color tint/brightness/gamma** caused by the 'screen lottery' phenomenon in certain handhelds (e.g. the 3DS), where manufacturing tolerances cause units with the same nominal display model to exhibit distinct color characteristics. 
- different **screen manufacturers**: some handhelds have different screen manufacturers (e.g. NDS Lite has LCD screens coming from Hitachi and Sharp (1)(2)) which can cause color variations across different units of the same handheld.
- **screen protectors and touchscreens** (aka screen digitizers) can affect color accuracy, especially if they are old and have been exposed to sunlight, which can degrade the plastic and cause a yellowish tint.

The goal is to **measure the best possible scenario**, removing all the factors which can degrade image quality.

> [!IMPORTANT]
> Measurements of mods (e.g., IPS and OLED panel replacements) are allowed, but only if clearly documented.

### Examples of "screen lottery"

<img width="600" alt="chromatic adaptation" src="https://github.com/user-attachments/assets/5c68e899-6484-4fdb-a915-a40d6258efcb"/>

GameBoy Advance SP AGS-??? by Pica200 ([libretro post link](https://forums.libretro.com/t/real-gba-and-ds-phat-colors/1540/295))

<img width="600" alt="chromatic adaptation" src="https://github.com/user-attachments/assets/94e169b0-469c-4f04-81e3-cea470034200"/>

GameBoy Advance SP AGS-001 by mckimiaklopa ([libretro post link](https://forums.libretro.com/t/real-gba-and-ds-phat-colors/1540/271))

## Measurements guide for emissive and transmissive displays

### Environment setup

To achieve reproducible and accurate measurements, you must:

* **Let the screen warm up**:
  * Measuring too early can produce non-reproducible results and will not reflect the true visual experience. Leave the screen on and wait for the luminance and chromaticity to stabilize before recording the measurements. Depending on the screen type, this process can take anywhere from 5 to 30 minutes.
* **Remove external light sources**:
  * Avoid sunlight, lamps, and any other external light sources. Even small reflections or stray light can affect measurement accuracy.
  * For multiple screens (e.g., NDS family), cover the screens not being measured to prevent light leakage.
* **Plug in the charger for certain handhelds**:
  * Some devices (e.g., PSP-1000) require charging to reach maximum screen luminance.
* **Use appropriate color-patch sizes**:
  * Full-screen patches are appropriate for LCD handhelds without automatic brightness limiting (ABL). This requires homebrew software on modded handhelds, hardware modifications, or special cartridges.
  * For emissive displays affected by Automatic Brightness Limiting (ABL), such as the Nintendo Switch OLED, use window patches covering no more than 10% of the screen area and document the chosen size. This reduces the likelihood that ABL alters the measurements.
* **Remove protective layers and touch digitizers when practical**:
  * Screen protectors and touch digitizers can deteriorate or yellow over time, altering the measured color independently of the display panel. Removing them is therefore recommended when the goal is to characterize the panel itself.
  * Removal is especially recommended for reflective displays, where thick plastic layers can substantially attenuate the limited reflected light and reduce measurement reliability.
  * Removal is not always necessary. If a protective layer is clear, undamaged and does not significantly attenuate or alter the measured light, it can remain in place. For example, removing the cover from the top screen of a Nintendo DS may provide little practical benefit.
  * Because removing these layers requires disassembling the console and may not be practical or desirable, measurements of a fully assembled console are also accepted. Always document which protective layers and digitizers were present or removed so that the measurement conditions can be interpreted and reproduced.
* **Colorimeter usage**:
  * **With screen protector**: Place the sensor in contact with the protector to keep it perpendicular, reduce light leakage, and minimize external light influence.
  * **Without screen protector**: Place the sensor directly on the screen but avoid pressing too hard to prevent distortion or Newton rings. Alternatively, position the meter very close to the screen, ensuring perpendicular alignment—small viewing angle changes can significantly affect color and brightness on TN panels.

### What to Measure

For emissive and transmissive displays, use the Complete or Standard preset to reproduce the display's color space:

| Level | Measurements | Result and limitations |
| ------------- | ------------- | ------------- |
| ⭐ **Complete** | <ul><li>Three full primary ramps: Red, Green and Blue.</li><li>Three full secondary ramps: Yellow, Cyan and Magenta.</li><li>Full Greyscale ramp.</li></ul> | Directly measures all primary, secondary and greyscale response curves. |
| 🟢 **Standard** (**Recommended**) | <ul><li>Three full primary ramps: Red, Green and Blue.</li><li>Full Greyscale ramp, including Black and White.</li><li>Peak secondary patches only: Yellow, Cyan and Magenta.</li></ul> | The Greyscale ramp serves as a check on the primary ramps and, if needed, can help reconstruct the gamma response at the darkest patches, typically in the Blue ramp. |
| 🔴 **Insufficient** | <ul><li>Full Greyscale ramp.</li><li>Peak primary and secondary patches only, without their ramps.</li></ul> | The primary gamma curves would have to be inferred from the Greyscale ramp and peak primaries. Tests on reflective displays found this approach unreliable. Although it may produce smaller errors on emissive and transmissive displays, this project requires direct measurements of the primary ramps rather than relying on these estimates. |

> [!IMPORTANT]
> **Always measure both endpoints.** For every primary or secondary color ramp, measure Black and the peak of that color. For the Greyscale ramp, the endpoints are Black and White. Measuring every other patch starting at Black can skip the upper endpoint (see [Figure 1](#figure-1)).

> [!IMPORTANT]
> **Minimum for 6-bit or higher displays:** Measure at least 33 patches per required ramp: 32 patches including Black, plus the peak patch (White for Greyscale). Whenever practical, measure every patch. For ramps with many levels, measuring roughly half can save time, provided you still meet this minimum.

> [!IMPORTANT]
> **Document any partial sampling.** If you do not measure every patch in a ramp, list the input levels you measured for that ramp.

<a name="figure-1"></a>

![Ramps of 8, 16 and 32 patches. Starting at Black and measuring alternate patches selects 4, 8 and 16 patches respectively, but skips the final patch in every example. Measure that patch separately if it would otherwise be skipped.](res/ramp-patch-sampling.svg)

**Figure 1.** These examples illustrate how measuring alternate patches from Black skips the final patch; they are not recommended sampling plans. In practice, measure as many patches as possible, ideally every patch in the ramp.

> [!NOTE]
> If the handheld has multiple screens (e.g., Nintendo DS family), **measure both top and bottom panels**.

#### Example (using HCFR software)

R, G, B, Y, C, M, Black, White chromaticity coordinates (expressed as CIE xyY coordinates in this example):
<img width="640" height="360" alt="Screenshot From 2025-09-03 16-44-40" src="https://github.com/user-attachments/assets/c5f60803-f372-4492-9f95-d2b5de59b2b2" />

Greyscale chromaticity coordinates (expressed as CIE xyY coordinates in this example):
<img width="640" height="360" alt="Screenshot From 2025-09-03 16-44-50" src="https://github.com/user-attachments/assets/1f97ca9c-6f21-4f67-966b-7b58643b0e8f" />

## Measurements guide for reflective displays

Unlike emissive screens, reflective displays are seen using light from their surroundings that reflects off the screen. As a result, measured colors depend on the lighting and viewing setup.

### Required Equipment
- **Spectrophotometer:** A device capable of reflective measurements (e.g., X-Rite ColorMunki Photo).
- **Measurement Software:** **spotread** ([documentation](https://www.argyllcms.com/doc/spotread.html)) is recommended. Other software may also be used, provided it can record and save the spectral reflectance for each reading. XYZ-only output is technically enough to report measured colors, but retaining the spectrum is necessary to check for measurement artifacts, which have been observed with consumer-grade instruments (e.g. X-Rite Colormunki Photo), and to simulate how the screen appears under different ambient lighting.

### Setup and Environment
- **Lighting:** **all external sources of ambient light must be eliminated**. Take these measurements in a completely dark room to prevent external light from altering the sensor readings.
- **Instrument stabilization/warm-up:** Spectrophotometers require a warm-up period to ensure sensor stability before measuring. This can take up to 30 minutes depending on the model (e.g., ColorMunki Photo). Always refer to your instrument's specific manual.
- **Instrument calibration:** Calibration is essential for reliable measurements. Follow the calibration procedure in your instrument's manual before measuring. For example, the X-Rite ColorMunki Photo can be calibrated by turning its calibration wheel to the calibration position and taking a measurement.

### Instrument Orientation
In the setup shown below, the instrument illuminates the screen from one side at 45° from the line perpendicular to the screen and measures the reflected light straight on (0°). This is called a 45°/0° measurement geometry. Rotating the instrument over the screen without moving the console changes which side the light comes from, but the illumination and measurement angles stay the same. Changing the light direction can affect both the measured spectrum and the gamma curve. The Game Boy Color example below compares all three orientations using the same game screenshot.

> [!IMPORTANT]
> **Measure the same patches in all three orientations: Top, Mid and Bottom.** Keep the three sets separate and label each with its orientation. Combining the three sets helps the project's RetroArch shaders reproduce how the original screen looks when ambient light comes from several directions at once.

| Orientation | Greyscale luminance | Simulated output |
| :-------------: | :-------------: | :-------------: |
| <img height="300" alt="Bottom instrument orientation" src="https://github.com/user-attachments/assets/d502b5f0-93a0-4b27-afec-a8d1027aa46a" /> <br>**Bottom** | <img width="380" alt="Bottom greyscale luminance and gamma fit" src="res/gbc-orientation/bottom-luminance.svg" /> <br>Gamma ≈ **2.06** | <img width="300" alt="Game Boy Color simulation for the Bottom orientation" src="res/gbc-orientation/bottom-preview.png" /> |
| <img height="300" alt="Mid instrument orientation" src="res/gbc-orientation/mid-setup.jpg" /> <br>**Mid** | <img width="380" alt="Mid greyscale luminance and gamma fit" src="res/gbc-orientation/mid-luminance.svg" /> <br>Gamma ≈ **0.90** | <img width="300" alt="Game Boy Color simulation for the Mid orientation" src="res/gbc-orientation/mid-preview.png" /> |
| <img height="300" alt="Top instrument orientation" src="https://github.com/user-attachments/assets/343f0442-c373-4f5c-b929-e2e6d66c5caf" /> <br>**Top** | <img width="380" alt="Top greyscale luminance and gamma fit" src="res/gbc-orientation/top-luminance.svg" /> <br>Gamma ≈ **0.83** | <img width="300" alt="Game Boy Color simulation for the Top orientation" src="res/gbc-orientation/top-preview.png" /> |

**Table 1:** Game Boy Color orientation comparison using the [November 24, 2026 measurements](<./handhelds/Nintendo GBC/[2026-11-24][Pokefan531]/measurements>). For each orientation, gamma is estimated from the greyscale (white ramp) after subtracting the measured black level. The plots show the original readings. They are illustrative examples, not the final shader output.



### How to measure
If you are using `spotread`, use the following command to take a measure of the screen:

```bash
spotread -s -H -v -V -Y a log.txt
```

**Flag explanations:**
- `-s` : Print spectrum for each reading.
- `-H` : Use high resolution spectrum mode (if available).
- `-v` : Verbose mode.
- `-V` : Show the running average and standard deviation from the reference.
- `-Y a` : Use averaging measurement mode (if available).
- `log.txt` : The output text file where the measured values are saved.

> [!NOTE]
> If your spectrophotometer does not support `-Y a`, you can measure each patch at least 3 times. This way, the results can be manually averaged during post-processing to reduce the measurement's noise.

The output will look like the snippet below. XYZ and Lab coordinates are calculated using D50 illuminant by default, unless you set a different one in spotread. The reflectance data is the main information of interest.

```
Reading	X	Y	Z	L*	a*	b*	380.000	383.333	386.667	390.000	393.333	396.667	400.000	...
1	0.183685	0.182168	0.149141	1.645520	0.324562	0.021349 ...
2	0.185581	0.184557	0.151998	1.667099	0.308123	0.004620 ... 
3	0.185546	0.185224	0.148670	1.673125	0.280722	0.077836 ...
```

> [!WARNING]
> Some instruments have known wavelength-range limitations. See [Instrumental spectral limitations](#instrumental-spectral-limitations) before post-processing data from that instrument.



### What to measure
Use the Complete preset as the first choice for reproducing the color space of a reflective display. The Standard preset is suitable for some consoles, as noted below.

> [!WARNING]
> Saving the spectral reflectance data for every patch is essential (with `spotread`, the `-s` flag automatically includes all sampled wavelengths in each patch reading). Do not rely only on the XYZ values reported by the software. See [Spectral reflectance and XYZ calculation](#spectral-reflectance-and-xyz-calculation) for the reason.

| Level | Measurements (spectral reflectance) | Result and limitations |
| ------------- | ------------- | ------------- |
| ⭐ **Complete** (**Recommended**) | <ul><li>Three full primary ramps: Red, Green and Blue.</li><li>Three full secondary ramps: Yellow, Cyan and Magenta.</li><li>Full Greyscale ramp.</li></ul> | Directly measures all response curves. The secondary ramps enable validation that peak secondary measurements alone cannot provide. The Complete preset proved necessary for the Game Boy Color (GBC). |
| 🟡 **Standard** | <ul><li>Three full primary ramps: Red, Green and Blue.</li><li>Full Greyscale ramp.</li><li>Secondary peak patches only: Yellow, Cyan and Magenta.</li></ul> | Suitable for the Game Boy Advance (GBA) and Game Boy Advance SP (AGS-001), but not for every console. If in doubt, use Complete: it is safer to measure the full secondary ramps than to omit data you may need later. The Greyscale ramp serves as a check on the primary ramps and, if needed, can help reconstruct the gamma response at unreliable points, typically in the darker part of the Blue ramp. |
| 🔴 **Invalid** | <ul><li>Full Greyscale ramp.</li><li>Peak primary and secondary patches only, without their ramps.</li></ul> | This method did not reliably recover the primary gamma curves. On the Game Boy Color (GBC), measurement noise distorted the estimates, as shown in [XYZ additivity and gamma extraction](#xyz-additivity-and-gamma-extraction). On the Game Boy Advance and Game Boy Advance SP (AGS-001), the estimated curves looked smooth but still completely differed from those measured directly using the primary ramps. |

> [!IMPORTANT]
> **Measure as many patches as possible in each required ramp**, ideally every patch. If you sample a ramp partially, always measure both endpoints (Black and the peak color, or Black and White for Greyscale) and list the input levels you measured.

> [!IMPORTANT]
> **Repeat the peak measurements.** For both presets, complete the measurements in the table first. Then measure White and all six color peaks a second time, taking a fresh Black reading immediately before each repeat. This helps correct measurement drift in the tested setup; it does not replace instrument calibration.




## Measurements report (template)

You can find the report template in the [REPORT_TEMPLATE.md](https://github.com/Brankale/Handheld-Color-Space-Project/blob/main/REPORT_TEMPLATE.md) file

> [!IMPORTANT]
> Always share your full measurement data in a readable format, along with the raw files (e.g., `.chc` files if you use HCFR). This ensures that others can review and verify your work.
> If you only share the final results (such as shaders or LUTs) without the underlying data, your work cannot be reproduced or improved upon.

# **Measurements Validation**

To validate the results of a colorspace conversion:

1. **Calibrate your display**
   * Ensure your display supports the target gamut.
   * Use a hardware colorimeter or spectroradiometer to calibrate your display to the target colorspace (e.g., sRGB, DisplayP3 (sRGB EOTF), P3-D65 (PQ EOTF), Rec. 2020). Ensure you use a colorimeter or spectroradiometer capable of accurately measuring wide-gamut colorspaces, as not all devices support them correctly.
   * If hardware calibration is not possible, use a high-quality display with verified calibration, but note that results may have small deviations.
2. **Disable all display enhancements**
   * Turn off dynamic contrast, local dimming, HDR, blue-light filters, ABL (automatic brightness limiter) or any post-processing features that can alter color or gamma.
  
> [!WARNING]
> If you can't meet these requirements, please avoid performing this validation since you cannot reliably validate the results. If you still wish to provide opinions on the results, be sure to provide full context to avoid misleading conclusions.

# Technical notes for reflective displays

## Spectral reflectance and XYZ calculation

While an emissive display produces its own light, a reflective display works differently: it modifies the light falling onto it. Its visible color and brightness therefore change with the ambient illumination (illuminant).

For this reason, the primary result of a reflective-display measurement is its spectral reflectance: the fraction of light at each wavelength that the display reflects. Capturing this behavior is essential to reproduce how the screen responds under different illuminants.

By default, the XYZ values displayed by the software are calculated from the reflectance spectrum using a selected illuminant and standard observer (usually D50 with the 2° observer). They therefore describe the display only under those selected viewing conditions. Retaining the spectrum makes it possible to recalculate XYZ values for another illuminant and to inspect or handle unreliable wavelength regions during post-processing.

## Instrumental spectral limitations

`spotread` XYZ and Lab values depend on the integrity of the spectral data. Measurements made with the ColorMunki Photo show an instrumental limitation below 440 nm, where the response drops to a flat baseline and includes physically impossible negative values. Above 700 nm, the measured signal also becomes unstable near the instrument's operational limit. Inaccurate spectral readings in these regions propagate into the calculated XYZ values, with an impact that depends on the selected illuminant spectrum and standard-observer functions. These regions must therefore be inspected and treated cautiously during post-processing and when recalculating XYZ coordinates.

Here is an example of spectral reflectance data for a GBC greyscale measured with a ColorMunki Photo:

<img height="400" alt="greyscale spectral reflectance" src="https://github.com/user-attachments/assets/827b1cf3-a9a2-46bc-a6e9-654a47c9f9ea" />

## XYZ additivity and gamma extraction

Measure the primary ramps directly to derive the gamma curves of a reflective display. The project recommends measuring the secondary ramps as well for validation. Inferring the primary gamma curves from the Greyscale ramp and peak primaries alone is unreliable for reflective displays for the following reasons:

1. **Lack of XYZ Additivity:** In typical emissive or transmissive panels (such as standard TN or TFT LCDs), mixed colors can be predicted from the black-corrected primary measurements. For example, $`(XYZ_W - XYZ_K) ≃ (XYZ_R - XYZ_K) + (XYZ_G - XYZ_K) + (XYZ_B - XYZ_K)`$ and $`(XYZ_Y - XYZ_K) ≃ (XYZ_R - XYZ_K) + (XYZ_G - XYZ_K)`$; the same relations can be tested using spectral power distributions. This additivity makes it mathematically possible to estimate the primary (R, G, B) gamma curves from the Greyscale ramp and the primary measurements. On all reflective consoles tested so far, however, this additive model breaks down. The final reflected color strongly depends on how the physical liquid crystal layers interact with the illumination, meaning mixed colors (Yellow, Cyan, Magenta) and the individual gamma curves cannot be accurately predicted from the Greyscale ramp and peak primary measurements alone.
2. **Low Luminance Noise:** Spectrophotometers can struggle to measure dark patches accurately, leading to sensor noise at low signal levels. Because gamma extraction is highly sensitive to these errors, even minor measurement deviations can produce large distortions in the calculated curves.

Here is an example of gamma extracted from greyscale measurements. The blue and red scales are very distorted without interpolation.

| Gamma graph  | Blue scale | Red scale |
| ------------- | :-------------: | :-------------: |
| <img width="1000" alt="linear fit" src="https://github.com/user-attachments/assets/89cc9ab2-1a6b-4192-be2c-f597a5e4c749" /> | <img width="328" height="256" alt="cyan" src="https://github.com/user-attachments/assets/b739748b-0892-4122-896b-79d51e62b4f5" /> | <img width="328" height="256" alt="magenta" src="https://github.com/user-attachments/assets/167fc69c-1e77-4b9b-9d74-12904180a934" /> |

## Sources

The following sources are used in this guide.

1. ArgyllCMS, [Wide Gamut Displays and Colorimeters](https://www.argyllcms.com/doc/WideGamutColmters.html).
2. ArgyllCMS, [Operation of particular instruments](https://www.argyllcms.com/doc/instruments.html).
3. ArgyllCMS, [spotread documentation](https://www.argyllcms.com/doc/spotread.html).
4. X-Rite, [Colorimeter and spectrophotometer comparison](https://www.xrite.com/blog/colorimeter-vs-spectrophotometer).
5. Wikipedia, [Spectrometer](https://en.wikipedia.org/wiki/Spectrometer).
6. Wikipedia, [Spectrophotometry](https://en.wikipedia.org/wiki/Spectrophotometry).
7. Wikipedia, [Spectroradiometer](https://en.wikipedia.org/wiki/Spectroradiometer).

> [!NOTE]
> AI was used as a supporting tool during the development of this guide. All technical content, decisions, and AI-assisted output were carefully reviewed before inclusion.
