---
status: pending
tags: []
subject: Radiology
topic: Nuclear Medicine And Pet
up: 191
---

# Principles of Radionuclide Imaging

# Principles of Radionuclide Imaging and Nuclear Medicine

Nuclear medicine utilizes administered radiopharmaceutical substances to target specific organs and evaluate physiological, functional, and metabolic properties from the inside out. This contrasts sharply with standard radiological imaging (like X-ray or CT), which uses external radiation to provide purely anatomical information from the outside in.

## 1. Physics of Radioactivity and Isotopes
Radioactivity is the spontaneous disintegration of unstable atomic nuclei in an attempt to achieve stability, emitting alpha, beta, or gamma radiation in the process. Diagnostic nuclear medicine relies almost exclusively on gamma rays and positron (beta-plus) emissions, as alpha and beta-minus particles deposit high local energy (high LET) and cause intense tissue ionization, making them suitable only for targeted radiotherapy rather than imaging. 

### The Ideal Diagnostic Radiopharmaceutical
An ideal radiopharmaceutical must safely provide high-quality images while minimizing the radiation burden to the patient.

*Mnemonic to remember the ideal properties: **S.H.A.P.E.S.***
*   **S**hort physical half-life: Should be in the range of hours, matching the duration of the examination.
*   **H**igh specific activity: High concentration in the target organ with low general toxicity.
*   **A**ttaches easily: Must tag onto pharmaceutical vehicles at room temperature without altering their natural metabolism.
*   **P**ure gamma emitter: Must avoid alpha and beta-minus emissions to minimize unnecessary radiation dose to the patient.
*   **E**nergy range of 50–300 keV: High enough to exit the patient's body without total absorption, but low enough to be easily collimated and detected (e.g., Technetium-99m at 140 keV is perfect).
*   **S**wiftly eliminated: Readily excreted from the body to reduce the effective half-life.

### Modes of Isotope Production
1.  **Cyclotron:** Accelerates stable nuclei (using protons, deuterons, or alpha particles) in a spiral path using high-frequency magnetic and electric fields. These neutron-deficient isotopes primarily decay via positron emission or electron capture. *Examples include Gallium-67, Fluorine-18, Thallium-201, and Iodine-123*.
2.  **Nuclear Reactor:** Bombards target elements with uncharged neutrons, creating neutron-rich isotopes that generally decay via beta-minus emission. *Examples include Molybdenum-99, Iodine-131, Xenon-133, and Phosphorus-32*.
3.  **Radionuclide Generators:** Used directly in hospitals to extract short-lived isotopes from long-lived parent isotopes. The most vital is the **Technetium Generator**, where parent Molybdenum-99 (half-life 67 hours) decays into daughter Technetium-99m (Tc-99m, half-life 6 hours). Sterile saline is passed through an alumina column, washing out the water-soluble Sodium Pertechnetate while the insoluble Molybdenum remains trapped.

## 2. Planar Scintigraphy and The Gamma Camera
The Gamma Camera (or Anger Camera) detects gamma photons emitted from the patient to create a two-dimensional map of radiotracer distribution. 

### Core Components of the Gamma Camera
*   **Collimator:** A thick lead plate with geometric holes placed closest to the patient. It physically filters out scattered photons not traveling in the correct trajectory, ensuring accurate spatial localization. 
    *   *Parallel hole:* Most common; provides a 1:1 image size.
    *   *Pinhole:* Produces a magnified, inverted image, ideal for small superficial organs like the thyroid.
    *   *Converging/Diverging:* Converging magnifies small organs, while diverging minifies large organs (like lungs) to fit a small detector.
*   **Scintillation Crystal:** Commonly made of Thallium-activated Sodium Iodide (NaI:Tl). It absorbs the incoming 140 keV gamma rays via the photoelectric effect and converts them into flashes of visible light.
*   **Photomultiplier Tubes (PMT):** An array of vacuum tubes behind the crystal. A photocathode converts the light flashes into electrons, which are then multiplied exponentially across a series of dynodes to create a measurable electrical voltage pulse.
*   **Pulse Height Analyzer (PHA):** An electronic window that evaluates the energy of incoming pulses. It selectively accepts pulses corresponding to the primary "photopeak" (e.g., 140 keV ± 10% for Tc-99m) and rejects lower-energy pulses from the "Compton tail" that represent image-degrading scattered radiation.

## 3. Single Photon Emission Computed Tomography (SPECT)
SPECT overcomes the superimposition limitations of planar 2D imaging. 
*   **Mechanism:** The gamma camera rotates 180 or 360 degrees around the patient, stopping at intervals (e.g., every 6 degrees) to acquire multiple projection views.
*   **Image Output:** A computer applies mathematical reconstruction (filtered back projection or iterative reconstruction) to generate 3D cross-sectional slices. 
*   **Trade-offs:** SPECT offers superior image contrast compared to planar imaging but suffers from lower spatial resolution and higher noise because counts must be divided across multiple slices over short acquisition times.

## 4. Positron Emission Tomography (PET)
PET represents the gold standard for functional and metabolic imaging, tracking the in vivo biochemical utilization of substrates. 

