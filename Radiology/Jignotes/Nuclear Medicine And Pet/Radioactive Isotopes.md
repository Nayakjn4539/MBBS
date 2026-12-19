---
status: pending
tags: []
subject: Radiology
topic: Nuclear Medicine And Pet
up: 192
---

# Radioactive Isotopes

# Radioactive Isotopes in Nuclear Medicine and PET

## Fundamental Concepts
*   **Isotopes:** Atoms with the same atomic number (protons) but different mass numbers (neutrons). They share chemical properties but differ physically.
*   **Radioisotopes (Radionuclides):** Unstable isotopes that spontaneously decay, emitting radiation (alpha $\alpha$, beta $\beta$, or gamma $\gamma$) to achieve a stable nuclear state.
*   **Specific Activity:** The radioactivity per unit mass (Bq/kg) or volume (MBq/mL). High specific activity allows for miniature sources and high-quality diagnostic imaging.

## Understanding Half-Lives
Half-life is the time required for a specific parameter of a radionuclide to decrease to half of its initial value.
*   **Physical Half-Life ($T_{p}$):** The strict physical time required for half of the radioactive atoms in a sample to decay spontaneously. It is inversely proportional to the decay constant ($T_{p} = 0.693 / \lambda$).
*   **Biological Half-Life ($T_{b}$):** The time required for the human body to eliminate half of the administered substance via normal physiological clearance (e.g., renal excretion, biliary, sweat).
*   **Effective Half-Life ($T_{e}$):** The actual time the radioactivity remains in the patient, accounting for *both* physical decay and biological clearance.
    *   *Formula:* $1/T_{e} = 1/T_{p} + 1/T_{b}$
    *   *Golden Rule:* The effective half-life is **always strictly less** than both the physical and biological half-lives.

## Production of Radioisotopes
Radioisotopes are manufactured using three primary mechanisms:
1.  **Nuclear Reactors (Neutron Bombardment):** Produces *neutron-rich* isotopes that typically decay by *beta minus ($\beta^-$)* emission. Because beta particles cause localized tissue damage, these are primarily used for **therapy**. Examples: Mo-99, I-131, Xe-133, P-32, Cr-51.
2.  **Cyclotrons (Proton/Deuteron Bombardment):** Accelerates particles in a spiral path to strike a target, producing *neutron-deficient* isotopes. These decay by *positron ($\beta^+$) emission* or *electron capture*. Primarily used for **PET** and specific SPECT imaging. Examples: F-18, Ga-67, In-111, I-123, Tl-201, C-11, N-13, O-15, Ga-68.
    *   *Mnemonic for Cyclotron Isotopes:* **C**yclotrons **F**orce **G**ood **I**maging **T**ruly (**C**arbon-11, **F**luorine-18, **G**allium-67/68, **I**ndium-111/Iodine-123, **T**hallium-201).
3.  **Generators:** On-site hospital devices where a long-lived parent isotope decays into a short-lived daughter isotope that is extracted (eluted) when needed.
    *   *Molybdenum-Technetium Generator:* Mo-99 (Parent, 67 hours) $\rightarrow$ Tc-99m (Daughter, 6 hours). They exist in a state of *transient equilibrium*.

## Conventional Nuclear Medicine (SPECT & Planar) Isotopes
Ideal diagnostic isotopes should have a short physical half-life (hours), pure gamma emission (to reduce patient radiation dose by avoiding beta particles), and an energy range of 100-200 keV (ideal for gamma camera collimation and detection).

