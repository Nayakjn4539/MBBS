---
status: pending
tags: []
subject: Radiology
topic: Mri
up: 56
---

# FLAIR Sequence

# Fluid Attenuated Inversion Recovery (FLAIR) Sequence

## Core Principles and Physics
*   **Definition:** The FLAIR sequence is a heavily T2-weighted imaging technique designed specifically to suppress the high signal from free water, such as Cerebrospinal Fluid (CSF).
*   **Mechanism:** It applies an initial 180-degree inversion pulse, followed by a strategically timed, very long Inversion Time (TI) and a long Repetition Time (TR).
*   **The "Bounce Point":** The TI parameter (typically around 2400 ms) is chosen to precisely match the "null point" or "bounce point" of CSF. This is the exact millisecond when the recovering longitudinal magnetization of the CSF crosses the zero-axis. When the 90-degree excitation pulse is fired at this exact moment, the CSF yields zero signal and appears black.
*   **Typical Parameters:** Long TR (e.g., 7000 ms), long TI (e.g., 2400 ms), and a long Echo Time (TE).

## Image Appearance
*   **Cerebrospinal Fluid (CSF):** Appears intensely *dark* (hypointense) due to fluid suppression.
*   **Grey Matter vs. White Matter:** Grey matter maintains a higher signal intensity (appears brighter) compared to white matter.
*   **Pathology:** Pathological lesions containing edema, bound water, or highly cellular tissue remain *bright* (hyperintense) against the darkened background.

## Clinical Advantages and Target Applications
By removing the glaringly bright signal of CSF normally seen on standard T2 imaging, FLAIR prevents the "drowning out" of subtle cortical and periventricular lesions, drastically improving the visibility of true pathology. 

*   **Multiple Sclerosis (MS):** FLAIR is highly sensitive for demyelinating plaques. The classic *Dot and Dash sign*, representing perivenular demyelination along the deep white matter tracts, is best appreciated on FLAIR images.
*   **Acute Subarachnoid Hemorrhage (SAH):** FLAIR is more sensitive than standard CT or conventional MRI for detecting SAH in the acute phase. The presence of proteinaceous blood products in the subarachnoid space alters the fluid composition, preventing normal CSF signal suppression and leading to vividly bright sulci.
*   **Cyst Differentiation:** FLAIR is the gold standard for distinguishing between two cysts that appear identical on standard T2-weighted images:
    *   *Arachnoid Cysts:* Contain pure CSF. They completely suppress and appear *black* (isointense to normal CSF).
    *   *Epidermoid Cysts:* Contain protein macromolecules, cellular debris, and cholesterol, which restrict diffusion and prevent signal suppression. They remain *bright* (hyperintense) relative to CSF on FLAIR.
*   **Hippocampal Sclerosis:** Accentuates the characteristic high signal and volume loss in the affected hippocampus, which is a critical finding in the presurgical evaluation of temporal lobe epilepsy.

## Diagnostic Table: T1 vs. T2 vs. FLAIR

| Feature | T1-Weighted | T2-Weighted | FLAIR |
| :--- | :--- | :--- | :--- |
| **Cerebrospinal Fluid (CSF)** | Dark (Hypointense) | Bright (Hyperintense) | Dark (Suppressed) |
| **White Matter** | Bright | Dark | Dark |
| **Grey Matter** | Darker than white matter | Brighter than white matter | Brighter than white matter |
| **Pathology / Edema** | Dark | Bright | Bright (Highly Conspicuous) |
| **Primary Utility** | Structural anatomy | General pathology | Cortical & periventricular lesions |

## Pathology Spotlight: Causes of Sulcal FLAIR Hyperintensities
Under normal physiological conditions, the cortical sulci should appear completely black on a FLAIR sequence. If the sulci light up (hyperintense), it indicates a disruption of normal CSF composition, cellular infiltration, or altered hemodynamics.

*Exam Mnemonic to remember the causes of Sulcal FLAIR Hyperintensity:* **SMART**

*   **S — Subarachnoid Hemorrhage (SAH) & Slow Flow:** Fresh blood alters the fluid relaxation time, making the sulci bright. Additionally, slow arterial flow (as seen in severe stenosis or vascular occlusion) produces hyperintense signals.
*   **M — Meningitis & Moyamoya:** Bacterial or aseptic meningitis (e.g., sarcoidosis, rheumatoid arthritis, Wegener's) produces a purulent or inflammatory exudate that blocks CSF suppression. Moyamoya disease causes dilated leptomeningeal perforating vessels that appear bright.
*   **A — Artefacts & Administration of Gadolinium:** CSF flow and pulsation artefacts or hyperoxygenation can mimic pathology. Additionally, recent intravenous gadolinium administration causes bright sulci, especially if there is a breakdown of the blood-brain barrier.
*   **R — Ruptured Dermoid:** Spillage of lipid-laden fat droplets into the subarachnoid space produces a glaring high signal.
*   **T — Tumors & Thrombosis:** Leptomeningeal carcinomatosis (from primary CNS tumors like glioblastoma, or metastases from breast, lung, or melanoma) and meningeal melanomatosis infiltrate the sulci. Thrombosis of cortical veins leads to localized venous congestion and bright, engorged sulcal vessels.

## Exam-Ready Summary Rules
*   **The FLAIR Equation:** Think of FLAIR as **T2 minus free water**. 
*   **The Dark Test:** If a lesion is bright on T2 but becomes *dark* on FLAIR, it is simply a collection of normal CSF (e.g., arachnoid cyst, enlarged Virchow-Robin space, or porencephalic cyst).
*   **The Bright Test:** If a lesion is bright on T2 and remains *bright* on FLAIR, it is true pathology (e.g., edema, tumor, demyelination, or an epidermoid cyst).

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
