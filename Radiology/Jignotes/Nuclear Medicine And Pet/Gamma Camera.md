---
status: pending
tags: []
subject: Radiology
topic: Nuclear Medicine And Pet
up: 193
---

# Gamma Camera

# Gamma Camera (Anger Camera)

The Gamma Camera, originally designed by Hal O. Anger in 1950, is the fundamental imaging device used in Nuclear Medicine. It produces a two-dimensional planar image of a three-dimensional distribution of a radiopharmaceutical (most commonly Technetium-99m, which emits 140 keV gamma rays) within the patient. 

### **Basic Principle**
A radioactive tracer is injected intravenously and concentrates in the target organ. As the tracer decays, it emits gamma photons. The gamma camera detects these photons and converts them into light, which is then translated into an amplified electrical signal to construct a diagnostic image.

***Mnemonic to remember the sequence of components:*** 
*Can Scientists Please Provide Clear Diagnoses?*
* **C**ollimator 
* **S**cintillation Crystal
* **P**hotomultiplier Tubes (PMTs)
* **P**ulse Height Analyzer (PHA)
* **C**omputer
* **D**isplay

---

### **Key Components of a Gamma Camera**

#### 1. Multihole Collimator
*   **Structure:** A heavy lead disk, typically 25 mm thick and 400 mm in diameter, containing roughly 20,000 circular or hexagonal holes separated by lead walls called *septa* (0.3 mm thick for Tc-99m).
*   **Function:** Acts as a lens for gamma rays. It only accepts gamma rays traveling perpendicular to the crystal. Photons approaching from non-perpendicular angles (like scattered rays) hit the septa and are absorbed. 

#### 2. Scintillation Crystal
*   **Material:** Thallium-activated Sodium Iodide, or *NaI(Tl)*.
*   **Dimensions:** Typically a single, large circular crystal about 500 mm in diameter and 9 to 12 mm thick. 
*   **Function:** Absorbs the gamma rays (up to 90% of Tc-99m gamma rays via the photoelectric effect) and converts them into flashes of visible and ultraviolet light. One 140 keV photon produces about 5,000 light photons. 
*   **Properties:** Highly fragile and hygroscopic (absorbs moisture), so it must be hermetically sealed in an aluminum cylinder with a transparent face towards the photomultiplier tubes. 

#### 3. Photomultiplier Tubes (PMTs)
*   **Structure:** An array of evacuated glass tubes (usually around 91 PMTs) coupled to the crystal via a Lucite light pipe to prevent light loss. 
*   **Function:** Converts the light flashes into electrons via a photocathode (1 electron per 5-10 light photons). These electrons are then accelerated through a series of dynodes, multiplying them exponentially to create a measurable voltage pulse (charge). 
*   **Positioning Logic:** The PMT closest to the scintillation event receives the most light and produces the largest pulse. A positioning and summing circuit calculates the exact X and Y coordinates of the event based on the relative amplitudes of signals from all PMTs. 

#### 4. Pulse Height Analyzer (PHA)
*   **Function:** Acts as an energy discriminator. It evaluates the Z pulse (total energy signal) and only accepts pulses that fall within a highly specific energy window. 
*   **Tc-99m Window:** Centered around 140 keV (typically a 20% window, from 126 to 154 keV). 
*   **Significance:** Discards low-energy scatter photons (Compton scatter from the patient or crystal) to prevent image blurring and degradation. 

#### 5. Computer and Display
*   **Function:** An Analog-to-Digital Converter (ADC) digitizes the accepted pulses. The computer maps the valid X and Y coordinates onto a digital matrix (e.g., 128 x 128 pixels).
*   **Image Formation:** As counts accumulate, the brightness of each pixel increases in proportion to the number of gamma rays originating from that specific location in the patient. 

---

### **Types of Collimators**

Different clinical scenarios require different collimator geometries to balance spatial resolution, sensitivity, and Field of View (FOV).

| Collimator Type | Structural Characteristics | Clinical Application & Image Output |
| --- | --- | --- |
| **Parallel Hole** | Thousands of parallel holes.<br>Septal thickness varies (LEAP, LEHR, etc.). | **Routine Imaging:** Produces a 1:1 true-size image. Most commonly used. |
| **Pinhole** | Cone-shaped lead with a single tiny hole at the apex. | **Thyroid / Small Joints:** Gives a highly magnified, inverted image of superficial organs. High resolution but low sensitivity (<1%). |
| **Converging** | Holes angle inwards, converging to a focal point. | **Pediatrics / Small Organs:** Magnifies the image but reduces the FOV. |
| **Diverging** | Holes angle outwards, diverging away from the crystal. | **Large Organs (e.g., Lungs):** Minifies the image to fit a large organ onto a smaller crystal. Increases FOV. |

---

### **Pulse Height Spectrum of NaI(Tl) with Tc-99m**

When viewing the energy spectrum detected by the PHA, several distinct peaks appear rather than a single 140 keV line, due to various interactions:

1.  **Photopeak (140 keV):** The main peak where the incident gamma ray is completely absorbed by the crystal via the photoelectric effect. This is the only peak used for image formation. 
2.  **Escape Peak (~112 keV):** Occurs when the gamma ray knocks out a K-shell electron from an Iodine atom in the crystal, and the resulting characteristic X-ray (28 keV) escapes the crystal. (140 - 28 = 112 keV).
3.  **Lead X-ray Peak (70-90 keV):** Caused by primary gamma rays striking the lead collimator or shielding, producing secondary lead characteristic X-rays.
4.  **Compton Tail (0-50 keV):** A broad, low-energy hump caused by partial energy deposition from Compton recoil electrons inside the crystal or patient.

---

### **Imaging Modalities Using the Gamma Camera**

#### Dynamic Imaging
The gamma camera can capture a rapid series of frames over time to study the physiological function of an organ. 
*   **Examples:** Renograms (kidney excretion), MUGA scans (Multigated Acquisition for cardiac cycle and ventricular ejection fraction, taking 20-30 points per cardiac cycle).

#### Planar Scintigraphy vs. SPECT
While the standard Gamma Camera produces flat, 2D planar images, rotating the camera around the patient produces 3D tomographic slices, known as SPECT (Single Photon Emission Computed Tomography).

| Feature | Planar Scintigraphy | SPECT |
| --- | --- | --- |
| **Imaging Planes** | Uniplanar (2D projection) | Multiplanar (3D cross-sectional) |
| **Number of Gamma Cameras** | Single stationary head | Multiple rotating heads (typically 2 or 3) |
| **Spatial Resolution** | Poor (structures superimpose) | Good (eliminates overlying tissue) |
| **Sensitivity & Contrast** | Low | High |
| **Clinical Uses** | Routine bone scans, Thyroid imaging | Brain perfusion, Myocardial viability, Deep tumors |

*Reference Note: SPECT requires 60-120 views (e.g., rotating 360 degrees and stopping every 6 degrees) to mathematically reconstruct a 3D matrix, vastly improving image contrast at the cost of longer acquisition times.*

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
