---
status: pending
tags: []
subject: Biochemistry
topic: Electron Transport Chain
up: 262
---

# Electron Flow in Electron Transport Chain

The Electron Transport Chain (ETC), or respiratory chain, is the final common pathway in aerobic cells by which electrons derived from various substrates are transferred to molecular Oxygen. It is located in the [[ATP Synthase|inner mitochondrial membrane]] and is composed of a highly organized series of oxidation-reduction enzymes and electron carriers. 

#### Core Principles of Electron Flow
*   **Direction of Flow:** Electrons flow sequentially from components with a lower (more electronegative) redox potential to components with a higher (more electropositive) redox potential. 
*   **Ultimate Acceptor:** Molecular Oxygen serves as the final electron acceptor, getting reduced to form Water.
*   **Proton Pumping:** The energy released during this stepwise electron transfer is used to pump protons ($H^+$) from the mitochondrial matrix into the intermembrane space, creating an electrochemical gradient that drives [[Oxidative Phosphorylation\|oxidative phosphorylation]] via ATP synthase (Complex V).

> [!warning] Diagram Alert
> overview of the mitochondrial electron transport chain showing complexes I to IV, mobile carriers Coenzyme Q and Cytochrome c, and the flow of electrons to oxygen

### Major Complexes and Mobile Carriers

The ETC consists of four distinct, membrane-bound multi-protein complexes connected by two mobile electron carriers.

| Complex/Carrier | Name | Key Cofactors/Prosthetic Groups | Protons Pumped ($H^+$) |
| :--- | :--- | :--- | :--- |
| **[[Complex I]]** | NADH-CoQ reductase (NADH dehydrogenase) | FMN, Fe-S clusters | 4 |
| **[[Complex II]]** | Succinate-CoQ reductase | FAD, Fe-S clusters | 0 |
| **[[Coenzyme Q]]** | Ubiquinone (Mobile Carrier) | Isoprenoid tail (lipid-soluble) | N/A |
| **[[Complex III]]** | CoQ-Cytochrome c reductase | Cytochrome b, Cytochrome c1, Rieske Fe-S center | 4 |
| **[[Cytochrome c]]** | Cytochrome c (Mobile Carrier) | Heme group (water-soluble) | N/A |
| **[[Complex IV]]** | Cytochrome c oxidase | Cytochrome a, Cytochrome a3, Copper ions (CuA, CuB) | 2 |

#### Step-by-Step Sequence of Electron Transfer

The transfer of electrons follows two primary pathways depending on the initial electron donor ([[NADH]] or FADH2).

**1. The NADH Pathway (Yields ~2.5 ATP):**
*   **Entry at Complex I:** NADH transfers its electrons to FMN (forming $FMNH_2$), which then passes them through a series of Fe-S clusters to Coenzyme Q (Ubiquinone). This process releases enough energy to pump **4 protons**.
*   **To Complex III:** Reduced Coenzyme Q (Ubiquinol) travels freely within the lipid bilayer to deliver electrons to Complex III. Via the Q cycle, electrons are passed from Cytochrome b to Cytochrome c1 and finally to the mobile carrier Cytochrome c. This pumps **4 protons**.
*   **To Complex IV:** Cytochrome c travels along the outer surface of the inner membrane to deliver electrons to Complex IV. The electrons move through CuA, Cytochrome a, Cytochrome a3, and CuB to finally reach molecular Oxygen, reducing it to $H_2O$. This pumps **2 protons**.

**2. The FADH2 Pathway (Yields ~1.5 ATP):**
*   **Entry at Complex II:** Succinate is oxidized to Fumarate in the [[Citric Acid Cycle|TCA cycle]] by Succinate dehydrogenase (Complex II). The electrons are transferred to FAD, forming FADH2, and then via Fe-S clusters to Coenzyme Q. **No protons are pumped** at this step because the free energy change is insufficient.
*   **Subsequent Flow:** From Coenzyme Q, the electrons follow the exact same path as the NADH pathway (through Complex III and Complex IV), pumping a total of **6 protons** (4 from Complex III and 2 from Complex IV).

> [!warning] Diagram Alert
> detailed stepwise electron transfer and proton pumping at each specific complex of the ETC

### Key Sequence of Cytochromes
The sequence of electron flow through the cytochromes is strictly determined by their redox potential.
**Sequence:** Cytochrome b $\rightarrow$ Cytochrome c1 $\rightarrow$ Cytochrome c $\rightarrow$ Cytochrome a $\rightarrow$ Cytochrome a3

> **Mnemonic for Cytochrome Order:** 
> **B**lood **C**ells **1** **C**arry **A**ll **A**ur **3** (Oxygen).
> (Cyt **b** $\rightarrow$ Cyt **c1** $\rightarrow$ Cyt **c** $\rightarrow$ Cyt **a** $\rightarrow$ Cyt **a3** $\rightarrow$ Oxygen).

### Inhibitors of the Electron Transport Chain

Certain drugs and poisons block the flow of electrons at specific sites, bringing cellular respiration and ATP synthesis to a standstill. 

| Target Site | Specific Inhibitors | Mechanism/Effect |
| :--- | :--- | :--- |
| **Complex I** | Rotenone, Amobarbital (Amytal), Piericidin A | Blocks electron transfer from Fe-S clusters to Coenzyme Q. |
| **Complex II** | Malonate, Carboxin | Malonate is a competitive inhibitor of Succinate dehydrogenase. |
| **Complex III** | Antimycin A, [[Dimercaprol]] (BAL) | Blocks electron transfer from Cytochrome b to Cytochrome c1. |
| **Complex IV** | [[Cyanide Poisoning\|Cyanide]], [[Carbon monoxide]] (CO), Sodium azide, Hydrogen Sulfide ($H_2S$) | Binds to the ferric ($Fe^{3+}$) or ferrous ($Fe^{2+}$) iron of Cytochrome a3, preventing final electron transfer to Oxygen. |

> **Mnemonic for ETC Inhibitors:**
> *   **Complex I:** **R**otenone, **A**mytal, **P**iericidin (**RAP** blocks 1)
> *   **Complex III:** **A**nti-**m**ycin **A** blocks **3** (Antimycin has an "m" which looks like a "3" rotated).
> *   **Complex IV:** **C**yanide, **C**O, and **A**zide block **C**omplex **IV** (The 4 Cs: Cyanide, CO, 'Cide (Azide), Complex IV).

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
