---
status: pending
tags: []
subject: Biochemistry
topic: Biological Oxidation
up: 249
---

# Oxidases

### Definition and Key Concept
Oxidases are a major subclass of [[oxidoreductases]] that catalyze the removal of hydrogen from a substrate using molecular oxygen ($O_{2}$) as the exclusive hydrogen acceptor. 

In these reactions, oxygen is **not** incorporated into the substrate molecule; instead, the transfer of hydrogen atoms or electrons to oxygen results in the formation of either water ($H_{2}O$) or [[Hydrogen Peroxide as Disinfectant|hydrogen peroxide]] ($H_{2}O_{2}$).

> [!warning] Diagram Alert
> Flowchart illustrating the general reaction mechanism of oxidases where a substrate transfers hydrogen to molecular oxygen to form either water or hydrogen peroxide

### General Reaction Mechanisms
Depending on the specific enzyme, the reduction of oxygen yields different byproducts:
1. **Water-forming Oxidases:** 
   $AH_{2} + \frac{1}{2} O_{2} \rightarrow A + H_{2}O$
2. **Hydrogen Peroxide-forming Oxidases:** 
   $AH_{2} + O_{2} \rightarrow A + H_{2}O_{2}$

### Major Examples and Clinical Significance

#### 1. Cytochrome c Oxidase (Complex IV)
*   **Role:** The terminal enzyme of the [[electron transport chain]] (ETC) within the [[ATP Synthase|inner mitochondrial membrane]].
*   **Reaction:** Transfers electrons from [[cytochrome c]] to molecular oxygen, reducing it to water.
*   **Cofactors:** Contains heme iron and [[copper]] ($Cu$) which are essential for its catalytic activity.
*   **Clinical Relevance:** It is lethally inhibited by cyanide, [[carbon monoxide]], and hydrogen sulfide, which rapidly halt cellular respiration and ATP synthesis.

#### 2. Xanthine Oxidase
*   **Role:** Catalyzes key steps in purine catabolism, converting hypoxanthine to xanthine, and subsequently xanthine to [[Uric Acid Synthesis Inhibitors|uric acid]].
*   **Cofactors:** A complex metalloflavoprotein requiring FAD, [[molybdenum]], and [[iron]].
*   **Clinical Relevance:** Overactivity or excess substrate leads to [[Gout and Hyperuricemia|hyperuricemia]] and gout. The drug allopurinol acts as a suicide inhibitor (competitive inhibitor) of xanthine oxidase, reducing uric acid production.

#### 3. Monoamine Oxidase (MAO)
*   **Role:** Responsible for the oxidative deamination of various monoamines, including vital neurotransmitters.
*   **Clinical Relevance:** Plays a crucial role in the degradation of [[catecholamines]] (e.g., [[epinephrine]], [[norepinephrine]], [[Dopamine Precursor - Levodopa|dopamine]]) and [[serotonin]]. Inhibitors of MAO (MAOIs) are used clinically as antidepressants.

#### 4. L-Amino Acid Oxidase
*   **Role:** Catalyzes the oxidative deamination of L-amino acids to their corresponding $\alpha$-keto acids, releasing [[ammonia]] and hydrogen peroxide.
*   **Cofactors:** Utilizes FMN (Flavin Mononucleotide) as a tightly bound prosthetic group. 

#### 5. Tyrosinase
*   **Role:** A copper-containing enzyme that catalyzes the oxidation of [[tyrosine]] to DOPA and subsequently to dopaquinone, which eventually forms [[melanin]].
*   **Clinical Relevance:** An inherited deficiency or defect in tyrosinase leads to classical [[albinism]].

### Distinctive Features: Oxidases vs. Oxygenases

Students often confuse oxidases with oxygenases. It is highly important to understand the biochemical distinction:

| Feature | Oxidases | [[Oxygenases]] |
| :--- | :--- | :--- |
| **Function of Oxygen** | Acts solely as an electron acceptor / hydrogen acceptor. | Atoms of oxygen are directly incorporated into the substrate. |
| **End Products** | Substrate is oxidized; Oxygen becomes $H_{2}O$ or $H_{2}O_{2}$. | Substrate gains hydroxyl (–OH) or oxygen functional groups. |
| **Sub-classes** | Water-forming, Peroxide-forming. | Monooxygenases (hydroxylases), Dioxygenases. |
| **Examples** | Cytochrome oxidase, Xanthine oxidase. | [[Phenylalanine hydroxylase]], Homogentisate oxidase. |

### Common Cofactors Associated with Oxidases
*   **Copper ($Cu^{2+}$):** Found in cytochrome c oxidase, tyrosinase, ascorbate oxidase.
*   **Iron ($Fe^{2+}$ / $Fe^{3+}$):** Found in cytochrome c oxidase (as heme) and xanthine oxidase (as an iron-sulfur cluster).
*   **Flavin Adenine Dinucleotide (FAD):** Found in xanthine oxidase, D-amino acid oxidase.
*   **Flavin Mononucleotide (FMN):** Found in L-amino acid oxidase.

### Mnemonic for Important Oxidases
To remember the major oxidases, use the mnemonic: **"C MAX"**
*   **C** = Cytochrome c oxidase
*   **M** = Monoamine oxidase (MAO)
*   **A** = Ascorbate oxidase / Amino acid oxidase
*   **X** = Xanthine oxidase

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
