---
status: pending
tags: []
subject: Radiology
topic: Ct Scan
up: 48
---

# CT Scan

# Computed Tomography (CT) Scan: Physics, Principles, and Indications

## 1. Core Physics and Basic Principles

Computed Tomography (CT), pioneered by Sir Godfrey Hounsfield and Allan Cormack (awarded the Nobel Prize in 1979), revolutionized medical imaging. The basic principle relies on the **linear attenuation of X-rays**. 

As the X-ray tube rotates around the patient, it emits beams that are differentially attenuated by various body tissues based on their mass density and effective atomic number. Detectors on the opposite side measure the transmitted radiation. The computer uses complex mathematical algorithms (like Filtered Back Projection or Iterative Reconstruction) to solve thousands of equations and reconstruct these multiple projections into cross-sectional, transverse images.

## 2. The Hounsfield Unit (HU) Scale

The Hounsfield Unit (HU) is a numerical value assigned to tissues based on their degree of X-ray attenuation relative to water. The human eye cannot distinguish the minute attenuation differences, so these numerical values are mapped to a grayscale. 

*Formula:* **HU = 1000 x (μ_tissue - μ_water) / μ_water**
*(Where μ is the linear attenuation coefficient)*

**Mnemonic to remember HU densities from darkest to brightest:** 
*Air Floats While Muscle & Blood Create Bone*

| Tissue Type | Hounsfield Unit (HU) Value | Visual Appearance on CT |
| :--- | :--- | :--- |
| <ul><li>**Air**</li></ul> | <ul><li>-1000</li></ul> | <ul><li>Black (Hypodense)</li></ul> |
| <ul><li>**Fat**</li></ul> | <ul><li>-50 to -100</li></ul> | <ul><li>Dark Gray</li></ul> |
| <ul><li>**Water / CSF**</li></ul> | <ul><li>0 to 15</li></ul> | <ul><li>Gray</li></ul> |
| <ul><li>**Muscle**</li></ul> | <ul><li>10 to 40</li></ul> | <ul><li>Light Gray</li></ul> |
| <ul><li>**Blood (Acute Hemorrhage)**</li></ul> | <ul><li>~60 to 80</li></ul> | <ul><li>Light Gray to White</li></ul> |
| <ul><li>**Contrast Media (Iodine)**</li></ul> | <ul><li>~130</li></ul> | <ul><li>White (Hyperdense)</li></ul> |
| <ul><li>**Bone / Calcification**</li></ul> | <ul><li>+400 to +1000</li></ul> | <ul><li>Bright White</li></ul> |

*Note: Water is the baseline at 0 HU. Anything with a higher HU appears progressively whiter (hyperdense), and anything lower appears progressively blacker (hypodense).*

## 3. Generations of CT Scanners

The evolution of CT technology has primarily focused on reducing scan time and simplifying mechanical motion.

| Generation | Geometry & Motion | Key Characteristics & Innovations |
| :--- | :--- | :--- |
| <ul><li>**1st Generation**</li></ul> | <ul><li>Pencil Beam<br><li>Translate-Rotate</li></ul> | <ul><li>Used 2 detectors.<br><li>Took ~4.5 minutes per scan.<br><li>Required a water bath for the patient's head.</li></ul> |
| <ul><li>**2nd Generation**</li></ul> | <ul><li>Narrow Fan Beam<br><li>Translate-Rotate</li></ul> | <ul><li>Used a linear array of ~30 detectors.<br><li>Scan time reduced to ~18 seconds per slice.</li></ul> |
| <ul><li>**3rd Generation**</li></ul> | <ul><li>Wide Fan Beam<br><li>Rotate-Rotate</li></ul> | <ul><li>Tube and detector array (>800 detectors) rotate together.<br><li>Eliminated translation motion.<br><li>*Major Flaw:* Highly susceptible to **Ring Artifacts** if a single detector fails.</li></ul> |
| <ul><li>**4th Generation**</li></ul> | <ul><li>Stationary Detector Ring<br><li>Rotating Tube</li></ul> | <ul><li>Features a fixed 360-degree ring of ~4800 detectors.<br><li>Overcame the ring artifact issue of the 3rd generation.</li></ul> |
| <ul><li>**5th Generation**</li></ul> | <ul><li>Electron Beam (EBCT)<br><li>Stationary-Stationary</li></ul> | <ul><li>No moving X-ray tube; an electron gun sweeps a tungsten target.<br><li>Ultrafast scanning (~50 ms) ideal for **Cardiac Imaging**.</li></ul> |
| <ul><li>**6th Generation**</li></ul> | <ul><li>Helical / Spiral CT<br><li>Slip-Ring Technology</li></ul> | <ul><li>**Slip-rings** replaced cables, allowing continuous, unidirectional gantry rotation.<br><li>The patient couch moves continuously during exposure, tracing a helical path.<br><li>Eliminated respiratory misregistration and dramatically reduced scan times.</li></ul> |
| <ul><li>**7th Generation**</li></ul> | <ul><li>Multislice / Multidetector CT (MDCT)</li></ul> | <ul><li>Features multiple parallel rows of detectors (e.g., 16, 64, 320 slices).<br><li>Provides near-isotropic volumetric datasets with phenomenal speed.<br><li>Allows advanced 3D reformats and CT angiography.</li></ul> |
## 4. Key CT Physics Concepts

### Pitch in Helical CT
Pitch determines the relationship between table movement and X-ray beam width, heavily influencing radiation dose and image quality.
*   **Formula:** Pitch = Table movement per 360-degree rotation / Beam collimation (slice thickness).
*   **Pitch = 1:** The X-ray beams perfectly abut each other.
*   **Pitch > 1 (e.g., 1.5):** The table moves faster than the beam width (*underscanning*). This decreases scan time and radiation dose, making it ideal for pediatric patients, but it increases image noise and reduces quality.
*   **Pitch < 1 (e.g., 0.75):** The table moves slower (*overscanning*). This creates overlapping data, improving spatial resolution and image quality, but significantly increases the radiation dose to the patient.

