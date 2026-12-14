# Index

- [Shader processing pipeline](#shader-processing-pipeline)
- [Colorspace conversion Math](https://github.com/Brankale/Handheld-Color-Space-Project/blob/main/README.md#colorspace-conversion-math)
   - [Calculate RGB => CIE XYZ conversion matrix](https://github.com/Brankale/Handheld-Color-Space-Project/blob/main/README.md#calculate-rgb--cie-xyz-conversion-matrix)
   - [Calculate the Chromatic Adaptation Transform (CAT) Matrix](https://github.com/Brankale/Handheld-Color-Space-Project/blob/main/README.md#calculate-the-chromatic-adaptation-transform-cat-matrix)
 

# Shader processing pipeline

```mermaid
flowchart TD
    subgraph handheld["Handheld screen color space"]
        raw["Input: Raw RGB"] -->|"1. Source EOTF"| linear["Linear RGB"]
        linear -->|"2. RGB to XYZ"| xyz["CIE XYZ tristimulus values"]
        xyz -->|"3. Add measured black XYZ"| withBlack["Handheld CIE XYZ tristimulus values"]
    end

    subgraph post["(Optional) Post processing"]
        mode{"4. Chromatic adaptation?"}
        off["Keep XYZ unchanged"]
        full["CIECAT16"]
        partial["CIECAM16"]
    end

    subgraph framebuffer["Framebuffer colorspace"]
        outputXYZ["CIE XYZ for output conversion"] -->|"5. XYZ to RGB"| outputLinear["Linear RGB"]
        outputLinear -->|"6. Framebuffer OETF"| output["Output: Raw RGB"]
    end

    withBlack --> mode
    mode -->|"OFF"| off
    mode -->|"Full"| full
    mode -->|"Partial"| partial
    full --> outputXYZ
    off --> outputXYZ
    partial --> outputXYZ
```

1. **Decode the source RGB:** Apply the source EOTF to convert encoded RGB values to linear RGB.
2. **Convert linear RGB to CIE XYZ:** Use the source display's color characteristics to determine the corresponding CIE XYZ tristimulus values. These values identify a color independently of the display's color space.
3. **Add the measured black level:** Add the source display's measured black XYZ. For a transmissive LCD, this accounts for backlight leakage when displaying black. For a reflective LCD, it accounts for the light the panel still reflects when displaying black under the specified illuminant.
4. **Optionally white-balance toward D65:** Use CIECAT16 for full adaptation or CIECAM16 for partial adaptation. Shifting the white point reduces fidelity to the original display, but it can make the image look more pleasing or reduce the panel-to-panel color casts of the "screen lottery." With adaptation off, XYZ is unchanged.
5. **Convert CIE XYZ to destination linear RGB:** Express the XYZ values as linear RGB in the color space the framebuffer is interpreted in, rather than the monitor's color space.
6. **Encode the destination RGB:** Apply the framebuffer's encoding curve (labeled OETF in the diagram) to get the RGB values the shader writes.

> [!NOTE]
> **INFO: Transfer functions.** In this pipeline:
> - **EOTF (electro-optical transfer function):** Raw/Encoded RGB → linear RGB.
> - **OETF (opto-electronic transfer function):** Linear RGB → raw/encoded RGB.
>
> You may see these curves called **transfer functions**, **gamma curves** (or just **gamma**), or **tone response curves (TRCs)**. These terms overlap but aren't exact synonyms: *transfer function* doesn't specify a direction, *gamma* strictly refers to the exponent of a power-law curve, and *TRC* is common in color profiles, where it typically describes the decoding curve.

> [!IMPORTANT]
> **Match the framebuffer, not the monitor.** The shader must target the color space of the framebuffer, not the color space of the destination monitor. For example, on macOS, the framebuffer is interpreted as sRGB (whether it uses the sRGB gamma curve or gamma 2.2 still needs to be verified), even if the display targets the Display P3 color space. This is very important because targeting the wrong framebuffer color space will produce wrong colors.


# Spectral Power Distribution (SPD)

## Definition

A **Spectral Power Distribution (SPD)** describes the amount of optical power present at each wavelength in the visible spectrum (≈ 380–780 nm).
It is a wavelength-resolved description of light and represents the most complete physical characterization of a color stimulus.

<img width="1552" height="534" alt="spd_w" src="https://github.com/user-attachments/assets/458ee8e3-ed55-4de7-9ba7-39d455856d8e" />

## From SPD to CIE XYZ

Human color perception is commonly modeled using the **CIE 1931 color matching functions** $`\overline{x}(\lambda),\overline{y}(\lambda),\overline{z}(\lambda)`$.

Given an SPD $`S(\lambda)`$, the corresponding **CIE XYZ tristimulus values** are obtained by:

$`X = k \displaystyle\int_{\lambda_{\min}}^{\lambda_{\max}} S(\lambda)\,\overline{x}(\lambda)\,d\lambda`$

$`Y = k \displaystyle\int_{\lambda_{\min}}^{\lambda_{\max}} S(\lambda)\,\overline{y}(\lambda)\,d\lambda`$

$`Z = k \displaystyle\int_{\lambda_{\min}}^{\lambda_{\max}} S(\lambda)\,\overline{z}(\lambda)\,d\lambda`$

where:

- $`\lambda`$ is the wavelength
- $`S(\lambda)`$ is the spectral power distribution
- $`k`$ is a normalization constant (often chosen so that $`Y=1`$ or $`Y=100`$)

These XYZ values are the basis for all subsequent colorimetric operations (e.g. chromaticity, RGB conversion, gamut mapping).

## Emissive Displays

Modern displays are emissive: each pixel emits light with its own SPD.

Example of SPD taken from measurements of the Game Boy Micro:

<table>
  <tr>
    <td><img width="1553" height="536" alt="red SPD" src="https://github.com/user-attachments/assets/894a46dc-437d-4877-b76b-76234644d839" /> $SPD_{red}$ </td>
    <td><img width="1555" height="534" alt="green SPD" src="https://github.com/user-attachments/assets/b68a4d60-5537-4b9a-a881-f05da41ba176" /> $SPD_{green}$ </td>
  </tr>
  <tr>
    <td><img width="1553" height="535" alt="blue SPD" src="https://github.com/user-attachments/assets/f9c97410-367e-4953-9bd9-4051a968f3e8" /> $SPD_{blue}$ </td>
    <td><img width="1552" height="534" alt="white SPD" src="https://github.com/user-attachments/assets/458ee8e3-ed55-4de7-9ba7-39d455856d8e" /> $SPD_{white} = SPD_{red} + SPD_{green} + SPD_{blue}$ </td>
  </tr>
</table>

For emissive systems:

- The SPD is fixed by the display hardware
- The emitted light directly reaches the observer
- Once the SPD is integrated into XYZ, no further spectral information is required

For this reason, **CIE XYZ coordinates are generally sufficient to model emissive displays** for color reproduction purposes.

## Reflective Displays

Old handheld consoles commonly used reflective or transflective LCDs.
These displays do not emit light: they modulate and reflect the incident illumination.
The resulting SPD is:

$`S_{out}(\lambda) = S_{illuminant}(\lambda) \cdot R_{display}(\lambda)`$

where:

- $`S_{illuminant}(\lambda)`$ is the SPD of the ambient light
- $`R_{display}(\lambda)`$ is the spectral reflectance of the display

> The following GIF [6] shows a 560 nm-normalized SPD of a CIE D illuminant (blue area) as a function of color temperature (red curve).
> The same principle applies to reflective displays: the effective SPD of the display changes with the SPD of the incident illuminant. In other words, a reflective display does not have a fixed SPD — it is spectrally shaped by the light that illuminates it.
> ![CIE_illuminants_D_and_blackbody_small](https://github.com/user-attachments/assets/6392a2c4-a622-4f3f-b212-2d53c0d1ed18)


In this case:

- The **illuminant is an essential part** of the color formation
- **Different illuminants produce different XYZ values from the same display**
- **A single set of XYZ coordinates cannot fully describe the system**

To accurately model a reflective display, the full SPD (or spectral reflectance) must be retained until the final observer-dependent integration step.

## Relevance to This Project

This project reproduces the colors of emissive/reflective handheld displays on modern emissive screens.

This requires:

- Modeling the original color generation in the spectral domain
- Converting a reflective, illuminant-dependent SPD into an emitted SPD
- Only then reducing the result to XYZ for rendering on modern hardware

Using XYZ alone is sufficient for emissive displays, but insufficient to accurately model reflective displays without prior spectral reconstruction.

## Key Takeaway

- SPD → XYZ is the fundamental bridge between physics and colorimetry
- XYZ is enough for emissive displays
- **Reflective displays require spectral modeling before XYZ conversion**




# Colorspace conversion Math

## Calculate RGB => CIE XYZ conversion matrix

Given the chromaticity coordinates of an RGB system $`(x_{r}, y_{r})`$ , $`(x_{g}, y_{g})`$ and $`(x_{b}, y_{b})`$ using the CIE xyY colorspace and its reference white $`(X_{w}, Y_{w}, Z_{w})`$ using the CIE XYZ colorspace, here is the method to compute the 3 × 3 matrix for converting RGB to CIE XYZ:

$`
\begin{equation}
    \begin{bmatrix}
        X \\ Y \\ Z
    \end{bmatrix}
    =
    \begin{bmatrix}
        M
    \end{bmatrix}
    \begin{bmatrix}
        R \\ G \\ B
    \end{bmatrix}
\end{equation}
`$

where $`M`$ is

$`
\begin{equation}
    \begin{bmatrix}
        M
    \end{bmatrix}
    =
    \begin{bmatrix}
        S_{r}X_{r} & S_{g}X_{g} & S_{b}X_{b} \\
        S_{r}Y_{r} & S_{g}Y_{g} & S_{b}Y_{b} \\
        S_{r}Z_{r} & S_{g}Z_{g} & S_{b}Z_{b} \\
    \end{bmatrix}
\end{equation}
`$

the scaling factors $`(S_{r}, S_{g}, S_{b})`$ are

$`
\begin{equation}
    \begin{bmatrix}
        S_{r} \\ S_{g} \\ S_{b}
    \end{bmatrix}
    =
    \begin{bmatrix}
        X_{r} & X_{g} & X_{b} \\
        Y_{r} & Y_{g} & Y_{b} \\
        Z_{r} & Z_{g} & Z_{b} \\
    \end{bmatrix}
    ^{-1}
    \begin{bmatrix}
        X_{w} \\ Y_{w} \\ Z_{w}
    \end{bmatrix}
\end{equation}
`$

and XYZ values are

$`
\begin{align}
    & X_{r} = \frac{x_{r}}{y_{r}} &
    & Y_{r} = 1 &
    & Z_{r} = \frac{1-x_{r}-y_{r}}{y_{r}}
\end{align}
`$

$`
\begin{align}
    & X_{g} = \frac{x_{g}}{y_{g}} &
    & Y_{g} = 1 &
    & Z_{g} = \frac{1-x_{g}-y_{g}}{y_{g}}
\end{align}
`$

$`
\begin{align}
    & X_{b} = \frac{x_{b}}{y_{b}} &
    & Y_{b} = 1 &
    & Z_{b} = \frac{1-x_{b}-y_{b}}{y_{b}}
\end{align}
`$

$`
\begin{align}
    & X_{w} = \frac{x_{w}}{y_{w}} &
    & Y_{w} = 1 &
    & Z_{w} = \frac{1-x_{w}-y_{w}}{y_{w}}
\end{align}
`$

> [!NOTE]
> Given CIE xyY coordinates, CIE XYZ coordinates are:
> 
> $` X = \frac{x}{y}Y `$
> 
> $` Z = \frac{1-x-y}{y}Y `$

## Calculate the Chromatic Adaptation Transform (CAT) Matrix

Chromatic adaptation is an optional operation. It is used only when the target white point or viewing conditions are intentionally changed.

When a chromatic adaptation is intentionally required, the corresponding XYZ values can be calculated with the following equation:

$`
\begin{equation}
    \begin{bmatrix}
        X_{D} \\ Y_{D} \\ Z_{D}
    \end{bmatrix}
    =
    \begin{bmatrix}
        M_{A}
    \end{bmatrix}
    \begin{bmatrix}
        X_{S} \\ Y_{S} \\ Z_{S}
    \end{bmatrix}
\end{equation}
`$

$`
\begin{equation}
    M_{A}
    =
    \begin{bmatrix}
        M_{CAT}
    \end{bmatrix}^{-1}
    \begin{bmatrix}
        L_{WD} / L_{WS} & 0 & 0 \\
        0 & M_{WD} / M_{WS} & 0 \\
        0 & 0 & S_{WD} / S_{WS} \\
    \end{bmatrix}
    \begin{bmatrix}
        M_{CAT}
    \end{bmatrix}
\end{equation}
`$

$`
\begin{equation}
    \begin{bmatrix}
        L_{WS} \\ M_{WS} \\ S_{WS}
    \end{bmatrix}
    =
    M_{CAT}
    \begin{bmatrix}
        X_{WS} \\ Y_{WS} \\ Z_{WS}
    \end{bmatrix}
\end{equation}
`$

$`
\begin{equation}
    \begin{bmatrix}
        L_{WD} \\ M_{WD} \\ S_{WD}
    \end{bmatrix}
    =
    M_{CAT}
    \begin{bmatrix}
        X_{WD} \\ Y_{WD} \\ Z_{WD}
    \end{bmatrix}
\end{equation}
`$

The matrices below are 3 × 3 chromatic adaptation transforms that can be used as $`M_{CAT}`$. Common choices include:


#### Bradford matrix (de-facto standard)
$`
\begin{equation}
    \begin{bmatrix}
        M_{BF}
    \end{bmatrix}
    =
    \begin{bmatrix}
         0.8951 &  0.2664 & -0.1614 \\
        -0.7502 &  1.7135 &  0.0367 \\
         0.0389 & -0.0685 &  1.0296 \\
    \end{bmatrix}
\end{equation}
`$

#### CAT02 matrix (used by CIECAM02)

$`
\begin{equation}
    \begin{bmatrix}
        M_{CIECAT02}
    \end{bmatrix}
    =
    \begin{bmatrix}
         0.7328 & 0.4296 & -0.1624 \\
        -0.7036 & 1.6975 &  0.0061 \\
         0.0030 & 0.0136 &  0.9834 \\
    \end{bmatrix}
\end{equation}
`$

#### CAT16 matrix (used by CAM16 and CIECAM16)

$`
\begin{equation}
    \begin{bmatrix}
        M_{CIECAT16}
    \end{bmatrix}
    =
    \begin{bmatrix}
         0.401288 & 0.650173 & -0.051461 \\
        -0.250268 & 1.204414 &  0.045854 \\
        -0.002079 & 0.048952 &  0.953127 \\
    \end{bmatrix}
\end{equation}
`$

> [!NOTE]
> CIECAM02 and CIECAM16 are complete colour appearance models, not just 3 × 3 matrices. They include a chromatic adaptation stage together with viewing-condition parameters and equations for perceptual attribute correlates. Using CIECAT02 or CIECAT16 in the matrix above does not implement the complete CIECAM02 or CIECAM16 model.

### Application in this project

Measurements of handheld displays are made in total darkness, without external ambient light, to isolate the display emission. The measured emission can then be preserved as-is, or transformed when the aim is to represent different viewing conditions or compare different panels.

The appropriate treatment depends on the goal of the simulation. The cases below distinguish faithful reproduction of a selected panel, simulation of its appearance under a specified viewing condition, and normalisation of several panels to a common white point.

#### Faithful reproduction

Suppose that panel A must be reproduced faithfully:

| | Original panel A | Faithful reproduction of panel A |
| --- | --- | --- |
| Viewing conditions | Any chosen ambient environment, for example a room lit by daylight | The same ambient environment as the original panel |
| Chromatic adaptation | The observer adapts naturally to the ambient light | None; the measured stimulus is preserved |
| Result | The observer sees panel A as it naturally appears in that environment | The reproduced panel emits panel A's measured stimulus; any change in perceived colour caused by the ambient light occurs naturally, as for the original |


#### Simulating a daylight viewing condition

This is a different use case. Suppose the target is the appearance of the console at midday, under daylight approximated by D65. The original console can be viewed directly in daylight, without a CAT, because the observer naturally adapts to the daylight. To approximate the same chromatic-adaptation effect when viewing the measured stimulus in a dark room, apply CIECAT16 from the measured white point towards D65:

| | Console original | Adapted stimulus in a dark room |
| --- | --- | --- |
| Viewing conditions | Daylight at midday, approximated by D65 | No ambient light |
| Chromatic adaptation | No CAT; the observer adapts naturally to daylight | CIECAT16 from the measured white point towards D65 |
| Result | Appearance of the console at midday | Similar target appearance, achieved by adapting the emitted stimulus in advance |

#### Screen lottery: white-point normalisation

This is another different use case. The aim is to compare several panels after removing their white-point differences, not to reproduce each panel faithfully:

```
panel A measured in darkness -> CIECAT16 -> common white
panel B measured in darkness -> CIECAT16 -> common white
```

All panels should be compared under the same controlled ambient conditions. The result is useful for comparison, but it intentionally alters the output of each panel and must remain an explicit, optional mode.

## Calculate gamma of the primaries from the greyscale (for emissive displays)

> [!WARNING]
> this section is a draft

> [!IMPORTANT]
> Using only the greyscale gamma curve is not enough to get accurate results. To make things clear, think the greyscale gamma as the mean between the red gamma (γR), the green gamma (γG) and the blue gamma (γB) (this is an oversemplification, this is not actually a mean). You can have a greyscale gamma of 2.2 which seems great but this can be the results of both (γR = 2.2, γG = 2.2, γB = 2.2) and (γR = 2.9, γG = 2.2, γB = 1.5) which leads to completely different colors.

In emissive displays you can sum XYZ coordinates of the primaries.

e.g.
$`
\begin{equation}
    \begin{bmatrix}
      X_{red} \\
      Y_{red} \\
      Z_{red} \\
    \end{bmatrix}
    +
    \begin{bmatrix}
      X_{green} \\
      Y_{green} \\
      Z_{green} \\
    \end{bmatrix}
    =
    \begin{bmatrix}
      X_{yellow} \\
      Y_{yellow} \\
      Z_{yellow} \\
    \end{bmatrix}
\end{equation}
`$

e.g.
$`
\begin{equation}
    \begin{bmatrix}
      X_{red} \\
      Y_{red} \\
      Z_{red} \\
    \end{bmatrix}
    +
    \begin{bmatrix}
      X_{green} \\
      Y_{green} \\
      Z_{green} \\
    \end{bmatrix}
    +
    \begin{bmatrix}
      X_{blue} \\
      Y_{blue} \\
      Z_{blue} \\
    \end{bmatrix}
    =
    \begin{bmatrix}
      X_{white} \\
      Y_{white} \\
      Z_{white} \\
    \end{bmatrix}
\end{equation}
`$

XYZ coordinates of the primaries, XYZ coordinates of a grey color at position x in [0.0, 1.0] where 0.0 is black and 1.0 is white:

Solve the system of three equations to find the scaling factors ($S_{r}$, $S_{g}$, $S_{b}$):

$`
\begin{equation}
    \begin{cases}
      S_{r} X_{r} + S_{g} X_{g} + S_{b} X_{b} = X_{grey}(x) \\
      S_{r} Y_{r} + S_{g} Y_{g} + S_{b} Y_{b} = Y_{grey}(x) \\
      S_{r} Z_{r} + S_{g} Z_{g} + S_{b} Z_{b} = Z_{grey}(x) \\
    \end{cases}
\end{equation}
`$

We can rewrite the system of equations using matrices:

$`
\begin{equation}
    \begin{bmatrix}
      X_{r} & X_{g} & X_{b} \\
      Y_{r} & Y_{g} & Y_{b} \\
      Z_{r} & Z_{g} & Z_{b} \\
    \end{bmatrix}
    \begin{bmatrix}
      S_{r} \\
      S_{g} \\
      S_{b} \\
    \end{bmatrix}
    =
    \begin{bmatrix}
        X_{grey}(x) \\
        Y_{grey}(x) \\
        Z_{grey}(x) \\
    \end{bmatrix}
\end{equation}
`$

$`
\begin{equation}
    \begin{bmatrix}
      S_{r} \\
      S_{g} \\
      S_{b} \\
    \end{bmatrix}
    =
    \begin{bmatrix}
      X_{r} & X_{g} & X_{b} \\
      Y_{r} & Y_{g} & Y_{b} \\
      Z_{r} & Z_{g} & Z_{b} \\
    \end{bmatrix}^{-1}
    \begin{bmatrix}
        X_{grey}(x) \\
        Y_{grey}(x) \\
        Z_{grey}(x) \\
    \end{bmatrix}
\end{equation}
`$

$`
\begin{align}
    & \gamma_{r}(x) = \log_{x}(S_{r}) &
    & \gamma_{g}(x) = \log_{x}(S_{g}) &
    & \gamma_{b}(x) = \log_{x}(S_{b}) &
\end{align}
`$


# External links
1. HDTVTest channel: https://www.youtube.com/@hdtvtest
2. CIELUV: https://en.wikipedia.org/wiki/CIELUV
3. LMS colour space and chromatic adaptation matrices (including Bradford, CIECAT02 and CIECAT16):
    - LMS colour space: https://en.wikipedia.org/wiki/LMS_color_space
    - CIECAM02: https://en.wikipedia.org/wiki/CIECAM02
4. Colour Science for Python: https://github.com/colour-science/colour, including CIECAT16 and CIECAM16
5. Colour space conversions: http://brucelindbloom.com/index.html
6. Standard illuminant: https://en.wikipedia.org/wiki/Standard_illuminant
