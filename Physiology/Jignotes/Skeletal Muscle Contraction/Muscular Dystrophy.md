---
status: pending
tags: []
subject: Physiology
topic: Skeletal Muscle Contraction
up: 101
---

# Muscular Dystrophy

Muscular dystrophy (MD) encompasses a group of genetically determined, progressive degenerative muscle diseases. The fundamental pathophysiology involves genetic mutations that affect the components of the dystrophin-glycoprotein complex, leading to instability and degeneration of skeletal muscle fibers. 

### Normal Physiology of Dystrophin in Muscle Contraction
To understand the pathology of muscular dystrophy, it is critical to understand the normal role of the [[Muscular Dystrophy|dystrophin]] protein during [[Mechanism of Skeletal Muscle Contraction\|muscle contraction]].
*   **Structure and Location:** Dystrophin is a large, 427-kDa protein located on the intracellular surface of the [[sarcolemma]]. Though it represents only a small fraction (0.025%) of muscle protein, its role is vital. 
*   **Mechanical Function:** It binds to several integral membrane glycoproteins to form the dystrophin-glycoprotein complex. This complex acts as a vital structural bridge, linking the subsarcolemmal cytoskeleton (actin filaments) of the muscle cell to the [[Pathogenesis of Atherosclerosis|extracellular matrix]].
*   **Protection:** By anchoring the internal contractile machinery to the external environment, dystrophin stabilizes the sarcolemma and prevents contraction-induced injury or muscle cell rupture during active movement.
*   **Cell Signaling:** The dystrophin-glycoprotein complex also acts as a scaffold for cell signaling cascades and houses important enzymes such as nitric oxide synthase.

> [!warning] Diagram Alert
> structural organization of the dystrophin glycoprotein complex linking the intracellular cytoskeleton to the extracellular matrix

### Major Types of Muscular Dystrophies

#### 1. Duchenne Muscular Dystrophy (DMD)
[[Duchenne muscular dystrophy]] is the most common and severe form of the disease, affecting approximately 1 in 3,500 boys.
*   **Genetics:** It is an X-linked recessive disease primarily affecting male children. The disease is caused by a defect or deletion in the dystrophin gene, resulting in the complete absence of the dystrophin protein in skeletal muscle, smooth muscle, [[cardiac muscle]], the brain, and the [[retina]].
*   **Clinical Features:**
    *   **Progressive Muscular Weakness:** Becomes clinically apparent by 4 years of age. 
    *   **Muscle Pseudohypertrophy:** Enlargement of affected muscles, particularly the calf muscles and pelvifemoral muscles, due to fat and connective tissue replacing degenerated muscle fibers. 
    *   **Cardiac Involvement:** Often accompanied by cardiomegaly.
    *   **Prognosis:** Severe [[Kwashiorkor|muscle wasting]] generally renders patients wheelchair-bound by age 12. The disease is typically fatal in adulthood (usually between ages 30 to 40) due to respiratory failure.

#### 2. Becker Muscular Dystrophy (BMD)
[[Becker muscular dystrophy]] is a milder variant of the disease. 
*   **Pathophysiology:** Unlike DMD, the dystrophin protein is not completely absent; instead, it is present but is structurally altered or significantly reduced in amount.
*   **Clinical Features:** Patients experience a slower progression of muscle weakness and generally have a longer life expectancy compared to those with DMD.

#### 3. Limb-Girdle Muscular Dystrophies
*   **Pathophysiology:** This heterogeneous group of dystrophies is caused by mutations in the genes coding for the sarcoglycans or other accessory proteins of the dystrophin-glycoprotein complex. 

### Comparison Table: Duchenne vs. Becker Muscular Dystrophy

| Feature | Duchenne Muscular Dystrophy | Becker Muscular Dystrophy |
| :--- | :--- | :--- |
| **Protein Status** | Complete absence of dystrophin | Dystrophin is present but altered/reduced |
| **Inheritance Pattern** | X-linked recessive inheritance | X-linked recessive inheritance |
| **Onset of Symptoms** | Early childhood (around age 4) | Later onset, variable |
| **Clinical Progression** | Rapid and severe | Slower and milder |
| **Life Expectancy** | Typically fatal by age 30-40 | Often survive well into adulthood |

**Mnemonic to remember the difference:**
*   **D**uchenne = **D**eleted Dystrophin, **D**eadly (Severe, absent protein).
*   **B**ecker = **B**adly formed Dystrophin, **B**enign (Milder, altered/reduced protein).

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
