---
status: pending
tags: []
subject: Radiology
topic: General Radiology
up: 10
---

# Radiation Units

# Radiation Units in Radiology

Understanding radiation units is fundamental for evaluating imaging protocols, patient safety, and biological risks. The measurement of radiation progresses from the amount of radiation emitted by a source to the biological risk it poses to human tissues.

## 1. Radioactivity (Activity)
This measures the rate at which unstable nuclei undergo spontaneous decay or disintegration per unit time. It indicates the total quantity of radiation released from a radioactive material, independent of its biological effect.
*   **Conventional Unit:** Curie (Ci). One Curie is defined as 3.7 x 10^10 disintegrations per second (dps), originally based on the activity of 1 gram of Radium-226.
*   **SI Unit:** Becquerel (Bq). One Becquerel equals exactly 1 disintegration per second.
*   *Conversion:* 1 Ci = 3.7 x 10^10 Bq = 37 GBq.
*   *Explanation:* Activity tells you how radioactive a physical source is, but it tells you nothing about how much of that radiation is hitting a patient or how harmful it is. 

## 2. Radiation Exposure
Exposure quantifies the amount of ionizing radiation (X-rays or gamma rays) present in a specific field, measured exclusively by its ability to ionize air molecules.
*   **Conventional Unit:** Roentgen (R).
*   **SI Unit:** Coulombs/kg (C/kg) of air.
*   *Conversion:* 1 R = 2.58 x 10^-4 C/kg of air.
*   *Explanation:* This is a "source-related" term that represents the beam's intensity before it interacts with the patient's tissues. It is strictly defined only for X-rays and Gamma rays traveling through air. 

## 3. Kerma (Kinetic Energy Released in the Medium)
When X-rays or gamma rays pass through a medium, they transfer their kinetic energy to charged particles (like electrons). Kerma measures this initial kinetic energy transfer.
*   **SI Unit:** Gray (Gy) or Joules/kg (J/kg).
*   *Explanation:* Kerma differs slightly from absorbed dose because some of the transferred kinetic energy might escape the local tissue volume as bremsstrahlung radiation. In diagnostic radiology, however, Kerma and Absorbed Dose are practically identical.

## 4. Radiation Absorbed Dose (RAD)
This measures the actual amount of energy deposited by ionizing radiation per unit mass of the interacting material (e.g., patient tissues).
*   **Conventional Unit:** Rad. 1 Rad is the deposition of 100 ergs of energy in 1 gram of material.
*   **SI Unit:** Gray (Gy). 1 Gray is the deposition of 1 Joule of energy in 1 kg of material.
*   *Conversion:* 1 Gy = 100 Rad.
*   *Explanation:* Unlike exposure, which is measured in air, the absorbed dose is measured in the tissue. It is the primary determinant of *deterministic effects* (predictable, dose-dependent consequences with a threshold) like skin erythema, epilation, or cataract formation.

## 5. Equivalent Dose
Different types of radiation cause different levels of biological damage even if the absorbed dose (energy deposited) is exactly the same. Equivalent dose normalizes these differences using a Radiation Weighting Factor (WR).
*   **Formula:** Equivalent Dose = Absorbed Dose x Radiation Weighting Factor (WR).
*   **Conventional Unit:** Rem (Radiation Equivalent Man).
*   **SI Unit:** Sievert (Sv).
*   *Conversion:* 1 Sv = 100 Rem.
*   *Explanation:* High linear energy transfer (LET) radiations like alpha particles are much more densely ionizing and cause far more severe biological damage than low LET radiations like diagnostic X-rays. 

## 6. Effective Dose
Even with the exact same type of radiation, different tissues have remarkably varying sensitivities to radiation-induced cancer or genetic mutations (stochastic effects). Effective dose accounts for this by multiplying the Equivalent Dose by a Tissue Weighting Factor (WT).
*   **Formula:** Effective Dose = Equivalent Dose x Tissue Weighting Factor (WT).
*   **Unit:** Sievert (Sv) or milliSievert (mSv).
*   *Explanation:* This is the most clinically relevant unit for assessing the long-term risk (stochastic risk) of whole-body radiation exposure from radiological examinations. Stochastic effects follow an "all or none" phenomenon with no dose threshold.

---

### Memory Aid for Radiation Units
**Mnemonic:** **R**adiologists **E**xpect **A**wesome **E**xam **E**valuations
*   **R**adioactivity (Curie / Becquerel)
*   **E**xposure (Roentgen / Coulomb per kg)
*   **A**bsorbed Dose (Rad / Gray)
*   **E**quivalent Dose (Rem / Sievert)
*   **E**ffective Dose (Rem / Sievert)

---

## Tables for Quick Revision

### Summary of Diagnostic Radiation Units
| Measurement Category | Description | Conventional Unit | SI Unit | Conversion |
| :--- | :--- | :--- | :--- | :--- |
| **Radioactivity** | Rate of nuclear decay | Curie (Ci) | Becquerel (Bq) | 1 Ci = 3.7 x 10^10 Bq |
| **Exposure** | Ionization in air | Roentgen (R) | Coulomb/kg (C/kg) | 1 R = 2.58 x 10^-4 C/kg |
| **Absorbed Dose** | Energy deposited in tissue | Rad | Gray (Gy) | 1 Gy = 100 Rad |
| **Equivalent Dose** | Biologic impact of radiation type | Rem | Sievert (Sv) | 1 Sv = 100 Rem |
| **Effective Dose** | Overall stochastic risk to body | Rem | Sievert (Sv) | 1 Sv = 100 Rem |

### Radiation Weighting Factors (WR)
*These factors represent the relative biological damage caused by different radiation types.*

| Radiation Type | Weighting Factor (WR) | Clinical Significance |
| :--- | :--- | :--- |
| **X-rays, Gamma rays, Beta particles (Electrons)** | 1 | Baseline for diagnostic radiology. <br><ul><li>Used in CT, plain films, and fluoroscopy</li></ul> |
| **Protons (High energy)** | 5 to 10 | Used in highly targeted radiotherapy. |
| **Neutrons** | 5 to 20 (Energy-dependent) | Highly damaging, varies based on energy level. |
| **Alpha particles** | 20 | Maximum ionization potential. <br><ul><li>Poses massive internal hazard if inhaled/ingested</li></ul> |

### Tissue Weighting Factors (WT)
*These highlight the varying radiosensitivities of human organs according to the Law of Bergonie and Tribondeau (highly dividing, undifferentiated cells with active mitosis are most sensitive).*

| Tissue Weighting Factor (WT) | Organs / Tissues |
| :--- | :--- |
| **0.20 / 0.05** | Gonads (0.20 historically, updated to 0.05 in ICRP 2005). <br><ul><li>High genetic risk</li></ul> |
| **0.12** | Active bone marrow <br> Colon <br> Lungs <br> Stomach <br> Breast. |
| **0.05** | Bladder <br> Esophagus <br> Liver <br> Thyroid. |
| **0.01** | Bone surfaces <br> Skin <br> Brain <br> Kidneys <br> Salivary glands. <br><ul><li>Least sensitive</li></ul> |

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
