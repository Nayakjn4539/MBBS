---
status: pending
tags: []
subject: Biochemistry
topic: Lipid Chemistry
up: 231
---
# Pulmonary surfactant

### Composition of Pulmonary Surfactant

Pulmonary surfactant is a highly specialized, surface-active complex composed primarily of lipids and a small percentage of specific proteins. It forms a hydrophobic film at the air-liquid interface of the pulmonary [[alveoli]].

| Component | Approximate Percentage | Key Constituents |
| :--- | :--- | :--- |
| **Lipids** | 90% | **Dipalmitoyl phosphatidylcholine (DPPC)** (also known as [[dipalmitoyl lecithin]] or DPL) is the major component (>80% of the phospholipid fraction). Other lipids include phosphatidylglycerol, [[phosphatidylinositol]], and free [[cholesterol]]. |
| **Proteins** | 10% | Specific **surfactant proteins** (SP-A, SP-B, and SP-C) weighing 18- and 36-kDa. |

*Mnemonic:* **"Type TWO makes the GOO"** – Type II pneumocytes are the source of the surfactant "goo" that keeps the alveoli open. 

### Synthesis and Secretion

*   **Cellular Origin:** Surfactant is synthesized and secreted by **Type II pneumocytes** (also called granular pneumocytes), which are specialized round epithelial cells lining the alveoli.
*   **Intracellular Storage:** Newly synthesized surfactant lipids and proteins are packaged and stored within the cell in specialized organelles called **lamellar bodies** (lamellar inclusion bodies).
*   **Secretion:** The contents of the lamellar bodies are secreted into the alveolar space via [[exocytosis]], where they unravel to form a functional lipid monolayer.

> [!warning] Diagram Alert
> Anatomy of a pulmonary alveolus showing Type I and Type II pneumocytes with the secreted surfactant lipid monolayer at the air-liquid interface

### Mechanism of Action and Functions

The unique lipid chemistry of dipalmitoyl lecithin—specifically the presence of two saturated palmitic acid (16:0) residues at the sn-1 and sn-2 positions—allows the molecules to pack tightly together. 

*   **Reduction of Surface Tension:** The amphipathic phospholipid molecules align themselves with their polar heads in the aqueous fluid and their hydrophobic tails facing the alveolar air. This alignment dramatically decreases the surface tension of the fluid layer.
*   **Prevention of Alveolar Collapse:** By reducing surface tension, surfactant prevents [[atelectasis]] (collapse of the alveoli) at the end of the expiration phase of breathing.
*   **Reduction of Work of Breathing:** The presence of surfactant significantly reduces the pressure and energy required to reinflate the alveoli during inspiration.
*   **Film Stabilization:** The surfactant proteins assist in organizing the phospholipid film and maintaining its flexibility and stability during the respiratory cycle. 

### Assessment of Fetal Lung Maturity (L/S Ratio)

The development of the fetal surfactant system is a critical milestone in gestational maturation, and its progression can be monitored via the [[amniotic fluid]].

*   **Timeline of Synthesis:** Before the 28th week of gestation, the fetal lung primarily synthesizes [[sphingomyelin]]. At the 24th week, Type II pneumocytes appear and begin to produce lamellar bodies. From the 32nd week onward, the synthesis of lecithin (DPPC) surges sharply.
*   **Lecithin-sphingomyelin ratio (L/S Ratio):** The relative concentration of lecithin to sphingomyelin in the amniotic fluid is used as a clinical index of fetal lung maturity.
    *   **L/S Ratio < 1.5:** Indicates lung immaturity and a high risk of respiratory distress.
    *   **L/S Ratio $\ge$ 2.0:** Indicates full pulmonary maturity, typically achieved at about 34 weeks of gestation.

### Clinical Significance

#### 1. Infant Respiratory Distress Syndrome (IRDS)
*   **Pathophysiology:** Also known as [[Acute Respiratory Distress Syndrome|hyaline membrane disease]], IRDS is a major cause of neonatal morbidity and mortality in premature infants. It is caused by an insufficiency of pulmonary surfactant due to the immaturity of Type II pneumocytes. Without adequate dipalmitoyl lecithin, the alveoli collapse, leading to hypoxia and severe breathing difficulties.
*   **Prevention and Treatment:** 
    *   **Antenatal:** Administration of [[Topical and Systemic Corticosteroids|corticosteroids]] (e.g., [[dexamethasone]]) to the mother prior to elective premature delivery accelerates the maturation of the fetal lungs and stimulates surfactant production.
    *   **Postnatal:** Exogenous administration of natural or artificial [[Pulmonary Surfactant|surfactant]] via intratracheal instillation directly into the newborn's lungs effectively reduces surface tension. 

#### 2. Adult Respiratory Distress Syndrome (ARDS)
*   **Pathophysiology:** ARDS can occur in adults when Type II pneumocytes are damaged or destroyed, leading to a secondary insufficiency of surfactant. 
*   **Etiology:** This cellular destruction can occur as an adverse side effect of immunosuppressive medications or [[Chemotherapy of Multi-bacillary Leprosy|chemotherapy]] drugs (such as [[Bleomycins|bleomycin]]), or secondary to severe lung trauma, sepsis, or inflammation.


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
