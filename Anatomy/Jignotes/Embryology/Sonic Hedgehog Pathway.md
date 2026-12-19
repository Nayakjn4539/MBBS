---
status: pending
tags: []
subject: Anatomy
topic: Embryology
up: 156
---

# Sonic Hedgehog Pathway

### Sonic Hedgehog (SHH) Pathway

**Mechanism of Action**
*   The Hedgehog (Hh) signalling pathway is essential for switching Gli (Glioma) factors from transcriptional repressors into activators in the cytoplasm.
*   Sonic hedgehog (Shh) acts as a ligand and binds to the receptor PTCH1 (PaTCHed Homologue 1).
*   Binding to PTCH1 initiates a signal through SMO (SMOothened), a critical transmembrane protein. 
*   When SMO is activated, full-length Gli2A translocates to the cell nucleus to regulate Hh-specific gene transcription (such as the expression of cyclin D, cyclin E, and Myc).
*   If SMO is absent or inactive, a protein called Sufu (SUppressor of FUsed) allows the truncated Gli3 repressor to block Hh-specific gene expression.

> [!warning] Diagram Alert
> Flowchart demonstrating the Sonic Hedgehog (SHH) signaling pathway mechanism involving PTCH1 receptor, SMO transmembrane protein, and Gli transcription factors

### Embryological Functions of Sonic Hedgehog

**1. [[Central Nervous System]] and [[Neural Tube]] Development**
*   SHH is highly expressed in the [[notochord]].
*   It functions to ventralise the developing neural tube, which directly induces the formation of the basal plate (also known as the motor plate).

**2. Eye Development and Forebrain Separation**
*   SHH is expressed in the midline of the embryo during cranial development.
*   It is responsible for subdividing the singular eyefield region of the neurectoderm into bilateral domains, which ensures the proper formation of two separate eyes.

**3. Limb Development**
*   SHH mediates the polarizing activity of the zone of polarizing activity (ZPA) within the developing limb bud.
*   An expansion-based temporal Shh gradient specifies vertebrate digit identities along the anteroposterior axis of the limbs.

**4. Ear Development**
*   Along with Wnt signaling, SHH is required for the proper formation of the [[semicircular canals]] and the [[cochlear duct]] within the developing internal ear.

**5. Pharyngeal Arch Formation**
*   SHH controls the lateral migration of pharyngeal endodermal cells, which is a crucial step in forming the [[pharyngeal pouches]].

### Clinical Significance and Pathology

**Deficiency or Loss of SHH Function:**
*   **Holoprosencephaly**: A severe midline defect caused by the incomplete separation of the [[prosencephalon]] (forebrain) due to a loss of SHH function.
*   **Cyclopia**: A severe facial anomaly characterized by the presence of a single, fused eye; this directly results from the failure of the midline eyefield subdivision by SHH.

**General Hedgehog Signalling Pathway Dysfunctions:**
*   **Gorlin syndrome** (Nevoid basal-cell carcinoma syndrome).
*   **[[Basal cell carcinoma]]** in the skin.
*   **[[Medulloblastoma]]**.

**Mnemonic for SHH Functions:**
To remember the primary roles of **SHH**, think of **SHH**:
*   **S** – **S**eparates the eyefields (prevents cyclopia) and **S**omites.
*   **H** – **H**and/limb digits (specifies digits via the zone of polarizing activity).
*   **H** – **H**ead (midline prosencephalon separation) & **H**orn (ventralises the neural tube to form the anterior motor horn/basal plate).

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