| Isotope | Physical Half-Life | Emission & Energy | Clinical Applications / Radiopharmaceuticals |
| :--- | :--- | :--- | :--- |
| **Technetium-99m (Tc-99m)** | 6 hours | Gamma (140 keV) | **The workhorse of nuclear medicine.**<br><ul><li>*Bone:* MDP (Methyl diphosphonate)</li><li>*Renal:* DTPA (GFR), MAG3 (Tubular secretion), DMSA (Cortical scarring)</li><li>*Cardiac:* Sestamibi/Tetrofosmin (Perfusion), RBCs (MUGA scan)</li><li>*Brain:* HMPAO (Perfusion/Stroke/Dementia)</li><li>*Thyroid:* Pertechnetate (Trapped but not organified)</li><li>*Hepatobiliary:* HIDA scan</li><li>*GI:* Meckel's diverticulum scan</li></ul> |
| **Iodine-123 (I-123)** | 13.2 hours | Gamma (159 keV) | <ul><li>*Thyroid:* Imaging (both trapped and organified by thyroid)</li><li>*Adrenal/Neuroendocrine:* MIBG imaging for Pheochromocytoma & Neuroblastoma</li></ul> |
| **Gallium-67 (Ga-67)** | 78 hours | Gamma (93, 185, 300 keV) | <ul><li>*Infection/Inflammation:* Binds transferrin (PUO, Sarcoidosis)</li><li>*Oncology:* Lymphoma viability imaging</li></ul> |
| **Indium-111 (In-111)** | 67 hours | Gamma (173, 247 keV) | <ul><li>*Infection:* Tagged White Blood Cells (WBCs) for hidden abscesses</li><li>*Neuroendocrine:* Octreotide (Somatostatin receptor scintigraphy)</li></ul> |
| **Thallium-201 (Tl-201)** | 73 hours | Gamma/X-ray (70, 167 keV) | <ul><li>*Cardiac:* Potassium analogue for myocardial perfusion and viability</li><li>*Oncology:* Brain tumor imaging (differentiates radiation necrosis from recurrence)</li></ul> |
| **Xenon-133 (Xe-133)** | 5.3 days | Gamma (80 keV) & Beta | <ul><li>*Lungs:* Ventilation studies (V/Q scan)</li></ul> |
| **Krypton-81m (Kr-81m)** | 13-14 seconds | Gamma (190 keV) | <ul><li>*Lungs:* Continuous ventilation imaging (insoluble in blood)</li></ul> |

## Positron Emission Tomography (PET) Isotopes
**Mechanism of PET:** Positron-emitting isotopes are injected into the patient. The emitted positron ($\beta^+$) travels a very short distance (e.g., 2 mm) before colliding with an electron ($\beta^-$) in the tissue. This causes an **Annihilation Reaction**, destroying both masses and converting them entirely into energy: **two exactly equal 511 keV gamma photons are emitted perfectly 180 degrees apart**. These are detected by a ring of heavy crystals (BGO, LSO, or GSO) via *Coincidence Detection* (only recording signals that hit opposite detectors simultaneously).

| Isotope | Physical Half-Life | Primary Radiotracer | Clinical Applications |
| :--- | :--- | :--- | :--- |
| **Fluorine-18 (F-18)** | 110 minutes | **FDG** (Fluorodeoxyglucose)<br>NaF (Sodium Fluoride)<br>Florbetapir | <ul><li>*Oncology:* Cancer staging, recurrence, treatment response (relies on the Warburg effect - malignant cells have high anaerobic glycolysis).</li><li>*Cardiology:* Myocardial viability (hibernating myocardium switches to glucose metabolism).</li><li>*Neurology:* Dementia evaluation, Amyloid plaques.</li><li>*Bone:* NaF for skeletal metastases.</li></ul> |
| **Gallium-68 (Ga-68)** | 68 minutes | DOTANOC / DOTATATE<br>PSMA | <ul><li>*Neuroendocrine Tumors (NETs):* Somatostatin receptor PET imaging.</li><li>*Prostate Cancer:* PSMA for staging and metastasis detection.</li></ul> |
| **Carbon-11 (C-11)** | 20 minutes | C-11 Choline / Methionine | <ul><li>*Oncology:* Prostate cancer, brain tumor protein synthesis.</li></ul> |
| **Nitrogen-13 (N-13)** | 10 minutes | N-13 Ammonia | <ul><li>*Cardiology:* Myocardial blood flow/perfusion.</li></ul> |
| **Oxygen-15 (O-15)** | 2 minutes | O-15 Water | <ul><li>*Neurology:* Cerebral blood flow.</li></ul> |
| **Rubidium-82 (Rb-82)** | 72 seconds | Rb-82 Chloride | <ul><li>*Cardiology:* Myocardial perfusion (generator produced, acts physiologically like Potassium).</li></ul> |

