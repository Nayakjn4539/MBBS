---
status: pending
tags: []
subject: Radiology
topic: Mri
up: 60
---

# MR Spectroscopy

# Magnetic Resonance Spectroscopy (MRS)

**Magnetic Resonance Spectroscopic Imaging (MRS)** is an advanced non-invasive functional MRI technique used to measure tissue chemistry and metabolism at a cellular level, allowing for the detection of metabolic changes long before structural or anatomical changes become visible on conventional MRI. 

### Core Principles
* **Chemical Shift:** The fundamental principle of MRS is the *chemical shift*. The electron cloud shielding around different nuclei causes them to resonate at slightly different frequencies. By comparing these shifts to a standard reference frequency, a frequency spectrum is generated.
* **Signal Suppression:** Because water and fat produce massive signals that can drown out subtle metabolites, their signals must be selectively suppressed to accurately plot the frequency spectrum of the target metabolites.
* **Data Presentation:** Instead of a traditional anatomical image, MRS data is represented as a spectrum (a graph of peaks). The specific positions (measured in parts per million, or ppm) and intensities of these peaks indicate exactly how atoms are bound within molecules, revealing the biochemical composition of the tissue. 

***

### Key Metabolites in MRS

To interpret an MR Spectrum, you must understand the specific metabolites being measured.

*Mnemonic to remember the big three:*
* **NAA** = **N**eurons **A**re **A**live (Neuronal marker)
* **CHO**line = **C**ell **H**igh **O**verturn (Cell membrane turnover/malignancy)
* **CR**eatine = **C**onstant **R**eference (Stable energy marker)

| Metabolite | Physiology & Function | Clinical Significance |
| :--- | :--- | :--- |
| **N-acetyl aspartate (NAA)** | An exclusive marker of neuronal integrity and health. <br><br> *Peak: ~2.0 ppm* | **Decreased** in destructive processes (tumors, strokes, dementia, multiple sclerosis, hypoxia). <br><br> **Markedly Increased** in *Canavan's disease* (a leukodystrophy), making it the only disease characterized by a raised NAA peak. |
| **Choline (Cho)** | A primary component of cell membranes. It acts as a marker of cellular membrane turnover and proliferation. <br><br> *Peak: ~3.2 ppm* | **Increased** in highly cellular processes, most notably in **malignancies** (brain tumors, prostate cancer) and severe inflammation. |
| **Creatine (Cr)** | Found in ATP, serving as a marker of cellular energy stores. <br><br> *Peak: ~3.0 ppm* | **Stable** across most disease states. Because it resists fluctuation, it is used as a **reference marker** to calculate ratios (e.g., Cho/Cr ratio). |
| **Lipid** | Represents breakdown of cell membranes and myelin. Normal brain tissue has virtually no free lipid peak. | **Increased** in tissue destruction, severe hypoxia, caseous necrosis, and high-grade necrotic tumors. |
| **Lactate** | A byproduct of anaerobic glycolysis. Normally absent in healthy, well-oxygenated brain tissue. | **Increased** in cerebral hypoxia, ischemia, abscesses, and necrotic tumors. |
| **Citrate** | A major metabolite found in high concentrations in healthy prostate gland tissue. | **Decreased or Lost** in prostate adenocarcinoma. Malignant cells alter metabolism, consuming citrate and drastically increasing choline. |

***

### Major Clinical Applications

#### 1. Brain Tumors (Neoplasms)
MRS is highly sensitive for differentiating normal brain tissue from neoplastic growth, as well as distinguishing recurrent tumors from post-radiation necrosis.
* **Classic Tumor Profile:** Tumors show a significant **increase in Choline** (due to rapid cell membrane synthesis) and a **decrease in NAA** (due to destruction of normal neurons) and Creatine. 
* **High-Grade vs. Low-Grade:** The presence of a prominent **Lipid/Lactate peak** indicates cellular necrosis and hypoxia, which strongly points toward a high-grade, aggressive malignancy (like Glioblastoma).

#### 2. Differentiating Ring-Enhancing Lesions
One of the most frequent exam scenarios is using MRS to differentiate the etiology of a ring-enhancing lesion in the brain (e.g., Tuberculoma vs. Abscess vs. Tumor vs. Neurocysticercosis).

| Lesion Type | Characteristic MRS Profile | Explanation |
| :--- | :--- | :--- |
| **Necrotic Tumor** | High **Lactate** peak only | Rapidly outgrows its blood supply, utilizing anaerobic metabolism (lactate). |
| **Tuberculoma** | Prominent **Lipid** + Lactate peak <br> Cho/Cr ratio > 1 | The center of a tuberculoma is rich in *caseous necrosis*, releasing massive amounts of lipids. |
| **Pyogenic Abscess** | **Lactate** + other amino acid peaks | Bacterial metabolism and massive neutrophil breakdown produce amino acids and lactate. |
| **Neurocysticercosis (NCC)** | **Non-specific** / Very little lipid | Parasitic cysts lack the intense cellular membrane breakdown or caseous necrosis seen in TB or tumors. |

#### 3. Prostate Cancer Imaging
MRS is increasingly integrated into prostate MRI protocols using an endorectal coil.
* **Normal Prostate:** Shows a high Citrate peak and a low Choline peak.
* **Prostate Carcinoma:** Characterized by a **loss of the Citrate peak** and a drastically **increased Choline peak**. 3D MR spectroscopy significantly increases accuracy in detecting localized cancer and extracapsular spread.

#### 4. Neurodegenerative and Demyelinating Disorders
* **Canavan's Disease:** A fatal childhood leukodystrophy characterized by macrocephaly and a massive diffuse white matter involvement. It is classically diagnosed on MRS by an overwhelmingly **elevated NAA peak**.
* **Hepatic Encephalopathy:** Classically shows a **low Myoinositol peak** along with elevated glutamine/glutamate peaks.

***

### Technical Considerations & Terminology

* **Field Strength:** High magnetic fields (e.g., 3 Tesla) are strictly required for high-quality spectral resolution, and the magnetic field must be incredibly uniform (homogeneity of ~1 ppm). To reduce scan times, slightly larger voxels (around 1 cm³) are utilized.
* **Single Voxel Spectroscopy (SVS):** Targets one specific region of interest (e.g., inside a tumor). Standard pulse sequences used to acquire single-voxel data are **STEAM** (Stimulated Echo Acquisition Mode) and **PRESS** (Point Resolved Spectroscopy Sequence). SVS acquisitions typically take around 10 minutes.
* **Chemical Shift Imaging (CSI):** Also known as Multi-Voxel Spectroscopy. This allows for the simultaneous acquisition of spectra from multiple adjacent voxels (e.g., a 32x32 grid across the brain or prostate).
* **Metabolite Mapping:** The data derived from CSI is processed by the computer to create color-coded "Metabolite Maps." These maps are physically superimposed over standard T1/T2 anatomical MR images, providing the radiologist with an intuitive, image-like visualization of where specific metabolites (like Choline or Citrate) are concentrated. Multiple slice CSI takes roughly 20 minutes (10 mins for setup/single voxel + 10 mins for multi-slice).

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
