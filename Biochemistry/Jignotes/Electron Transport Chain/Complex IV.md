---
status: pending
tags: []
subject: Biochemistry
topic: Electron Transport Chain
up: 261
---


# Complex IV (Cytochrome c Oxidase)

Complex IV, also known as cytochrome c oxidase, is the terminal multiprotein enzyme complex of the electron transport chain located in the [[ATP Synthase|inner mitochondrial membrane]]. It plays a critical role in cellular respiration by capturing electrons and driving the final reduction of molecular oxygen into water.

### Structural Organization
*   **Protein Components:** Complex IV is tightly bound to the inner mitochondrial membrane and exists as a large, multiprotein complex. 
*   **Redox Centers:** The functional unit is primarily composed of two heme groups and two copper ions, giving it four distinct redox centers:
    1.  $Cu_A$ (Copper A center)
    2.  Cytochrome a
    3.  Cytochrome a3
    4.  $Cu_B$ (Copper B center)
*   The actual catalytic core where oxygen binds and is reduced is the binuclear center formed by **cytochrome a3** and **$Cu_B$**.

> [!warning] Diagram Alert
> flowchart showing electron transfer from cytochrome c through the copper a center to cytochrome a then to cytochrome a3 and copper b center ending at molecular oxygen

### Mechanism of Action and Electron Flow
Complex IV acts as the final sink for electrons in the mitochondrial matrix, coupling electron transfer to the pumping of protons.

1.  **Electron Collection:** Complex IV collects electrons from [[cytochrome c]], a mobile, water-soluble electron carrier that brings electrons from [[Complex III]].
2.  **Sequential Electron Transfer:** The sequence of electron transfer through the complex occurs strictly in the following order:
    *   Cytochrome c $\rightarrow$ $Cu_A$ $\rightarrow$ Cytochrome a $\rightarrow$ Cytochrome a3 $\rightarrow$ $Cu_B$ $\rightarrow$ $O_2$
3.  **Final Reduction:** Four electrons are sequentially accepted from four molecules of reduced cytochrome c and passed to molecular oxygen ($O_2$) along with four protons ($H^+$) from the mitochondrial matrix to form two molecules of water ($H_2O$).
    *   *Reaction:* $4 H^+ + O_2 + 4 Cyt. c(Fe^{2+}) \rightarrow 2 H_2O + 4 Cyt. c(Fe^{3+})$
4.  **Proton Pumping:** As electrons flow through the complex, the energy released is used to pump protons (2 $H^+$ per electron pair) from the mitochondrial matrix into the intermembrane space. This contributes to the electrochemical gradient (proton motive force) necessary to drive ATP synthesis via ATP synthase.

### Inhibitors of Complex IV
Inhibitors of this complex are highly lethal because they bring cellular respiration to a complete standstill, preventing oxygen utilization and halting ATP production.

| Inhibitor | Mechanism of Toxicity |
| :--- | :--- |
| **[[Cyanide Poisoning\|Cyanide]] ($CN^-$)** | Binds tightly to the ferric ($Fe^{3+}$) form of cytochrome a3, blocking electron transfer to oxygen. |
| **[[Carbon monoxide]] ($CO$)** | Binds to the ferrous ($Fe^{2+}$) form at the oxygen-binding site of cytochrome oxidase. Can be reversed by bright illumination with light. |
| **Hydrogen sulfide ($H_2S$)** | A classic toxic gas that potently inhibits the terminal transfer of electrons. |
| **Sodium azide ($NaN_3$)** | Directly inhibits cytochrome oxidase, ceasing the electron transport chain. |

> **Mnemonic for Complex IV Inhibitors:**
> **"4 C's of Complex 4"**
> **C**omplex **IV** is blocked by:
> **C**yanide
> **C**arbon monoxide
> **C**ydrogen sulfide (Hydrogen sulfide)
> a**Z**ide (Na**N3**)

### Clinical Correlation: [[Cyanide Poisoning]]
*   **Pathogenesis:** Cyanide binds to the $Fe^{3+}$ of cytochrome oxidase, instantly blocking the electron transport chain. This prevents oxygen utilization, leading to rapid tissue anoxia and a shift to anaerobic metabolism, which results in severe [[Metabolic Acidosis|lactic acidosis]].
*   **Common Sources:** Smoke inhalation from fires, industrial trades (electroplating, mining), and chemical exposure. 
*   **Treatment Strategy:** The goal is to quickly pull the cyanide away from Complex IV. 
    1.  Administer **amyl nitrite** and **sodium nitrite**, which purposely induce the formation of **methemoglobin** (contains $Fe^{3+}$ instead of $Fe^{2+}$). 
    2.  Methemoglobin strongly competes with cytochrome a3 for cyanide, forming cyanmethemoglobin and freeing Complex IV to resume respiration.
    3.  Administer **sodium thiosulfate**, which safely converts cyanide into thiocyanate, a compound readily excreted in the urine.
    4.  Administer **hydroxocobalamin**, which directly binds cyanide to form cyanocobalamin (Vitamin B12), which is also excreted renally.

---

```dataviewjs
const current = dv.current();

// 1. TEMPLATE PROTECTION
if (current.file.folder.toLowerCase().includes("template")) {
    dv.paragraph("❄️ *Template View: Navigation disabled.*");
} else {
    const upValue = parseFloat(current.up);

    // 2. CHECK FOR VALID NUMBER
    if (!isNaN(upValue)) {
        
        // 3. GET SUBJECT FOLDER
        const subjectFolder = current.file.folder.split("/")[0];

        // 4. FETCH AND SORT NOTES
        const series = dv.pages(`"${subjectFolder}"`)
            .where(p => p.up !== undefined && !isNaN(parseFloat(p.up)))
            .sort(p => parseFloat(p.up), 'asc');

        // 5. FIND NEIGHBORS
        const currentIndex = series.findIndex(p => p.file.path === current.file.path);

        const prevPage = currentIndex > 0 ? series[currentIndex - 1] : null;
        const nextPage = currentIndex < series.length - 1 ? series[currentIndex + 1] : null;

        // 6. RENDER CLICKABLE LINKS (Pure Markdown)
        let nav = "---\n**";
        
        if (prevPage) {
            nav += `← [[${prevPage.file.path}|${prevPage.up}. ${prevPage.file.name}]]`;
        } else {
            nav += `⏺ Start of Subject`;
        }

        // Add spacing and a divider between the links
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
