---
status: pending
tags: []
subject: Pathology
topic: Central Nervous System
up: 1064
---

# Leukodystrophies

### **Overview of Leukodystrophies**
- **Definition**: Leukodystrophies are a group of inherited metabolic disorders characterized by mutations in enzymes necessary for the production or maintenance of [[Signal Transmission in Myelinated Fibers|myelin]] within the central nervous system. 
- **Pathology**: The defective myelin metabolism leads to diffuse demyelination and marked gliosis in the white matter. Because the primary underlying defect is the failure to properly form or maintain myelin, these conditions are distinctly classified as **dysmyelinating diseases** (distinguishing them from classic demyelinating diseases where previously normal myelin is destroyed). 
- **Etiology**: They are caused by specific inherited [[Adrenal Glands - Adrenogenital Syndrome#Enzyme Deficiencies|enzyme deficiencies]].

> [!warning] Diagram Alert
> Flowchart comparing the pathogenesis of Dysmyelinating diseases (Leukodystrophies) vs. Demyelinating diseases (e.g., Multiple Sclerosis), highlighting normal vs abnormal myelin production and the cellular structures involved.

### **Specific Types of Leukodystrophies**

#### **1. Metachromatic Leukodystrophy**
- **Genetics**: Autosomal recessive inheritance.
- **Defect**: Deficiency of the enzyme **arylsulfatase**.
- **Pathogenesis**: Without functional arylsulfatase, myelin cannot be appropriately degraded. This leads to an abnormal accumulation of sulfatides within the [[lysosomes]] of oligodendrocytes.
- **Key Features**: 
  - It is the most common leukodystrophy.
  - It is biochemically classified as a lysosomal storage disease.

> **Mnemonic**: **MAC** 
> **M**etachromatic leukodystrophy is due to **A**rylsulfatase deficiency and is the most **C**ommon!

#### **2. Krabbe Disease (Globoid Cell Leukodystrophy)**
- **Genetics**: Autosomal recessive inheritance.
- **Defect**: Deficiency of the enzyme **galactocerebroside beta-galactosidase**.
- **Pathogenesis**: The inability to catabolize galactocerebroside leads to its toxic accumulation primarily within [[macrophages]].
- **Key Features**: 
  - The engorged, lipid-laden macrophages aggregate in the white matter and are morphologically termed **globoid cells** (hence its alternative name, globoid cell leukodystrophy).

> **Mnemonic**: Mr. **Krabbe** is out of this **Galaxy**! 
> (**Krabbe disease** is caused by a **Galacto**cerebroside $\beta$-galactosidase deficiency).

#### **3. Adrenoleukodystrophy**
- **Genetics**: X-linked defect (predominantly affects males).
- **Defect**: Impaired addition of **[[Co-enzymes|coenzyme A]]** to **long-chain fatty acids**.
- **Pathogenesis**: The failure to appropriately modify and metabolize these [[fatty acids]] leads to their progressive buildup. 
- **Key Features**:
  - The toxic accumulation of fatty acids specifically damages the **[[Adrenal Glands - Anatomy and Physiology|adrenal glands]]** and the **white matter** of the brain. 

> **Mnemonic**: **Adreno-Leuko-dystrophy**
> **Adreno** = Damages adrenal glands
> **Leuko** = Damages white matter
> "Boys (X-linked) with long chains (long-chain fatty acids) need coenzymes (coenzyme A)."

#### **4. Sudanophilic Leukodystrophy**
- Another recognized variant of the dysmyelinating diseases characterized by diffuse demyelination, though less commonly tested than the variants above.

### **Summary of Key Leukodystrophies**

| **Disease** | **Enzyme/Metabolic Defect** | **Accumulated Substance / Key Finding** | **Inheritance** |
| :--- | :--- | :--- | :--- |
| **[[Metachromatic leukodystrophy]]** | Arylsulfatase deficiency | Accumulates in lysosomes of oligodendrocytes | [[Autosomal recessive]] |
| **Krabbe disease** | Galactocerebroside beta-galactosidase deficiency | Galactocerebroside accumulates in macrophages | Autosomal recessive |
| **Adrenoleukodystrophy** | Defect adding coenzyme A to long-chain fatty acids | Accumulation damages white matter and adrenal glands | X-linked |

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
