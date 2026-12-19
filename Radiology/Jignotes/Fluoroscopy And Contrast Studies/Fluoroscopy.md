---
status: pending
tags: []
subject: Radiology
topic: Fluoroscopy And Contrast Studies
up: 219
---

# Fluoroscopy

# Fluoroscopy and Contrast Studies: Comprehensive Medical Notes

**Fluoroscopy** is an imaging modality that provides real-time, moving images of the internal structures of a patient using a fluoroscope. While traditional radiography provides a static, two-dimensional snapshot, fluoroscopy acts as a dynamic "X-ray movie," capturing continuous motion while the X-ray beam is active. 

### Basic Principles of Fluoroscopy
*   **Temporal Resolution:** Fluoroscopy boasts extremely high temporal resolution, capturing images at about 30 frames per second, allowing radiologists to follow anatomical motion in real-time.
*   **Tube Current:** To prevent excessive radiation dose to the patient during prolonged procedures, fluoroscopy operates at a very low tube current (1-5 mA) compared to standard radiography (which can use 100-1000 mA). 
*   **Signal-to-Noise Ratio (SNR):** Because it uses fewer X-ray photons per frame (due to the low mA), fluoroscopic images are statistically inferior and have a lower SNR and contrast resolution than standard radiographs.

---

### The Evolution of Fluoroscopy
*   **Direct Vision Fluoroscopy (Obsolete):** The original technique where X-rays transmitted through the patient hit a Zinc Sulfide (ZnS) scintillation screen, creating faint visible scintillations. Radiologists viewed this directly in a completely dark room wearing red goggles. It is obsolete due to extremely poor light output, high patient radiation doses, and the cumbersome need for dark adaptation.
*   **Image Intensifier (II) Fluoroscopy (Modern):** Replaced direct vision. It utilizes an Image Intensifier tube to electronically amplify the brightness of the image, which is then captured by a video camera and displayed on a television monitor in a normally lit room.

---

### Anatomy of the Image Intensifier (II) Tube

The Image Intensifier is an evacuated glass envelope (vacuum tube) responsible for converting X-ray photons into massively amplified visible light. 

*Mnemonic to remember the sequence of events and components:* 
**I P**refer **F**ast **A**nd **O**utstanding
(**I**nput phosphor ➔ **P**hotocathode ➔ **F**ocusing electrodes ➔ **A**node ➔ **O**utput phosphor)

| Component | Material Composition | Function & Mechanism |
| :--- | :--- | :--- |
| **Input Phosphor** | Cesium Iodide (CsI) | Absorbs X-ray photons and converts them into visible light. CsI is grown in vertical *needle-like crystals*, which pushes light strictly forward, reducing lateral spread and preserving image sharpness. |
| **Photocathode** | Antimony & Cesium (Sb2Cs3) | Coated directly on the inner surface of the input phosphor. It absorbs the visible light and undergoes *photoemission*, releasing electrons. |
| **Focusing Electrodes** | Metallic Plates | Shape and condense the electron beam, focusing it from the large input screen down to the small output screen. |
| **Anode** | Aluminum (Al) coating | Maintained at a massive potential difference (25 kV higher than the photocathode). It rapidly accelerates the electrons toward the output screen. |
| **Output Phosphor** | Zinc Cadmium Sulfide (ZnCdS:Ag) | Absorbs the high-energy electrons and emits a massive amount of *green light* (to which video cameras are highly sensitive). |

---

### Physics of Image Intensification

The primary goal of the II tube is to make the image drastically brighter. The total **Brightness Gain** is achieved via two distinct mechanisms:

**1. Flux Gain:** 
*   This is the ratio of output light photons to input X-ray photons.
*   Because the electrons are accelerated by 25 kV at the anode, they strike the output phosphor with tremendous kinetic energy. A single electron can produce about 1000 light photons. 

**2. Minification Gain:**
*   This is the intensification caused by compressing the image from a large input screen to a very small output screen (typically 25-35 mm).
*   It is calculated as the square of the ratio of the input screen diameter to the output screen diameter. 

*Total Brightness Gain = Flux Gain × Minification Gain*.

---

### Image Quality & Artefacts in Fluoroscopy

Fluoroscopic images are prone to specific artefacts and distortions due to the physical limitations of the II tube. 

*Mnemonic for Fluoroscopy Artefacts:* **V**ery **P**oor **S**ight (**V**eiling glare, **P**incushion, **S**-type)

