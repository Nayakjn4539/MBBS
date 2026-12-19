---
status: pending
tags: []
subject: Biochemistry
topic: Electron Transport Chain
up: 267
---

# Cytochromes

### Overview of Cytochromes

Cytochromes are a specialized group of iron-containing hemoproteins that function as vital [[electron carriers]] within the Electron Transport Chain (ETC). They are primarily located embedded within the [[ATP Synthase|inner mitochondrial membrane]]. 

*   **Core Structure:** Their prosthetic group is [[heme]], which consists of a porphyrin ring coordinated with an central iron atom.
*   **Mechanism of Action:** They transfer electrons through reversible oxidation-reduction reactions. During this process, the central iron atom rapidly oscillates between the oxidized ferric state ($Fe^{3+}$) and the reduced ferrous state ($Fe^{2+}$). 
*   **Classification:** They are classified into three major classes—Cytochrome a, Cytochrome b, and [[Cytochrome c]]—distinguished by differences in their light absorption spectra.

> [!warning] Diagram Alert
> flow of electrons through the cytochromes in the inner mitochondrial membrane

### Role of Cytochromes in the Electron Transport Chain

In the Electron Transport Chain, electrons flow from electronegative components to more electropositive components. The cytochromes are organized sequentially based on their redox potential, ensuring a unidirectional flow of electrons toward molecular oxygen. 

#### 1. Complex III (CoQ-Cytochrome c Oxidoreductase)
*   **Cytochrome Components:** Contains Cytochrome b and Cytochrome c1.
*   **Function:** Transfers electrons from reduced [[Coenzyme Q]] (Ubiquinol) to Cytochrome c.
*   **Proton Pumping:** As electrons pass through this complex via the Q cycle, 4 protons ($H^+$) are pumped into the intermembrane space.

#### 2. Cytochrome c
*   **Characteristics:** A small, water-soluble, highly conserved mobile [[Squalene Pathway|electron carrier]].
*   **Function:** It is not embedded tightly within a large protein complex. Instead, it shuttles freely along the outer surface of the inner mitochondrial membrane, collecting electrons from [[Complex III]] and delivering them to [[Complex IV]].

#### 3. Complex IV (Cytochrome c Oxidase)
*   **Cytochrome Components:** Contains Cytochrome a and Cytochrome a3 (collectively referred to as Cytochrome aa3).
*   **Unique Features:** In addition to heme, this complex contains two copper centers ($Cu_A$ and $Cu_B$) that participate in electron transfer.
*   **Function:** It is the *only* component of the Electron Transport Chain capable of reacting directly with molecular oxygen ($O_2$), acting as the final electron acceptor. It transfers electrons to $O_2$, combining it with protons to form metabolic water ($H_2O$).
*   **Proton Pumping:** Pumps 2 protons ($H^+$) into the intermembrane space.

### Summary of Cytochrome Organization in ETC

| ETC Component | Associated Cytochromes | Mobile or Fixed? | Primary Function |
| :--- | :--- | :--- | :--- |
| **Complex III** | Cytochrome b, Cytochrome c1 | Fixed in membrane | Oxidizes Coenzyme Q; reduces Cytochrome c |
| **Cytochrome c** | Cytochrome c | Mobile carrier | Shuttles electrons from Complex III to Complex IV |
| **Complex IV** | Cytochrome a, Cytochrome a3 | Fixed in membrane | Reduces molecular oxygen to water |

> **Mnemonic for the sequence of Cytochromes in the ETC:**
> **B**ig **C**ats **C**an **A**lways **A**ttack 
> (**b** $\rightarrow$ **c1** $\rightarrow$ **c** $\rightarrow$ **a** $\rightarrow$ **a3**)

### Clinical Significance and Inhibitors

Because Complex IV (Cytochrome c oxidase) is the terminal step in the Electron Transport Chain, blocking its function completely halts cellular respiration and [[Oxidative Phosphorylation|oxidative phosphorylation]], which is rapidly fatal. 

Highly toxic inhibitors that specifically bind to the ferric iron or copper centers in Cytochrome aa3 include:
*   **[[Cyanide Poisoning|Cyanide]] ($CN^-$)**
*   **[[Carbon monoxide]] (CO)**
*   **Hydrogen sulfide ($H_2S$)**
*   **Sodium azide ($NaN_3$)**

Binding of these agents prevents the transfer of electrons from Cytochrome a3 to molecular oxygen, causing all preceding electron carriers to remain in a reduced state and halting ATP synthesis.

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
