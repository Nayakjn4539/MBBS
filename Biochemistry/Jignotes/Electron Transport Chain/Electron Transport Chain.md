---
status: pending
tags: []
subject: Biochemistry
topic: Electron Transport Chain
up: 257
---

# Electron Transport Chain

### General Overview of the Electron Transport Chain
The Electron Transport Chain (ETC) is a series of highly organized oxidation-reduction enzymes located in the [[ATP Synthase\|inner mitochondrial membrane]]. It serves as the final common pathway for the oxidation of [[carbohydrates]], [[lipids]], and [[Protein|proteins]]. 

Electrons derived from these metabolic fuels are transferred to universal electron carriers, [[NADH]] and FADH2. The ETC funnels these electrons sequentially through a series of protein complexes—moving from electronegative components (lower redox potential) to electropositive components (higher redox potential)—until they finally reduce molecular oxygen to form water. The energy released during this electron transfer is used to pump protons ($H^+$) across the membrane, which ultimately drives [[Oxidative Phosphorylation|oxidative phosphorylation]] and ATP synthesis.

> [!warning] Diagram Alert
> Flowchart of the Electron Transport Chain showing Complexes I to IV, mobile carriers Coenzyme Q and Cytochrome c, proton pumping into the intermembrane space, and ATP synthesis at Complex V

---

### Stepwise Pathway and Enzymatic Complexes

#### 1. Complex I: NADH-Coenzyme Q Oxidoreductase (or NADH Dehydrogenase)
*   **Function:** Accepts two electrons from NADH and transfers them to the mobile lipid-soluble carrier, [[Coenzyme Q]] (Ubiquinone).
*   **Cofactors:** Flavin mononucleotide (FMN) and multiple Iron-Sulfur clusters (Fe-S).
*   **Mechanism:** NADH transfers electrons to FMN (forming $FMNH_2$), which then passes them to Fe-S centers, and finally to Coenzyme Q.
*   **Energy Balance/Proton Pumping:** The energy drop across this complex is large enough to pump **4 protons ($H^+$)** from the mitochondrial matrix into the [[ATP Synthase|intermembrane space]].

#### 2. Complex II: Succinate-Coenzyme Q Reductase (or [[Coenzymes and Cofactors of Citric Acid Cycle|Succinate Dehydrogenase]])
*   **Function:** Transfers electrons directly from succinate (an intermediate of the [[Citric Acid Cycle|TCA cycle]]) to Coenzyme Q, bypassing Complex I.
*   **Cofactors:** Flavin adenine dinucleotide (FAD), Iron-Sulfur clusters (Fe-S), and Cytochrome b560. 
*   **Mechanism:** Oxidation of succinate to fumarate generates $FADH_2$, which remains bound to the enzyme. Electrons are passed from $FADH_2$ through Fe-S centers to Coenzyme Q.
*   **Energy Balance/Proton Pumping:** The energy change is relatively small; thus, **0 protons** are pumped across the membrane at this complex.

#### 3. Mobile Carrier: Coenzyme Q (Ubiquinone)
*   **Function:** A lipid-soluble, mobile electron carrier that moves freely within the hydrophobic core of the inner mitochondrial membrane. It collects electrons from both Complex I and Complex II (as well as from Glycerol-3-phosphate dehydrogenase and Electron-transferring flavoprotein) and delivers them to Complex III.

#### 4. Complex III: Coenzyme Q-Cytochrome c Oxidoreductase (or Cytochrome bc1 complex)
*   **Function:** Transfers electrons from reduced Coenzyme Q ($QH_2$) to the water-soluble mobile carrier, [[Cytochrome c]].
*   **Cofactors:** Cytochrome b (hemes $b_L$ and $b_H$), Cytochrome c1, and the Rieske Iron-Sulfur center.
*   **Mechanism:** Operates via the **Q cycle**, which allows the transfer of electrons from a two-electron donor ($QH_2$) to a one-electron acceptor (Cytochrome c).
*   **Energy Balance/Proton Pumping:** The energy released is used to pump **4 protons ($H^+$)** into the intermembrane space.

