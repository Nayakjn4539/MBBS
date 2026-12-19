---
status: pending
tags: []
subject: Pharmacology
topic: Prostaglandins
up: 140
---

# Biosynthesis of Prostaglandins and Thromboxanes

The biosynthesis of [[eicosanoids]] begins with their primary precursor, [[arachidonic acid]], which is present as a structural component of the [[phospholipids]] within cell membranes. Upon cellular stimulation (physical, chemical, or hormonal), free arachidonic acid is liberated from these tissue phospholipids through the action of the enzyme phospholipase A2. 

Once released, arachidonic acid is metabolized via two primary pathways to form potent local mediators: the [[cyclooxygenase pathway]] and the [[lipoxygenase pathway]]. 

> [!warning] Diagram Alert
> flowchart showing the release of arachidonic acid from cell membrane phospholipids via phospholipase a2 and its divergence into the cyclooxygenase and lipoxygenase pathways

### The Cyclooxygenase (COX) Pathway
This pathway synthesizes eicosanoids containing ring structures, specifically the prostaglandins (PGs), prostacyclins (PGI2), and [[thromboxanes]] (TXs). 

1. **Initial Conversion:** The enzyme cyclooxygenase catalyzes the conversion of arachidonic acid into highly unstable endoperoxides, namely PGG2 and PGH2. 
2. **Terminal Conversion:** These unstable intermediates are rapidly converted by tissue-specific isomerases and synthases into active metabolites, including PGE2, PGI2, PGD2, PGF2α, and [[Platelet Activating Factors|TXA2]]. The specific mix of products depends on the cell type; for example, [[platelets]] primarily produce TXA2, whereas vascular endothelium mainly synthesizes PGI2.

#### Isoforms of Cyclooxygenase
There are distinct structural and functional isoforms of the cyclooxygenase enzyme:

| Feature | COX-1 | COX-2 |
| :--- | :--- | :--- |
| **Expression** | Constitutive enzyme present in most tissues. | Highly inducible at sites of chronic disease and inflammation, but constitutive in the brain, kidney, and bone. |
| **Primary Role** | Physiological "house-keeping functions". | Mediates inflammation and has pro-carcinogenic activity. |
| **Functions Regulated** | Gastric cytoprotection, vascular homeostasis, [[Platelets\|platelet aggregation]], and renal functions. | Stimulates cell migration, inhibits apoptosis, produces inflammatory pain and fever. |
| **Stimuli** | Always present to maintain physiological balance. | Induced by [[Type I Hypersensitivity Reaction#Inflammatory Mediators\|inflammatory mediators]] such as TNF-α and [[Cytokines\|IL-1]]. |

*Note: A third isoform, COX-3 (a splice variant of COX-1), has been identified in the dog brain, is implicated in the genesis of fever, and is specifically inhibited by [[paracetamol]].*

> **Mnemonic for COX Isoforms:**
> **1** is for **1nternal** maintenance (gastric lining, kidney).
> **2** is for **2errible** inflammation. 

### The Lipoxygenase (LOX) Pathway
The LOX pathway operates predominantly in the lung, [[Functions of Blood|white blood cells]] (WBCs), and platelets. It converts arachidonic acid into linear eicosanoids called [[leukotrienes]] (LTs).

*   **5-Lipoxygenase (5-LOX):** With the assistance of a membrane-associated transfer protein called FLAP (five lipoxygenase activating protein), arachidonic acid is presented to 5-LOX. This results in the generation of leukotrienes. 
*   **Key Products:** 
    *   LTB4: A potent chemotactic factor for leukocytes.
    *   Cysteinyl leukotrienes (LTC4, LTD4, LTE4): These collectively form the slow reacting substance of anaphylaxis (SRS-A). 
*   **Other Enzymes:** Platelets primarily express 12-LOX. Additionally, intermediate HPETEs produced by LOX enzymes can be converted into [[lipoxins]].

### Degradation of Eicosanoids
Prostaglandins and thromboxanes are not stored within cells; they are synthesized on demand and act as local hormones (autacoids) before being rapidly inactivated.

*   **Enzymatic Inactivation:** The 15-hydroxyl group of prostaglandins is crucial for their biological activity. The first and most important step in their inactivation is the oxidation of this group by the enzyme 15-hydroxyprostaglandin dehydrogenase (15-PGDH). This is rapidly followed by delta-13 reduction, alpha-oxidation, and omega-oxidation in the liver and lungs, forming inactive metabolites that are excreted in the urine.
*   **Non-enzymatic Hydrolysis:** Highly reactive metabolites degrade spontaneously in biological fluids. For example, TXA2 has an extremely short half-life and rapidly hydrolyzes non-enzymatically into the inactive TXB2. Similarly, the unstable PGI2 spontaneously breaks down into inactive 6-keto PGF1α.

> [!warning] Diagram Alert
> chemical pathways illustrating the rapid degradation of pge2, pgi2, and txa2 into their respective inactive metabolites via enzymatic and non-enzymatic processes

### Inhibition of Biosynthesis
Several classes of therapeutic drugs exert their clinical effects by targeting different enzymes in the eicosanoid biosynthesis pathway:

1. **Phospholipase A2 Inhibitors:**
   *   [[Glucocorticoids]] (e.g., [[dexamethasone]], [[prednisolone]]) exert powerful anti-inflammatory effects by inducing the synthesis of annexin 1 (formerly known as lipocortin). This protein down-regulates phospholipase A2 activity, thereby preventing the release of arachidonic acid from cell membranes.
   *   Additionally, glucocorticoids pharmacologically inhibit the gene transcription of COX-2, further suppressing prostaglandin synthesis.
2. **Cyclooxygenase Inhibitors:**
   *   Nonsteroidal anti-inflammatory drugs (NSAIDs) are a chemically diverse group of agents that act primarily by inhibiting the cyclooxygenase enzymes.
   *   *Non-selective NSAIDs* (e.g., [[aspirin]], [[ibuprofen]], naproxen) block both COX-1 and COX-2. While COX-2 inhibition provides the desired anti-inflammatory, antipyretic, and analgesic effects, the concurrent COX-1 inhibition is responsible for adverse effects like gastric ulceration and bleeding.
   *   *Selective COX-2 Inhibitors* (e.g., [[celecoxib]]) were developed to selectively target the inducible enzyme responsible for inflammation, theoretically sparing the protective effects of COX-1 in the gastric mucosa.
3. **Lipoxygenase Inhibitors & Receptor Antagonists:**
   *   Drugs such as zileuton act as direct [[5-lipoxygenase inhibitors]], halting the synthesis of leukotrienes.
   *   Drugs such as montelukast and zafirlukast act as [[leukotriene receptor antagonists]]. Both classes are highly utilized in the management of [[bronchial asthma]].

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
