---
status: pending
tags: []
subject: Biochemistry
topic: Lipid Chemistry
up: 207
---

# Phosphatidylserine

### Overview of Phosphatidylserine (PS)

Phosphatidylserine is a major glycerophospholipid (also known as a phosphoglyceride) that plays a crucial role as a structural and functional component of biological membranes. While it serves as a critical building block of the lipid bilayer, its most distinctive physiological role relates to [[apoptosis]] (programmed cell death) and cellular clearance mechanisms.

---

### Chemical Structure

Like all [[glycerophospholipids]], phosphatidylserine consists of a [[glycerol]] backbone.

- **sn-1 position:** Esterified to a saturated fatty acid (e.g., palmitic acid or [[stearic acid]]).
- **sn-2 position:** Esterified to an unsaturated fatty acid (e.g., oleic acid or [[arachidonic acid]]).
- **sn-3 position:** Attached to a phosphate group, which forms a phosphodiester bridge with the hydroxyl group of the amino acid [[serine]].

**Charge:** At a physiological pH of 7.4, phosphatidylserine carries a **net charge of -1**, making it an acidic phospholipid. The negatively charged phosphate and carboxyl groups outweigh the positively charged amino group of the serine moiety.

> [!warning] Diagram Alert
> molecular structure of phosphatidylserine highlighting the glycerol backbone, the two fatty acid tails, the phosphate group, and the serine head group

---

### Subcellular Location & Membrane Asymmetry

The distribution of [[phospholipids]] within the [[plasma membrane]] is highly asymmetric.

- **Inner Leaflet (Cytosolic side):** In a healthy, viable cell, phosphatidylserine and [[phosphatidylethanolamine]] (the aminophospholipids) are preferentially sequestered in the inner leaflet facing the [[cytoplasm]].
- **Enzymatic maintenance:** This strict asymmetry is maintained by ATP-dependent flippases (aminophospholipid translocases), which actively transport phosphatidylserine from the outer leaflet back to the inner leaflet.

| Phospholipid Type            | Predominant Location in Healthy Plasma Membrane | Net Charge at pH 7.4 |
| :--------------------------- | :---------------------------------------------- | :------------------- |
| **Phosphatidylserine**       | Inner leaflet                                   | -1                   |
| **Phosphatidylethanolamine** | Inner leaflet                                   | 0 (Zwitterionic)     |
| **[[Phosphatidylcholine]]**  | Outer leaflet                                   | 0 (Zwitterionic)     |
| **[[Sphingomyelin]]**        | Outer leaflet                                   | 0 (Zwitterionic)     |

---

### Biological Roles & Clinical Significance

#### 1. The "Eat Me" Signal in Apoptosis and Cell Aging

- When a cell undergoes apoptosis or when red blood cells undergo normal aging, the plasma membrane loses its strict asymmetry.
- Scramblases are activated (and flippases are inhibited), allowing phosphatidylserine to rapidly flip to the **outer leaflet** (extracellular face).
- Exposure of phosphatidylserine on the cell surface acts as an **"eat me" signal** to [[macrophages]].
- Macrophages possess specific phosphatidylserine receptors that bind the exposed lipid, triggering [[Phagocytosis\|phagocytosis]] to clear the dead or dying cells without initiating a damaging [[Termination of Acute Inflammatory Response|inflammatory response]].

#### 2. Signal Transduction & Membrane Charge

- The negative charge of phosphatidylserine on the inner leaflet is crucial for the recruitment and docking of specific intracellular signaling proteins.
- Enzymes such as protein kinase C require interaction with phosphatidylserine and diacylglycerol for full activation at the [[cell membrane]].

#### 3. Blood Coagulation

- Activated [[platelets]] also expose phosphatidylserine on their outer surface. This negatively charged surface provides a catalytic scaffold for the assembly of coagulation factors (e.g., the tenase complex and prothrombinase complex), playing an essential role in blood clotting.

> [!warning] Diagram Alert
> cellular diagram demonstrating a healthy cell with phosphatidylserine on the inner leaflet, transitioning to an apoptotic cell with phosphatidylserine exposed on the outer leaflet being recognized by a macrophage

---

### Biosynthesis & Metabolism

In mammals, phosphatidylserine is not synthesized _de novo_ from CDP-diacylglycerol (unlike in bacteria or yeast). Instead, it is generated via a base exchange reaction (head-group exchange) from existing phospholipids in the [[endoplasmic reticulum]].

**1. Synthesis (Base Exchange):**

- Enzyme: **Phosphatidylserine synthase 1 (PSS1)** or **Phosphatidylserine synthase 2 (PSS2)**.
- Process: These Ca2+-dependent enzymes catalyze the exchange of the polar head group of either phosphatidylcholine or phosphatidylethanolamine with free serine.
- _Reaction:_ `Phosphatidylethanolamine + Serine ⇌ Phosphatidylserine + Ethanolamine

**2. Degradation/Conversion:**

- Enzyme: **Phosphatidylserine decarboxylase**.
- Process: In the [[mitochondria]], phosphatidylserine can be decarboxylated to form phosphatidylethanolamine, simultaneously releasing carbon dioxide.
- _Reaction:_ `Phosphatidylserine → Phosphatidylethanolamine + CO2`

---

### Mnemonic for Phosphatidylserine

> **"PS: P**hosphatidyl**S**erine points **P**rivately **S**outh (inside the cell), until it says **P**lease **S**wallow (apoptosis)!"
>
> _Explanation:_ **PS** stays on the inside of the cell membrane, but when a cell dies, it flips to the outside to tell macrophages "Please Swallow" (eat me).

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