| Artefact Name | Pathophysiology | Impact on Image |
| :--- | :--- | :--- |
| **Veiling Glare** | Caused by internal scattering of light and electrons within the Image Intensifier tube. | Reduces overall image contrast, making the center of the image artificially brighter than the periphery. |
| **Pincushion Distortion** | Occurs because electrons from a *curved* input screen are being mapped onto a *flat* output screen. | Lines curve outward at the edges; spatial distortion at the periphery of the image. |
| **S-Type Distortion** | Caused by the Earth's magnetic field or local magnetic fields deflecting the path of electrons inside the II tube. | Causes an S-shaped warping of the image (though often negligible in modern clinical imaging). |

*Note on Noise:* Quantum mottle (noise) is prominent due to low X-ray photon counts. It can be reduced by increasing the mA (increasing patient dose) or through **Frame Averaging** (adding successive frames together pixel-by-pixel to cancel out random noise).

---

### Advanced Fluoroscopic Technologies

**1. Automatic Brightness Control (ABC)**
When the fluoroscope moves from a thin anatomical region (e.g., lungs) to a thick region (e.g., abdomen), X-ray attenuation increases, and the image becomes dark. ABC is a feedback circuit that measures the light intensity at the output screen and automatically adjusts the kVp or mA on the X-ray generator to maintain a constant image brightness on the monitor. 

**2. Pulsed Fluoroscopy**
Instead of a continuous beam, the X-ray tube uses a grid-control mechanism to emit short, high-intensity pulses of X-rays. 
*   *Benefits:* Significantly reduces radiation dose to the patient and improves temporal resolution by "freezing" the motion of fast-moving structures (like the heart).

**3. Digital Subtraction Angiography (DSA)**
A specialized fluoroscopic technique used to visualize contrast-filled vessels without distracting background anatomy (e.g., bones).
*   *Mechanism:* A "mask image" (pre-contrast) is acquired and stored. Contrast is injected, and subsequent images are taken. The computer digitally subtracts the mask image from the contrast images, leaving *only* the opacified blood vessels visible. 
*   *Vulnerability:* Highly susceptible to misregistration artefacts if the patient moves (e.g., breathing, peristalsis) between the mask and contrast images. 

---

### Radiation Health and Safety in Fluoroscopy

Fluoroscopy inherently requires extended exposure times (ranging from 1 to 15+ minutes for interventional procedures), meaning both patient and operator are at risk for high radiation doses. Skin entrance doses can range from 10 to 30 mGy/min, and must not exceed 50 mGy/min.

**ALARA (As Low As Reasonably Achievable) Strategies:**
*   **Time:** Keep screening times as short as possible. Use the "Last-Frame-Hold" feature, which freezes the last acquired image on the monitor so it can be studied without generating more X-rays. 
*   **Distance:** Maximize Source-to-Object Distance (SOD). The SOD must never be less than 30 cm in fluoroscopy to prevent excessive skin entrance doses. 
*   **Shielding:** Radiologists and staff *must* wear 0.5 mm lead equivalent aprons, which reduce radiation exposure by a factor of 10. Use leaded glass shields and under-couch lead drapes.
*   **Collimation:** Cone down the X-ray beam to the smallest necessary field of view. This reduces the total tissue irradiated and improves image contrast by reducing scattered radiation.

---

### Common Clinical Contrast Studies Using Fluoroscopy

Fluoroscopy is the backbone of dynamic contrast studies across multiple organ systems.

#### Gastrointestinal System
*   **Barium Swallow:** Evaluates the oropharynx, esophagus, and gastro-esophageal junction. Useful for diagnosing vascular rings, strictures, laryngeal clefts, and tracheo-oesophageal fistulas.
*   **Barium Meal / Follow-Through:** Assesses gastric motility, ulcers, and small bowel transit.
*   **Barium Enema:** Historically the standard for evaluating the colon for diverticulosis, polyps, and fistulas, though currently being superseded by CT.

#### Genitourinary System
*   **Micturating Cystourethrography (MCU):** The most common fluoroscopic study in infants and children. Contrast is instilled into the bladder via a catheter. The patient voids under fluoroscopic visualization to diagnose Vesicoureteric Reflux (VUR) or Posterior Urethral Valves (PUV).
*   **Retrograde Pyelography:** Used by urologists to inject contrast upwards through the ureters via cystoscopy to evaluate ureteric strictures or stones.

#### Cardiopulmonary & Vascular Systems
*   **Diaphragm/Chest Wall Assessment:** Evaluates dynamic chest wall motion, diaphragmatic paralysis, and mediastinal shift (e.g., in obstructive emphysema or foreign body aspiration in children).
*   **Angiography & Interventions:** Used for line placements, pacemakers, TIPS procedures, and embolization.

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