*Mnemonic for PET Half-Lives:* **O**nly **N**ever **C**all **F**ools (**O**-15: 2m, **N**-13: 10m, **C**-11: 20m, **F**-18: 110m).

## Therapeutic Radioisotopes
Therapeutic isotopes emit highly damaging, short-range particulate radiation. They primarily rely on **Beta ($\beta^-$) particles** or sometimes Alpha ($\alpha$) particles, which deposit high linear energy transfer (LET) directly into tumor cells, minimizing damage to adjacent healthy tissue.

| Isotope | Physical Half-Life | Radiation Emitted | Clinical Applications |
| :--- | :--- | :--- | :--- |
| **Iodine-131 (I-131)** | 8 days | Beta (Therapy)<br>Gamma (364 keV, Imaging) | <ul><li>*Thyroid:* Ablation of well-differentiated papillary/follicular thyroid cancer, treatment of Thyrotoxicosis (Graves' disease).</li><li>*Neuroendocrine:* I-131 MIBG therapy for malignant pheochromocytoma.</li></ul> |
| **Phosphorus-32 (P-32)** | 14 days | Beta | <ul><li>*Hematology:* Treatment of Polycythemia Rubra Vera.</li><li>*Bone:* Palliation of painful bone metastases.</li></ul> |
| **Strontium-89 (Sr-89)** | 50.5 days | Beta | <ul><li>*Bone:* Palliation of painful osteoblastic bone metastases (e.g., from prostate or breast cancer). Acts like calcium.</li></ul> |
| **Samarium-153 (Sm-153)** | 46 hours | Beta | <ul><li>*Bone:* Palliation of painful bone metastases.</li></ul> |
| **Yttrium-90 (Y-90)** | 64 hours | Beta | <ul><li>*Oncology:* Transarterial radioembolization (TARE) microspheres for Hepatocellular Carcinoma (HCC).</li></ul> |
| **Cobalt-60 (Co-60)** | 5.26 years | Gamma | <ul><li>*Teletherapy:* External beam radiotherapy (EBRT) machines.</li><li>*Brachytherapy:* Intracavitary/interstitial implants.</li></ul> |
| **Radium-226 (Ra-226)** | 1622 years | Alpha | <ul><li>*Bone/Historical:* Highly local damage for bone mets (now largely obsolete for general brachytherapy due to dangerous radon gas production).</li></ul> |

## Summary of High-Yield Nuclear Medicine Signs
*   **Hot Nodule vs. Cold Nodule (Thyroid Scan):** A "Hot" nodule takes up more isotope (e.g., Tc-99m Pertechnetate) than surrounding tissue and carries the lowest risk of malignancy (~1%). A "Cold" nodule takes up less isotope and carries a higher risk of malignancy (~20%), mandating an FNAC.
*   **Superscan (Bone Scan):** Diffusely intense, symmetrical increased uptake in the axial skeleton and proximal long bones on a Tc-99m MDP scan, with faint or totally absent visualization of the kidneys and soft tissues. Indicates widespread metastatic disease (prostate, breast) or severe metabolic bone disease (renal osteodystrophy, severe hyperparathyroidism).
*   **Match vs. Mismatch (V/Q Scan):** A perfusion defect with completely normal ventilation in the same segment (Mismatch) strongly suggests Pulmonary Embolism. Matched defects (abnormal perfusion and abnormal ventilation) usually represent parenchymal lung disease like COPD, atelectasis, or pneumonia.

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
