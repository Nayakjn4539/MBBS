---
status: pending
tags: []
subject: Pathology
topic: Peripheral Nerves And Skeletal Muscles
up: 1009
---


# Becker Muscular Dystrophy (BMD)

### Definition
Becker Muscular Dystrophy is an inherited, progressive primary muscle disease characterized by the progressive wasting and weakness of skeletal muscles. It is a less severe and slower-progressing variant of [[Duchenne Muscular Dystrophy]] (DMD).

### Genetics and Inheritance
*   **Inheritance Pattern:** X-linked recessive inheritance (predominantly affects males, while females are usually carriers).
*   **Defective Gene:** Mutations occur in the dystrophin gene located on the short arm of the X chromosome (Xp21). 
*   **Protein Status:** Unlike DMD, where there is a complete absence of the protein, BMD is characterized by the production of a truncated, partially functional, or reduced amount of dystrophin protein.

### Pathogenesis
1. **Normal Function:** Dystrophin is a large structural protein that links the muscle cytoskeleton (actin) to the [[Pathogenesis of Atherosclerosis|extracellular matrix]] via the transmembrane dystrophin-glycoprotein complex.
2. **Defective Function:** The reduced or abnormal dystrophin protein in BMD fails to adequately stabilize the muscle cell membrane (sarcolemma) during repeated cycles of muscle contraction and relaxation.
3. **Cellular Injury:** This instability leads to membrane tears, abnormal calcium influx, and subsequent continuous muscle fibre necrosis and degeneration.

> [!warning] Diagram Alert
> Flowchart illustrating the dystrophin-glycoprotein complex connecting the muscle cytoskeleton to the extracellular matrix, highlighting membrane tearing and calcium influx due to defective dystrophin

### Clinical Features
*   **Age of Onset:** Typically presents in late childhood or adolescence (later onset compared to DMD).
*   **Muscle Weakness:** Progressive proximal muscle weakness, usually beginning in the pelvic girdle and thighs before affecting the shoulder girdle.
*   **Calf Pseudohypertrophy:** Prominent enlargement of the calf muscles, which is actually due to the replacement of degenerated muscle by fibrofatty tissue rather than true muscle hypertrophy.
*   **Progression:** Milder clinical course. Patients usually remain ambulatory well into early or late adulthood.
*   **Cardiac Manifestations:** High risk of developing [[dilated cardiomyopathy]], which can sometimes be out of proportion to the degree of skeletal muscle weakness.

### Morphologic and Histopathologic Features
The microscopic findings in BMD show ongoing cycles of muscle damage and repair:
*   **Fibre Size Variation:** Marked variation in muscle fibre size (anisocytosis) with an admixture of hypertrophied and atrophied fibres.
*   **Degeneration:** Muscle fibre necrosis with accompanying [[Phagocytosis|phagocytosis]] by macrophages.
*   **Regeneration:** Presence of regenerating muscle fibres (characterized by internalized nuclei and basophilic cytoplasm).
*   **End-Stage Changes:** Progressive replacement of muscle parenchyma by interstitial fibrosis and adipose tissue.
*   *Key Differentiating Feature:* Enlarged, rounded hyaline fibres (hypercontracted fibres with loss of cross-striations) are common in DMD but are generally *rare* in BMD.

### Laboratory Diagnosis
*   **Serum Creatine Kinase (CK):** Markedly elevated in the early stages of the disease due to muscle breakdown. However, CK levels progressively decline as functional muscle tissue is eventually replaced by fat and fibrous tissue.
*   **Muscle Biopsy:** 
    *   Routine stains (H&E) reveal dystrophic changes (necrosis, regeneration, and fibrofatty replacement).
    *   **[[Immunohistochemistry]]:** Shows patchy, reduced, or interrupted membrane staining for dystrophin, distinguishing it from DMD (which shows complete absence of staining).
*   **[[Molecular Diagnostics|Genetic Testing]]:** Detection of the dystrophin gene mutation using [[recombinant DNA technology]] (e.g., PCR or Southern blotting) is the definitive diagnostic test. It is also used for antenatal diagnosis.

---

### Mnemonic for Becker Muscular Dystrophy
To remember the key characteristics of BMD, use the mnemonic **BECKER**:
*   **B** - **Boys** primarily affected (X-linked recessive inheritance)
*   **E** - **Extended** survival (milder and slower progression than DMD)
*   **C** - **Calf** pseudohypertrophy
*   **K** - **Kinase** ([[Creatine Kinase]]) levels are elevated
*   **E** - **Early** heart evaluation needed (risk of dilated cardiomyopathy)
*   **R** - **Reduced** or abnormal dystrophin protein (not completely absent)

---

### Comparison: Becker vs. Duchenne Muscular Dystrophy

| Feature | Becker Muscular Dystrophy | Duchenne Muscular Dystrophy |
| :--- | :--- | :--- |
| **Inheritance** | X-linked recessive | X-linked recessive |
| **Dystrophin Status** | Reduced or mutated, but present | Completely absent |
| **Age of Onset** | Late childhood to adolescence | Early childhood (before 5 years) |
| **Clinical Course** | Slower progression, ambulatory into adulthood | Rapid progression, wheelchair-bound by early teens |
| **Hyaline Fibres** | Rare | Common |
| **Lifespan** | Near normal or slightly reduced | Significantly shortened (often fatal by 20s-30s) |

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
