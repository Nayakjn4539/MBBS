---
status: pending
tags: []
subject: Radiology
topic: Nuclear Medicine And Pet
up: 207
---

# MIBG Scan

# MIBG Scintigraphy (Meta-Iodo-Benzyl-Guanidine Scan)

## Core Principle & Mechanism
MIBG (Meta-Iodo-Benzyl-Guanidine) is a structural analogue of the catecholamine precursor **norepinephrine (noradrenaline)**. 
*   **Cellular Uptake:** It is actively transported into cells of **neural crest origin** via the norepinephrine transporter system.
*   **Metabolism:** Once inside the chromaffin cells, MIBG is stored in neurosecretory granules. Unlike true norepinephrine, it undergoes little to no intracellular metabolism and does not bind to postsynaptic receptors (it has no systemic sympathetic effect).
*   **Excretion:** It is primarily excreted unchanged by the kidneys (>50% within the first 24 hours). 

Because of this unique pathway, radiolabeled MIBG serves as a highly specific functional marker to identify and localize tissues that process catecholamines, particularly **adrenal medullary tumors** and other **neuroendocrine neoplasms**.

## Radiopharmaceuticals Used
MIBG can be labeled with different isotopes of Iodine, depending on whether the goal is diagnostic imaging or targeted radiotherapy.

| Feature | 123I-MIBG (Diagnostic) | 131I-MIBG (Therapeutic / Older Diagnostic) |
| :--- | :--- | :--- |
| **Primary Use** | Imaging and localization (Current Gold Standard) | High-dose targeted radiotherapy; historical diagnostic use |
| **Emissions** | Pure Gamma emitter (159 keV) | Beta emitter (tissue destruction) and Gamma emitter (364 keV) |
| **Image Quality** | Excellent (Higher photon flux, better resolution) | Poor resolution (High background noise, suboptimal gamma energy) |
| **Radiation Dose** | Lower (~8-10 mSv whole-body dose) | Much higher |
| **Availability** | Cyclotron-produced (More expensive, shorter half-life of 13 hours) | Reactor-produced (Less expensive, longer half-life of 8 days) |

## Patient Preparation
Proper preparation is strictly required to prevent false-negative results and protect normal organs.

*   **Thyroid Blockade:** Patients must receive **Lugol's iodine** (or potassium iodide) before and for a few days after the injection. <br> *Explanation:* A small amount of the radioactive iodine inevitably detaches from the MIBG molecule as "free iodide" in the bloodstream. The thyroid gland will avidly take this up, causing unnecessary radiation exposure to the thyroid. Lugol's solution saturates the thyroid with stable non-radioactive iodine, blocking the uptake of the radioactive variant.
*   **Medication Withdrawal:** Many common drugs interfere with catecholamine uptake at the synaptic cleft and will completely block MIBG uptake by tumors. These must be stopped **1 to 3 days prior** to the scan.

### Critical Interfering Medications
*   **Tricyclic Antidepressants (TCAs)**
*   **Sympathomimetics** (e.g., pseudoephedrine, salbutamol found in cold remedies)
*   **Cocaine** 
*   **Antihypertensives** (e.g., Labetalol, Reserpine, Calcium Channel Blockers)

## Normal Physiological Distribution
When reading an MIBG scan, you must know where the tracer normally goes to avoid mistaking physiological uptake for a tumor. 

*Mnemonic to remember normal MIBG distribution:* **B**ig **L**ivers **S**ecrete **M**any **C**hemicals **N**aturally **A**nd **S**afely

*   **B**ladder (Due to renal excretion; always seen)
*   **L**iver (Intense uptake, normal metabolic processing)
*   **S**pleen
*   **M**yocardium (Heart is rich in sympathetic nerve endings)
*   **C**olon (Minor biliary excretion path)
*   **N**asopharynx
*   **A**drenals (Normal adrenal medulla shows faint uptake, more pronounced with 123I-MIBG)
*   **S**alivary glands

*Note: Bone uptake is NEVER normal on an MIBG scan. If you see skeletal uptake, it represents bone metastasis.*

## Clinical Indications & Pathological Uptake
MIBG is the modality of choice for imaging tumors derived from the sympathetic nervous system. 

*Mnemonic for tumors that light up on MIBG:* **P**lease **N**ever **P**oke **M**y **G**anglion

*   **P**heochromocytoma (Adrenal)
*   **N**euroblastoma (Pediatric)
*   **P**araganglioma (Extra-adrenal pheochromocytoma)
*   **M**edullary Thyroid Carcinoma (MTC - variable uptake)
*   **G**anglioneuroma / Ganglioneuroblastoma

## MIBG in Specific Pathologies

### 1. Pheochromocytoma & Paraganglioma
*   **Role:** While CT or MRI is the initial test to find an adrenal mass, MIBG is a whole-body functional scan. It confirms whether the mass found on CT/MRI is actually actively secreting catecholamines.
*   **Ectopic Tumors:** It is excellent for finding extra-adrenal paragangliomas (e.g., Organs of Zuckerkandl) that might be missed on a standard abdominal CT.
*   **Malignancy & Metastasis:** Highly accurate (Sensitivity >90%) for finding recurrent disease and metastatic deposits (commonly in bones, liver, and orbits).
*   **Theranostics:** A low-dose diagnostic scan must be done first to prove the tumor is "MIBG-avid" before giving a massive, tumor-destroying dose of 131I-MIBG for palliative treatment of malignant pheochromocytomas.

### 2. Neuroblastoma
*   **Role:** The most common extracranial solid tumor in children. MIBG is fundamentally integrated into the initial staging, assessing response to chemotherapy, and detecting recurrence.
*   **Bone Metastases:** MIBG is actually *more sensitive* than a standard 99mTc-MDP bone scan for detecting cortical and marrow bone metastases in neuroblastoma. 
*   **Treatment Monitoring:** As the neuroblastoma responds to chemotherapy or radiotherapy, the MIBG uptake will progressively decrease.

## Scan Acquisition Protocol
*   **Timing:** After intravenous injection, whole-body planar images are acquired at **4 hours** and **24 hours**. 
*   **SPECT/CT:** Single Photon Emission Computed Tomography (SPECT) is heavily utilized at the 24-hour mark. It allows for 3D functional imaging and, when fused with CT, provides exact anatomical localization of the "hot spots" (e.g., differentiating physiological bowel activity from a true mesenteric lymph node metastasis).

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
