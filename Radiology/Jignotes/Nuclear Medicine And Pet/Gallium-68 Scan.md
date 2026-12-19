---
status: pending
tags: []
subject: Radiology
topic: Nuclear Medicine And Pet
up: 210
---

# Gallium-68 Scan

# Gallium-68 (Ga-68) Scan in Nuclear Medicine & PET

## Basic Principles and Physical Characteristics
Gallium-68 (Ga-68) is a short-lived positron-emitting radionuclide used extensively in Positron Emission Tomography (PET) scanning. 
*   **Half-Life:** 68 minutes.
*   **Target:** Somatostatin receptors (SSTRs).
*   **Common Tracers:** Ga-68 is conjugated with somatostatin analogs (DOTA-peptides). The most frequently used agents are **Ga-68 DOTATATE**, **Ga-68 DOTATOC**, and **Ga-68 DOTANOC**.

## Mechanism of Action
The human body naturally produces somatostatin, a regulatory hormone that binds to specific cell surface receptors. Certain tumors, particularly of neuroendocrine origin, massively overexpress these somatostatin receptors on their cell membranes. By injecting a Ga-68 labeled somatostatin analog (like DOTATATE), the radioactive tracer binds directly to these receptors, allowing the PET scanner to map the exact locations of primary tumors and metastases.

## Normal Physiological Biodistribution
To accurately identify pathological uptake, it is vital to know where Ga-68 naturally accumulates in the body. The intensity of the scan correlates directly with the density of physiological somatostatin receptors in these organs.

| System / Region | Organs with Normal Uptake |
|---|---|
| **Head & Neck** | Pituitary gland <br> Salivary glands <br> Thyroid |
| **Abdomen** | Liver <br> Spleen (very high uptake) <br> Pancreas <br> Adrenals <br> Bowel |
| **Genitourinary** | Kidneys (due to excretion) <br> Bladder (due to excretion) <br> Prostate |
| **Musculoskeletal** | Bones |

## Clinical Indications: Causes of Malignant Uptake
The primary indication for a Ga-68 DOTA PET-CT is the staging, localization, and restaging of neuroendocrine and related tumors. 

**Exam Mnemonic for Ga-68 Uptake:**
Remember the phrase **N-E-T M-A-P-S** to recall the classic pathologies that take up Gallium-68:

*   **N** - **N**euroendocrine Tumors (NETs): The main indication. Includes pancreatic NETs (insulinoma, glucagonoma, gastrinoma, VIPoma), ACTH-secreting carcinoids, and Merkel cell tumors.
*   **E** - **E**xtra-adrenal paraganglioma: Ga-68 DOTA is the Investigation of Choice (IOC) for these lesions.
*   **T** - **T**hyroid carcinomas: Specifically, medullary thyroid cancer and iodine-negative thyroid carcinomas.
*   **M** - **M**eningioma & **M**edulloblastoma.
*   **A** - **A**drenal Pheochromocytoma.
*   **P** - **P**hosphaturic mesenchymal tumor: A rare benign tumor that causes oncogenic osteomalacia.
*   **S** - **S**mall-cell lung cancer & **S**ome breast cancers (specifically invasive lobular breast cancer).

## Ga-68 DOTA vs. F-18 FDG PET in Neuroendocrine Tumors
A high-yield concept for board exams is knowing when to use Ga-68 versus F-18 FDG. They operate on a physiological spectrum known as the *Flip-Flop Phenomenon*. 

*Explanation of the Flip-Flop Phenomenon:* As a neuroendocrine tumor becomes more aggressive and poorly differentiated, it loses its somatostatin receptors (decreasing Ga-68 uptake) but aggressively upregulates its glucose metabolism to fuel rapid division (increasing FDG uptake).

| Feature | Gallium-68 DOTA PET-CT | Fluorine-18 (F-18) FDG PET-CT |
|---|---|---|
| **Molecular Target** | Somatostatin Receptors | Glucose Metabolism (GLUT-1 transporters) |
| **Tumor Avidity** | Highest in **well-differentiated**, slow-growing tumors. | Highest in **poorly differentiated**, rapidly growing tumors. |
| **Primary Utility** | First-line for classic, low-grade NETs and Paragangliomas. | Tumors that are highly aggressive or dedifferentiated (e.g., poorly differentiated NETs). |

## Key Clinical Takeaways
1.  **Investigation of Choice:** Ga-68 DOTATATE/DOTATOC is considered the gold standard for localizing extra-adrenal pheochromocytomas and evaluating metastatic carcinoid spread.
2.  **Theranostic Bridge:** Performing a Ga-68 scan is a prerequisite before initiating targeted radionuclide therapy. If the diagnostic Ga-68 scan proves the tumor has high somatostatin receptor density, the physician can confidently treat the patient by swapping the diagnostic isotope for a destructive one attached to the same DOTA peptide.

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