### Windowing
Windowing is the process of manipulating the grayscale to highlight specific tissues.
*   **Window Level (Center):** Set to the average HU of the tissue of interest (determines image brightness).
*   **Window Width:** Determines image contrast. A narrow width provides high contrast between structurally similar tissues (e.g., Brain Window), while a wide width is used to view tissues with vastly varying densities (e.g., Lung Window or Bone Window).

## 5. CT Artifacts and Troubleshooting

**Mnemonic to remember common CT artifacts:** *Most Scanners Bring Real Problems*

| Artifact Type | Cause & Appearance | Solution / Remedy |
| :--- | :--- | :--- |
| <ul><li>**M**otion Artifact</li></ul> | <ul><li>Patient movement (breathing, swallowing, cardiac).<br><li>Appears as ghosting, blurring, or double images.</li></ul> | <ul><li>Use faster scan times (Helical/MDCT).<br><li>ECG gating for cardiac CT.</li></ul> |
| <ul><li>**S**treak Artifact</li></ul> | <ul><li>High-density materials (dental amalgams, surgical clips, bullets) blocking X-rays.<br><li>Appears as bright and dark streaks extending from the object.</li></ul> | <ul><li>Remove external metals.<br><li>Use metal artifact reduction (MAR) software algorithms.</li></ul> |
| <ul><li>**B**eam Hardening</li></ul> | <ul><li>As a polychromatic X-ray beam passes through dense tissue (e.g., base of skull), lower-energy photons are absorbed. The remaining beam becomes "harder" (higher average energy).<br><li>Appears as dark bands or "cupping" near dense bone.</li></ul> | <ul><li>Use **Bow-tie filters** to pre-harden the beam.<br><li>Apply specific correction algorithms.</li></ul> |
| <ul><li>**R**ing Artifact</li></ul> | <ul><li>Miscalibration or failure of a single detector element in 3rd generation (rotate-rotate) scanners.<br><li>Appears as concentric rings on the image.</li></ul> | <ul><li>Recalibrate detectors.<br><li>Hardware replacement if dead.</li></ul> |
| <ul><li>**P**artial Volume Artifact</li></ul> | <ul><li>Occurs when a single voxel contains tissues of varying densities (e.g., bone and soft tissue). The computer averages the HU.<br><li>Appears as blurred edges or loss of structural detail.</li></ul> | <ul><li>Use thinner slice collimation.<br><li>Overlap reconstructions.</li></ul> |

*(Sources for Artifacts:)*

## 6. Radiation Dose Metrics
CT carries a significantly higher radiation burden than plain radiography due to continuous exposure and scattered radiation.
*   **CTDI (CT Dose Index):** Measures the average absorbed radiation dose within a single slice.
*   **DLP (Dose Length Product):** Reflects the total energy absorbed during the entire scan. *Formula: DLP = CTDIvol x Scan Length*.
*   **Effective Dose (Sieverts - Sv):** Measures the biological risk of radiation (stochastic effects like cancer induction). Takes tissue weighting factors into account.

## 7. Clinical Indications for CT Scans

CT is the modality of choice (Investigation of Choice - IOC) for a vast array of emergent and structural pathologies, owing to its rapid acquisition and excellent spatial resolution.

### A. Neuroradiology
*   **Acute Head Trauma & Stroke:** Non-Contrast CT (NCCT) is the absolute gold standard to immediately rule out acute intracranial hemorrhage (which appears hyperdense) or skull vault fractures.
*   **Subarachnoid Hemorrhage (SAH):** NCCT is the first-line investigation to detect acute blood in the basal cisterns.
*   **Infections and Tumors:** Contrast-Enhanced CT (CECT) is utilized if MRI is contraindicated, evaluating ring-enhancing lesions or mass effect.

### B. Cardiothoracic Radiology
*   **High-Resolution CT (HRCT):** Uses very thin slices (1-2 mm) and a high-spatial-frequency (bone) algorithm. It is the definitive test for Interstitial Lung Disease (ILD), early bronchiectasis, and miliary tuberculosis.
*   **CT Pulmonary Angiography (CTPA):** The IOC for suspected Pulmonary Embolism. Scanned during peak contrast enhancement, it accurately demonstrates filling defects in the pulmonary arteries and signs of right ventricular strain.
*   **Aortic Dissection & Aneurysms:** CECT reliably confirms intimal flaps in dissection and details the size/extent of an abdominal or thoracic aortic aneurysm (AAA).

### C. Gastrointestinal & Genitourinary Systems
*   **Acute Appendicitis:** CT features include a dilated appendix (>6 mm), failure of the appendix to fill with contrast, appendicolith, periappendiceal fat stranding, and the "arrow-head" sign (caecal thickening).
*   **Renal/Ureteric Calculi:** NCCT of the Kidney, Ureters, and Bladder (KUB) is the most sensitive test. Almost all stones are radiopaque on CT (except protease inhibitor crystals).
*   **Trauma & Pancreatitis:** CECT accurately detects solid organ lacerations, retroperitoneal hemorrhage, and complications of acute necrotizing pancreatitis (e.g., necrosis, pseudocysts, abscesses).

### D. Musculoskeletal (MSK) System
*   **Complex Fractures & Trauma:** NCCT is the IOC for assessing intricate bony injuries (e.g., facial trauma, pelvic ring fractures, spinal column integrity) where 3D reformats are needed for surgical planning.
*   **Bone Tumors:** Defines cortical destruction and internal calcific/fatty matrices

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
