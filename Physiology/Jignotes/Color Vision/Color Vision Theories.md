---
status: pending
tags: []
subject: Physiology
topic: Color Vision
up: 1439
---
# Color Vision Theories

### Basic Attributes of Color Vision
Visual perception of color relies on three fundamental attributes:
*   **Hue**: The actual distinct color perceived by the eye.
*   **Intensity**: The brightness or strength of the color.
*   **Saturation**: The degree to which the color is free from dilution with white light.

The human eye relies on three **primary colors** corresponding to specific light wavelengths:
1.  **Red light**: Wavelength of 723–647 nm.
2.  **Green light**: Wavelength of 575–492 nm.
3.  **Blue light**: Wavelength of 492–450 nm.

Mixing these three primary colors in proper proportions produces the sensation of white, any spectral color, or extraspectral colors such as purple. Furthermore, color perception is highly contextual; the color of an object is heavily influenced by the color of other objects in the visual field and background illumination. 

> [!warning] Diagram Alert
> diagram showing the overlap of red green and blue primary colors forming white light in the center

### Theories of Color Vision
There are two primary physiological theories that explain how the human eye and brain process color: the **Retinal theory** and the **Neural theory**. 

*(Note: While the provided sources identify the two main theories of color vision by name, they do not elaborate on their detailed mechanisms. The specific physiological mechanisms detailed below include information from outside of the given sources, and you may want to independently verify that information.)*

**1. Retinal Theory (also known as the Young-Helmholtz Theory or Trichromatic Theory)**
*   **Core Concept**: Color vision originates at the receptor level based on the presence of three specific types of cones in the [[retina]], each most sensitive to one of the primary colors.
*   **Mechanism**:
    *   **Red-sensitive cones** (L-cones, long-wavelength)
    *   **Green-sensitive cones** (M-cones, middle-wavelength)
    *   **Blue-sensitive cones** (S-cones, short-wavelength)
*   **Interpretation**: The brain interprets different colors by analyzing the *ratio of stimulation* among these three cone types. For example, equal stimulation of all three cone types yields the perception of white light.

**2. Neural Theory (also known as the Opponent Theory or Opponent-Process Theory)**
*   **Core Concept**: Color perception is controlled by the activity of opposing neural systems. This occurs at the post-receptor neural level (e.g., bipolar cells, ganglion cells, and the [[thalamus]]) rather than at the photoreceptor level itself.
*   **Mechanism**: Sensory signals from the cones are processed in antagonistic pairs:
    *   **Red versus Green**
    *   **Blue versus Yellow**
    *   **Black versus White** (processes brightness/luminance)
*   **Interpretation**: An individual neuron in this visual pathway might be excited by red light but inhibited by green light. This explains why humans cannot perceive a "reddish-green" color and accounts for the phenomenon of complementary afterimages (e.g., staring at a red image and then seeing a green afterimage when looking at a white wall).

### [[Color Blindness]] and Color Deficits
Abnormal color vision is an inherited condition. Red-green color blindness is inherited as an X-linked recessive trait, affecting roughly 8% of white males and 0.4% of white females. Females typically only show the defect if both X chromosomes contain the abnormal gene, but they act as carriers, passing it to half of their sons. 

| Classification | Definition | Mechanism |
| :--- | :--- | :--- |
| **Trichromats** | Individuals with normal color vision | Possess all three functional cone systems. |
| **Dichromats** | Individuals missing one functional cone system | Must match their color spectrum by mixing only *two* primary colors. |
| **Monochromats** | Individuals missing two functional cone systems | Match color spectrum by varying the intensity of only *one* primary color. |

#### Specific Cone Defects
*   **Protanopia**: Defect or absence of the red cone system.
*   **Deuteranopia**: Defect or absence of the green cone system.
*   **Tritanopia**: Defect or absence of the blue cone system (this form is rare and shows no sexual selectivity).
*   **Anomalous trichromats**: Individuals who possess all three cone systems, but have a shifted spectral sensitivity in either their red-sensitive or green-sensitive pigment.

> **Mnemonic for Color Deficits:**
> *Think of the standard RGB (Red, Green, Blue) sequence:*
> **P**rotanopia = **P**rimary/1st color (**Red defect**)
> **D**euteranopia = **D**uo/2nd color (**Green defect**)
> **T**ritanopia = **T**ri/3rd color (**Blue defect**)

### Clinical Assessment of Color Vision
To diagnose color blindness and map the extent of color weakness, several standardized clinical tests are utilized:
1.  **Ishihara charts**: Plates consisting of colored spots arranged on a background of similarly shaped colored spots. The figures are designed using colors that intentionally look identical to the background for an individual who is color-blind.
2.  **[[Edridge-Green Lantern test]]**.
3.  **Holmgren's wool matching test**.


---

```dataviewjs
const current = dv.current();

if (current.file.folder.toLowerCase().includes("template")) {
    dv.paragraph("❄️ *Template View: Navigation disabled.*");
} else {
    const upValue = parseFloat(current.up);
    if (!isNaN(upValue)) {
        const subjectFolder = current.file.folder.split("/")[0];
        const series = dv.pages(`"${subjectFolder}"`)
            .where(p => p.up !== undefined && !isNaN(parseFloat(p.up)))
            .sort(p => parseFloat(p.up), 'asc');

        const currentIndex = series.findIndex(p => p.file.path === current.file.path);
        const prevPage = currentIndex > 0 ? series[currentIndex - 1] : null;
        const nextPage = currentIndex < series.length - 1 ? series[currentIndex + 1] : null;

        let nav = "---\n**";
        if (prevPage) {
            nav += `← [[${prevPage.file.path}|${prevPage.up}. ${prevPage.file.name}]]`;
        } else {
            nav += `⏺ Start of Subject`;
        }
        nav += "** &emsp; | &emsp; **";
        if (nextPage) {
            nav += `[[${nextPage.file.path}|${nextPage.up}. ${nextPage.file.name}]] →`;
        } else {
            nav += `End of Subject ⏺`;
        }
        nav += "**";
        dv.paragraph(nav);
    } else {
        dv.paragraph("ℹ️ *Enter a decimal or integer in the 'up' property to enable navigation.*");
    }
}
```
---