*Mnemonic for short-lived PET Isotopes: **F.O.N.C.***
*   **F**luorine-18 (Half-life: 110 minutes).
*   **O**xygen-15 (Half-life: 2 minutes).
*   **N**itrogen-13 (Half-life: 10 minutes).
*   **C**arbon-11 (Half-life: 20 minutes).

### Physics of Annihilation Coincidence Detection (ACD)
PET does not detect positrons directly; it detects the aftermath of their destruction.
1.  A proton-rich isotope emits a positron (antimatter equivalent of an electron).
2.  The positron travels a very short distance (e.g., 2 mm) losing kinetic energy until it collides with a tissue electron.
3.  **Annihilation:** The mass of both particles is entirely converted into energy (E=mc²), emitting exactly two **511 keV gamma photons** traveling in strictly opposite directions (180 degrees apart) to conserve momentum.
4.  **Coincidence Detection:** A full ring of scintillation detectors (e.g., Bismuth Germanate [BGO], LSO, or GSO crystals) surrounds the patient. If two opposing detectors register a 511 keV hit simultaneously, the computer calculates a "Line of Response" (LOR). 
5.  **Electronic Collimation:** Because the LOR mathematically confirms the origin of the event, physical lead collimators are unnecessary, making PET 10 to 20 times more sensitive than SPECT.

### 18-FDG and The Warburg Effect
The absolute workhorse of PET is 18-F Fluorodeoxyglucose (18-FDG), a radioactive glucose analogue. 
*   **The Warburg Effect:** Malignant cells possess upregulated GLUT-1 transporters and predominantly rely on aerobic glycolysis, making them exceptionally glucose-hungry compared to normal cells. 
*   **Metabolic Trapping:** 18-FDG enters the cell and is phosphorylated by hexokinase to FDG-6-phosphate. Unlike normal glucose, it cannot proceed further into the glycolytic pathway and cannot easily diffuse out, effectively trapping the radioactivity within the malignant cells for high-contrast imaging.

### PET-CT: Hybrid Imaging and Artifacts
Modern scanners fuse the functional data of PET with the exquisite anatomical detail of multislice CT in a single gantry. 
*   **Attenuation Correction:** CT maps tissue density, allowing the computer to correct the PET data for photons absorbed by deeper body structures. 
*   **Common Artifacts:** 
    *   *Metallic Artifacts:* Cardiac pacemakers or orthopedic hardware have massive CT density, causing the software to erroneously "over-correct" the PET data, resulting in false-positive "hot spots". 
    *   *Motion Misregistration:* Respiratory movement between the fast CT scan and the slow PET scan can cause organs (like the liver dome) to appear floating or misaligned.
    *   *Dense Contrast:* highly concentrated barium oral contrast in the bowel can artificially elevate HU values (>400), creating false-positive uptake on attenuation-corrected images.

## 5. High-Yield Radiopharmaceuticals and Indications

| Organ System | Radiopharmaceutical Used | Core Clinical Indications |
| --- | --- | --- |
| **Cardiovascular** | <br> • Tl-201 Thallous chloride<br> • Tc-99m Sestamibi / Tetrofosmin<br> • 18-FDG | <br> • Myocardial perfusion imaging (stress vs rest).<br> • Sestamibi yields higher resolution than Thallium.<br> • FDG determines myocardial viability (hibernating myocardium). |
| **Renal/Genitourinary** | <br> • Tc-99m MAG3<br> • Tc-99m DTPA<br> • Tc-99m DMSA | <br> • MAG3: Tubular secretion, renal plasma flow, clearance.<br> • DTPA: Glomerular filtration rate (GFR).<br> • DMSA: Cortical scarring, differential renal function. |
| **Pulmonary** | <br> • Tc-99m MAA (Macroaggregated Albumin)<br> • Xe-133 or Kr-81m gas<br> • Tc-99m DTPA Aerosol | <br> • V/Q Scanning to diagnose Pulmonary Embolism.<br> • MAA reflects perfusion (blocks capillaries).<br> • Gases/Aerosols map ventilation. |
| **Hepatobiliary / GI** | <br> • Tc-99m HIDA (Iminodiacetic acid)<br> • Tc-99m Pertechnetate<br> • Tc-99m Labeled RBCs | <br> • HIDA: Biliary patency, acute cholecystitis.<br> • Pertechnetate: Meckel's diverticulum (ectopic gastric mucosa).<br> • RBCs: Intermittent GI bleeding detection. |
| **Endocrine / Adrenal** | <br> • I-123 or Tc-99m Pertechnetate<br> • Tc-99m Sestamibi (MIBI)<br> • I-123 mIBG | <br> • Thyroid adenoma (hot) vs carcinoma (cold).<br> • Sestamibi: Parathyroid adenoma localization.<br> • mIBG: Pheochromocytoma and Neuroblastoma. |
| **Infection / Oncology** | <br> • Tc-99m MDP (Methylene Diphosphonate)<br> • 18-FDG PET<br> • Ga-67 Citrate / In-111 WBCs | <br> • MDP: Highly sensitive for osseous metastases and osteomyelitis.<br> • FDG: Staging, recurrence, response to therapy in cancer.<br> • Gallium/WBCs: Pyrexia of unknown origin, abscess tracking. |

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
