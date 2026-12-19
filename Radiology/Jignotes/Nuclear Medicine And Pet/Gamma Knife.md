---
status: pending
tags: []
subject: Radiology
topic: Nuclear Medicine And Pet
up: 194
---

# Gamma Knife

# Gamma Knife: Stereotactic Radiosurgery

## Definition and Core Concept
The **Gamma Knife** is a highly specialized piece of equipment used to perform **Stereotactic Radiosurgery (SRS)**. Despite the name "knife," no surgical incisions are made. Instead, this modality utilizes high-precision, stereotactically guided delivery of a massive dose of radiation in a **single fraction (one session)** to destroy a specific target within the brain. 

This contrasts heavily with conventional *fractionated radiotherapy*, which administers smaller doses of radiation spread out over multiple days or weeks to allow normal tissue to recover.

## Equipment and Mechanism of Action
The clinical success of the Gamma Knife relies on absolute precision, ensuring that the target receives a lethal dose of radiation while the surrounding healthy brain tissue receives minimal exposure.

*   **Radiation Source:** The Gamma Knife contains multiple radioactive **Cobalt-60** sources. Cobalt-60 is an artificial radioisotope (derived from naturally non-radioactive Cobalt-59) that undergoes radioactive decay to emit high-intensity gamma rays.
*   **Convergent Beam Geometry:** Individually, each gamma ray beam (or beamlet) is relatively weak and does not significantly damage the brain tissue it passes through. However, utilizing a specialized radiation focusing helmet, these multiple beams are directed from different angles to intersect at one precise focal point. The combined energy at this point of convergence creates a therapeutic, ablative dose of radiation.
*   **Localization and Immobilization:** Accurate localization of the target is initially mapped out using 3D CT or MRI scans. To ensure the beams hit the exact spatial coordinates, a **Leksell stereotactic head frame** is securely pinned to the patient's skull. This frame serves as both a completely rigid immobilization device and a highly accurate 3D reference grid.

## Clinical Indications
Because the Gamma Knife requires a completely rigid structure (the skull) to maintain stereotactic accuracy, it is strictly used for intracranial (brain) lesions. Non-brain tumors requiring precise stereotactic approaches are generally treated using modified Linear Accelerators (LINACs).

**Easy-to-Remember Mnemonic for Gamma Knife Indications: T-SCAMP**

*   **T** - **Trigeminal neuralgia**: A debilitating facial pain syndrome. *Please note: The precise physiological mechanism relies on focal radiation blunting the hyperactive pain signals at the nerve root, though you may want to independently verify this specific cellular mechanism as it extends beyond the provided sources.*
*   **S** - **Schwannomas**: Specifically Acoustic Schwannomas (also known as vestibular schwannomas), which are benign nerve sheath tumors affecting cranial nerve VIII (hearing and balance).
*   **C** - **Cerebral metastasis**: Secondary cancer spread to the brain, particularly solitary cerebral metastases. 
*   **A** - **Arteriovenous Malformations (AVMs)**: Abnormal, high-flow tangles of blood vessels in the brain. *Please note: The radiation induces gradual thickening of the vessel walls (endothelial proliferation), eventually cutting off blood flow and obliterating the AVM. You may want to independently verify this exact cellular mechanism as it is not explicitly detailed in the provided sources.*
*   **M** - **Meningiomas**: Typically small, benign tumors arising from the meninges (the protective layers surrounding the brain).
*   **P** - **Pituitary adenomas**: Benign tumors of the pituitary gland.

## Comparative Overview

| Feature | Conventional External Beam Radiotherapy | Gamma Knife (Stereotactic Radiosurgery) |
| --- | --- | --- |
| **Dosing Schedule** | Fractionated <br> (Multiple sessions over days/weeks) | Single, large therapeutic dose <br> (One session) |
| **Primary Source** | Linear Accelerators (LINAC) producing X-rays, or a single Cobalt-60 source | Multiple converging **Cobalt-60** sources emitting Gamma rays |
| **Anatomical Target** | Used for both intracranial (brain) and extracranial (body) tumors | Exclusively used for precise intracranial lesions |
| **Immobilization Technique** | Thermoplastic masks and surface markers | Rigid **Leksell frame** fixed directly to the skull |
| **Collateral Exposure** | Higher exposure to normal tissues lying in the path of the rigid beam | Minimal normal tissue damage due to sharply converging beamlets |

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