#### 5. Mobile Carrier: Cytochrome c
*   **Function:** A small, water-soluble hemoprotein loosely attached to the outer surface of the inner mitochondrial membrane. It shuttles electrons one at a time from Complex III to Complex IV.

#### 6. Complex IV: Cytochrome c Oxidase
*   **Function:** The final and irreversible step of the ETC. It collects electrons from Cytochrome c and donates them to the terminal electron acceptor, molecular oxygen ($O_2$), reducing it to water ($H_2O$).
*   **Cofactors:** Cytochrome a, Cytochrome a3, and two Copper centers (Copper A and Copper B).
*   **Mechanism:** Requires 4 electrons to completely reduce 1 molecule of $O_2$ into 2 molecules of $H_2O$. 
*   **Energy Balance/Proton Pumping:** This step pumps **2 protons ($H^+$)** into the intermembrane space.

---

### ATP Synthesis (Complex V) and The Chemiosmotic Theory

According to the **[[Chemiosmotic Theory]]** proposed by Peter Mitchell, the transfer of electrons down the ETC provides the energy to pump protons out of the mitochondrial matrix. This creates both a chemical (pH) gradient and an electrical charge gradient across the inner membrane, collectively known as the **[[Proton Motive Force]]**.

#### Complex V: ATP Synthase (or F0-F1 Complex)
*   **Structure:** 
    *   **F0 Subcomplex:** A hydrophobic transmembrane channel that allows protons to flow back into the matrix.
    *   **F1 Subcomplex:** A hydrophilic catalytic domain protruding into the matrix where ATP synthesis occurs.
*   **Mechanism:** Protons flowing back down their electrochemical gradient through $F_0$ cause a rotational conformational change in the enzyme. This mechanical energy drives the phosphorylation of [[Adenosine Diphosphate\|ADP]] to [[Adenosine Triphosphate|ATP]] in the $F_1$ domain (a process called Rotational Catalysis).

---

### Energy Balance & ATP Yield (P:O Ratio)

The **P:O ratio** refers to the number of ATP molecules synthesized per pair of electrons transferred to oxygen.

| Electron Donor | Total Protons Pumped | Classical ATP Yield | Modern ATP Yield |
| :--- | :---: | :---: | :---: |
| **NADH** | 10 $H^+$ (4 from I, 4 from III, 2 from IV) | 3 ATP | 2.5 ATP |
| **FADH2** | 6 $H^+$ (0 from II, 4 from III, 2 from IV) | 2 ATP | 1.5 ATP |

*Note: For exams, refer to the modern yield (2.5 / 1.5) unless standard local curricula specify the classical yield (3 / 2).*

---

### Inhibitors and Uncouplers

Inhibitors block the flow of electrons at specific complexes, halting both electron transport and ATP synthesis. Uncouplers destroy the proton gradient, allowing electron transport to continue without ATP synthesis, releasing energy as heat ([[Thermogenesis]]).

| Target / Complex | Key Inhibitors & Uncouplers |
| :--- | :--- |
| **Complex I** | Rotenone, Amobarbital (Amytal), Piericidin A |
| **Complex II** | Malonate (competitive inhibitor), Carboxin |
| **Complex III** | Antimycin A, [[Dimercaprol]] (BAL) |
| **Complex IV** | [[Cyanide Poisoning\|Cyanide]] ($CN^-$), [[Carbon monoxide]] (CO), Sodium azide, Hydrogen sulfide ($H_2S$) |
| **Complex V** | Oligomycin, Venturicidin |
| **Uncouplers** | 2,4-Dinitrophenol (DNP), Thermogenin (UCP-1 in Brown Adipose Tissue), High-dose [[Aspirin#Aspirin\|Aspirin]] |

> **Mnemonic for Inhibitors:**
> **R**ats **M**ake **A**nts **C**ry **O**ut
> * **R**otenone (Complex I)
> * **M**alonate (Complex II)
> * **A**ntimycin A (Complex III)
> * **C**yanide / CO (Complex IV)
> * **O**ligomycin (Complex V)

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
