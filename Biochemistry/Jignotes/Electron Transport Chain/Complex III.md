---
status: pending
tags: []
subject: Biochemistry
topic: Electron Transport Chain
up: 260
---

# Complex III of the Electron Transport Chain

Complex III is the third major multiprotein complex of the electron transport chain (ETC) located in the [[ATP Synthase|inner mitochondrial membrane]]. It plays a critical role in cellular respiration by facilitating the transfer of electrons and pumping protons to generate an electrochemical gradient. 

### Nomenclature
Complex III is known by several alternative names based on its structural components and catalytic functions:
*   **Q-Cytochrome c oxidoreductase**
*   **Ubiquinol-cytochrome c reductase**
*   **Cytochrome bc1 complex**
*   **CoQ-cytochrome c reductase**

---

### Structural Composition
Complex III is a highly organized transmembrane structure that contains multiple redox centers necessary for electron transfer. The major prosthetic groups and components include:
1.  **Cytochrome b**: Contains two distinct b-type hemes:
    *   **b_H (High-potential heme)**: +0.50 V.
    *   **b_L (Low-potential heme)**: 0.10 V.
2.  **Rieske iron-sulfur center** (Fe-S center): Acts as a vital electron carrier within the complex.
3.  **Cytochrome c1**: Contains a c-type heme (cyt c1).

> [!warning] Diagram Alert
> Structure of Complex III embedded in the inner mitochondrial membrane, highlighting Cytochrome b, the Rieske Fe-S center, and Cytochrome c1 interacting with Ubiquinol and Cytochrome c

---

### Biological Function and Mechanism
The primary function of Complex III is to catalyze the transfer of electrons from ubiquinol (the reduced form of [[Coenzyme Q]] or QH2) to [[cytochrome c]], a mobile water-soluble electron carrier. 

#### The Q Cycle
The mechanism of electron transfer through Complex III is highly specialized and is known as the **Q cycle**. 
*   **The Challenge**: Ubiquinol (QH2) is a two-electron carrier, whereas cytochrome c can only accept one electron at a time.
*   **The Solution**: The Q cycle facilitates the switching from a two-electron carrier to a single-electron carrier. 
*   **Proton Pumping**: During this cycle, for every two electrons transferred from ubiquinol to two molecules of cytochrome c, **4 protons (4H+)** are pumped from the mitochondrial matrix out into the intermembrane space. 

**Energetics:** There is a large negative free energy change associated with this electron transfer (approximately 12 kcal/mol), providing the thermodynamic driving force to translocate the 4 protons.

---

### Inhibitors of Complex III
Certain toxic compounds and drugs can bind to Complex III and block the flow of electrons to cytochrome c, thereby arresting cellular respiration and [[Oxidative Phosphorylation|oxidative phosphorylation]]. 

| Inhibitor | Nature / Clinical Significance |
| :--- | :--- |
| **Antimycin A** | An antibiotic that completely blocks electron transfer from cytochrome b to cytochrome c1. |
| **[[Dimercaprol]]** (**BAL**) | Known as British anti-lewisite, utilized as an antidote for war gas and heavy metal poisoning, blocks electron transfer at Complex III. |
| **Naphthoquinone** | A chemical compound that acts as a specific site-III inhibitor. |
| **Phenformin** | A hypoglycaemic drug that inhibits transfer of electrons. |

> **Mnemonic for Complex III Inhibitors:**
> **A**ntimycin A, **B**AL, and **N**aphthoquinone **P**revent **C**omplex III!
> (**A**ntimycin, **B**AL, **N**aphthoquinone, **P**henformin, **C**omplex III)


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
