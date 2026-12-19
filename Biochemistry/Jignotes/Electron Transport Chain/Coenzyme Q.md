---
status: pending
tags: []
subject: Biochemistry
topic: Electron Transport Chain
up: 264
---


# Coenzyme Q ([[Ubiquinone]])

### Overview
Coenzyme Q (often referred to as Ubiquinone or CoQ10) is a vital, lipid-soluble, non-protein mobile electron carrier within the Electron Transport Chain (ETC). It resides freely within the hydrophobic core of the [[ATP Synthase|inner mitochondrial membrane]] and plays an essential role in shuttling reducing equivalents (electrons and protons) during [[Oxidative Phosphorylation\|oxidative phosphorylation]].

### Chemical Structure and Properties
*   **Benzoquinone Ring:** The functional head of the molecule that undergoes reversible oxidation and reduction reactions.
*   **Isoprenoid Tail:** A long, hydrophobic side chain composed of multiple isoprene units. 
    *   In mammals, this tail consists of exactly 10 isoprene units, earning it the specific name **[[Coenzyme Q10]]**.
    *   The highly lipophilic nature of this tail anchors the molecule within the lipid bilayer while allowing it to diffuse freely and act as a highly mobile carrier.

### Role in the Electron Transport Chain
Coenzyme Q functions as a central metabolic junction or "collection hub" in the inner mitochondrial membrane. 
*   **Accepts Electrons:** It accepts electrons (along with protons) from several primary dehydrogenases:
    1.  **[[Complex I]] (NADH-CoQ reductase):** Transfers electrons from [[NADH]].
    2.  **[[Complex II]] (Succinate-Q reductase):** Transfers electrons from FADH2 (via succinate dehydrogenase).
    3.  **Other Sources:** It also accepts electrons from the Glycerol-3-phosphate shuttle and from Electron-transferring flavoprotein (ETF) during fatty acid beta-oxidation.
*   **Donates Electrons:** It shuttles these accumulated electrons to **[[Complex III]]** (CoQ-Cytochrome c reductase), where they are eventually passed on to [[Cytochrome c]].

> [!warning] Diagram Alert
> flowchart showing the transfer of electrons from complex i and complex ii to coenzyme q and then to complex iii

### The Q Cycle and Redox States
A unique property of Coenzyme Q is its ability to accept or donate either one or two electrons at a time. This is a critical feature because NADH and FADH2 are two-electron donors, while Cytochrome c (the subsequent carrier in the chain) can only accept one electron at a time. 

Coenzyme Q exists in three distinct oxidation states:
1.  **Fully Oxidized State (Q):** Known as Ubiquinone.
2.  **Intermediate State (QH•):** Known as the Semiquinone radical. Formed when Q accepts a single electron and a single proton.
3.  **Fully Reduced State (QH2):** Known as Ubiquinol. Formed when it accepts a second electron and a second proton.

This sequential single-electron transfer mechanism, facilitating the switch from a two-electron carrier to a one-electron carrier at Complex III, is formally known as the **Q cycle**.

### Comparison of Mobile Electron Carriers
| Feature | Coenzyme Q (Ubiquinone) | Cytochrome c |
| :--- | :--- | :--- |
| **Chemical Nature** | Lipid / Benzoquinone derivative | Hemoprotein (Water-soluble protein) |
| **Location** | Hydrophobic core of the inner mitochondrial membrane | Intermembrane space (loosely associated with the outer surface of the IMM) |
| **Electron Source** | Complex I and Complex II | Complex III |
| **Electron Destination**| Complex III | [[Complex IV]] (Cytochrome c oxidase) |
| **Electron Capacity** | 1 or 2 electrons | 1 electron only |

### Clinical and Applied Biochemistry
*   **Statin-Induced Myopathy:** [[HMG-CoA Reductase Inhibitors|Statins]] (e.g., Atorvastatin) inhibit [[HMG-CoA reductase]] in the cholesterol synthesis pathway. Because Coenzyme Q10 relies on the same [[mevalonate pathway]] for the synthesis of its isoprenoid tail, statins can inadvertently decrease CoQ10 levels. This depletion is hypothesized to contribute to statin-induced [[Muscular Dystrophy\|myopathy]] and muscle cramps.
*   **Role as an Antioxidant:** In its reduced form (Ubiquinol), CoQ acts as a powerful fat-soluble antioxidant, protecting membrane lipids like [[Lipid Chemistry|polyunsaturated fatty acids]] against [[lipid peroxidation]] and free radical damage.
*   **Mitochondrial Myopathies:** Deficiencies in CoQ10 or defects in its reduction/oxidation pathways can lead to various [[Mitochondrial DNA\|mitochondrial diseases]]. These typically present with severe neuromuscular symptoms, exercise intolerance, [[Metabolic Acidosis\|lactic acidosis]], and [[Urea Cycle|encephalopathy]].

### Mnemonic
To easily remember CoQ's role and position in the ETC:
**"Q is the Quick Courier connecting 1 and 2 to 3"**
*   **Q** = Coenzyme Q
*   **1 and 2** = Collects electrons from Complex I & Complex II
*   **3** = Delivers electrons to Complex III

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
