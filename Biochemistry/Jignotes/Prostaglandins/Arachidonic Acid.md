---
status: pending
tags: []
subject: Biochemistry
topic: Prostaglandins
up: 449
---

# Arachidonic Acid

### Arachidonic Acid and Eicosanoid Metabolism

Arachidonic acid is a 20-carbon polyunsaturated fatty acid (PUFA) containing four double bonds (20:4, $\omega$-6). It is considered a semi-essential fatty acid because it can be synthesized in the human body through the desaturation and elongation of linoleic acid, a diet-derived [[Essential Fatty Acids|essential fatty acid]]. 

> [!warning] Diagram Alert
> flowchart showing conversion of linoleic acid to arachidonic acid and its subsequent metabolism into various eicosanoids

### Storage and Release 
*   **Storage:** Within resting cells, arachidonic acid is not stored freely; it is esterified to carbon 2 of membrane phospholipids, predominantly [[phosphatidylinositol]].
*   **Release:** In response to specific stimuli (such as elevated intracellular calcium, [[epinephrine]], or [[bradykinin]]), the enzyme phospholipase A2 cleaves the membrane phospholipid to release free arachidonic acid into the cytosol.

### Eicosanoid Synthesis Pathways
Once released, arachidonic acid acts as the immediate precursor for a structurally diverse group of locally acting, 20-carbon hormones collectively known as [[eicosanoids]]. The synthesis proceeds via two major, competing enzymatic pathways:

#### 1. The [[Cyclooxygenase Pathway]] (Cyclic Pathway)
This pathway converts arachidonic acid into prostaglandins (PGs), prostacyclins (PGIs), and [[thromboxanes]] (TXs).
*   **Enzyme:** The key enzyme is prostaglandin H synthase (PGHS), which possesses both cyclooxygenase (COX) and peroxidase activities.
*   **Intermediates:** The COX activity consumes two molecules of molecular oxygen to form the cyclic endoperoxide PGG2, which is rapidly reduced by the peroxidase activity to PGH2.
*   **Final Products:** Cell-specific synthases convert PGH2 into various active compounds of the "series 2" eicosanoids, such as PGE2, PGF2alpha, PGI2 (a vasodilator and inhibitor of [[Platelets\|platelet aggregation]]), and [[Platelet Activating Factors|TXA2]] (a vasoconstrictor and promoter of platelet aggregation).

#### 2. The [[Lipoxygenase Pathway]] (Linear Pathway)
This pathway generates linear molecules without internal rings, primarily [[leukotrienes]] and [[lipoxins]].
*   **Enzymes:** A family of lipoxygenases (LOX), most notably 5-lipoxygenase (5-LOX), acts on the free arachidonic acid.
*   **Intermediates:** The initial product is a hydroperoxy acid, such as 5-HPETE (5-hydroperoxyeicosatetraenoic acid).
*   **Final Products:** 5-HPETE is converted to leukotrienes (e.g., LTA4, LTB4, LTC4, LTD4, LTE4). Leukotrienes are potent mediators of inflammation and hypersensitivity (e.g., [[asthma]]) and constitute the slow-reacting substance of anaphylaxis (SRS-A). Sequential action by 5-LOX and 15-LOX produces lipoxins, which exhibit anti-inflammatory and immunoregulatory functions.

### Pharmacological Inhibition
The metabolic pathways of arachidonic acid are prime targets for multiple anti-inflammatory medications.

| [[Apixaban#Drug Class\|Drug Class]] | Key Examples | Enzyme Inhibited | Biochemical Consequence |
|---|---|---|---|
| **Corticosteroids** | [[Cortisol]], Prednisone | Phospholipase A2 (PLA2) | Inhibits the release of free arachidonic acid, thereby blocking the synthesis of both prostaglandins and leukotrienes. |
| **NSAIDs** | [[Aspirin#Aspirin\|Aspirin]], [[Ibuprofen]], [[Indomethacin]] | Cyclooxygenase (COX-1, COX-2) | Decreases the synthesis of prostaglandins and thromboxanes without affecting leukotrienes. Aspirin acts via irreversible suicide inhibition (acetylation) of the enzyme. |
| **Lipoxygenase Inhibitors** | Zileuton | 5-Lipoxygenase (5-LOX) | Blocks the synthesis of leukotrienes; utilized in the management of asthma. |

*Mnemonic to remember the Essential Fatty Acids that lead to Arachidonic Acid:*
**L**et **L**ipids **A**rrive!
**L** = Linoleic acid
**L** = [[Linolenic acid]]
**A** = Arachidonic acid

### Dietary Considerations and Cardiovascular Health
The type of dietary polyunsaturated fatty acid directly influences the types of eicosanoids produced in the body. Diets rich in marine lipids (fish oils) provide eicosapentaenoic acid (EPA, $\omega$-3), which competes with arachidonic acid ($\omega$-6) for incorporation into membranes and for the COX/LOX enzymes.
*   EPA metabolism yields "series 3" prostaglandins and thromboxanes (e.g., TXA3).
*   TXA3 is a significantly weaker aggregator of platelets than TXA2.
*   This shift in the balance of eicosanoids critically reduces the risk of thrombus formation and [[Myocardial Infarction)|myocardial infarction]].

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
