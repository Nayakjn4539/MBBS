---
status: pending
tags: []
subject: Radiology
topic: Nuclear Medicine And Pet
up: 208
---

# Octreotide Scan

# Somatostatin Receptor Scintigraphy (Octreotide Scan)

### Principle and Pathophysiology
Somatostatin is a naturally occurring 14-amino acid peptide that inhibits the secretion of various hormones (e.g., growth hormone, insulin, glucagon). It is highly unstable in the bloodstream, with a half-life of only a few minutes. 

To utilize this pathway for imaging, **Octreotide** was developed. Octreotide is a synthetic 8-amino acid analogue of somatostatin that is significantly more stable (blood half-life of 2 to 3 hours) and specifically binds to somatostatin membrane receptors. These receptors are overexpressed in cells of neuroendocrine origin and in some activated lymphocytes (macrophages and leukocytes). 

### Radiopharmaceuticals Used
1. **Indium-111 Pentetreotide ($^{111}$In-DTPA-octreotide):** 
   * The traditional agent used for Single Photon Emission Computed Tomography (SPECT) imaging.
2. **Gallium-68 DOTA-peptides ($^{68}$Ga-DOTATATE, DOTATOC, DOTANOC):**
   * The modern agents used for Positron Emission Tomography (PET/CT) imaging.
   * Provides significantly higher spatial resolution and is currently the imaging modality of choice for neuroendocrine tumors.

---

### Normal Biodistribution
The radiotracer normally distributes to organs that possess somatostatin receptors or are involved in the clearance of the tracer. 

*Mnemonic to remember normal uptake:* **SPLiCK**
*   **S**pleen (Typically shows the most intense uptake)
*   **P**ituitary gland / **P**rostate / **P**ancreas
*   **L**iver (Normal parenchymal uptake, which fades on delayed 24-hour imaging)
*   **i**ntestines / Bowel (Due to biliary excretion of the tracer)
*   **C**horoid plexus / Salivary glands / Thyroid
*   **K**idneys and Bladder (Due to primary renal excretion; the kidneys show intense activity)

---

### Clinical Indications

#### Malignant Uptake (Neuroendocrine Tumors - NETs)
The primary indication for an Octreotide scan is the localization and staging of well-differentiated neuroendocrine neoplasms. 
*   **Gastroenteropancreatic NETs:** Carcinoid tumors, Insulinoma, Glucagonoma, Gastrinoma (Zollinger-Ellison syndrome), and VIPoma.
*   **Thoracic Tumors:** Small-cell lung cancer (SCLC).
*   **Brain Tumors:** Meningioma and Medulloblastoma.
*   **Others:** Merkel cell carcinoma of the skin, invasive lobular breast cancer, and benign phosphaturic mesenchymal tumors (which cause oncogenic osteomalacia).

#### Non-Malignant / Inflammatory Uptake
Because white blood cells and macrophages express somatostatin receptors, areas of active inflammation will also demonstrate uptake.
*   Granulomatous diseases: Sarcoidosis, Tuberculosis.
*   Autoimmune conditions: Rheumatoid arthritis, Inflammatory Bowel Disease (IBD).
*   Reactive changes: Recent surgical scars (especially less than 6 weeks post-op), foreign body reactions, and localized infections/abscesses.

---

### Patient Preparation and Technique
*   **Medication Review:** If clinically feasible, patients should discontinue "cold" (unlabeled) octreotide therapy 2 to 3 days prior to the scan. This prevents competitive blockade of the somatostatin receptors by the therapeutic drug, which could cause a false-negative scan. *(Note: Long-acting depot preparations take months to clear and cannot realistically be interrupted for the scan)*.
*   **Dosing:** For SPECT imaging, 110-220 MBq of $^{111}$In-DTPA-octreotide is injected intravenously. 
*   **Imaging Times:** Whole-body planar and SPECT images are typically acquired at 4 hours and 24 hours post-injection. 
    * *Exam Tip:* The 24-hour delayed images are optimal for evaluating liver metastases. By 24 hours, background liver parenchymal activity has washed out, maximizing the tumor-to-background contrast and making small lesions highly conspicuous.
*   **Bladder Protocol:** The patient must empty their bladder immediately before imaging to reduce radiation exposure to the pelvic organs and prevent the intensely radioactive urine from obscuring small pelvic masses.

---

### Therapeutic Implications
The intensity of radiotracer uptake on a diagnostic Octreotide scan has direct therapeutic consequences:
1. **Symptom Relief:** High avidity predicts that the patient will respond exceptionally well to therapeutic (cold) octreotide for the management of hormonal symptoms (e.g., carcinoid syndrome, hypoglycemia).
2. **Targeted Radionuclide Therapy:** Intense uptake confirms the feasibility of treating the patient with therapeutic doses of targeted radioactive isotopes (e.g., Lutetium-177 DOTATATE or Indium-111).

---

### High-Yield Differential Diagnostic Comparisons

| Imaging Modality | Best Used For | Key Exam Distinctions |
|---|---|---|
| **Octreotide / $^{68}$Ga-DOTATATE** | Gastrointestinal Carcinoids, Pancreatic NETs, Meningiomas | Higher avidity with **well-differentiated** tumors. Evaluates somatostatin receptor density. |
| **MIBG (Iodine-123/131)** | Pheochromocytoma, Paraganglioma, Neuroblastoma | Specifically evaluates tumors of adrenal medullary/neural crest origin. Octreotide shows less avidity for these tumors compared to MIBG. |
| **FDG-PET ($^{18}$F-FDG)** | High-grade / poorly differentiated malignancies | Generally shows **poor uptake** in well-differentiated NETs. FDG and Octreotide have an inverse relationship in neuroendocrine imaging (The "Flip-Flop" Phenomenon). |

*Note: For the localization of ectopic extra-adrenal pheochromocytomas or paragangliomas, if MIBG is negative, somatostatin receptor scintigraphy is the next best step and can often identify the occult tumor.*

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
