---
status: pending
tags: []
subject: Biochemistry
topic: Citric Acid Cycle
up: 242
---

# Regulation of the Citric Acid Cycle

### Overview of Citric Acid Cycle Regulation

The Citric Acid Cycle (also known as the [[Citric Acid Cycle\|Krebs cycle]] or tricarboxylic acid cycle) is tightly regulated to ensure that the production of [[Adenosine Triphosphate|ATP]] and reducing equivalents ([[NADH]] and FADH2) closely matches the cellular demand for energy. The cycle is primarily controlled by the energy status of the cell, which is determined by the ATP/[[Adenosine Diphosphate\|ADP]] ratio and the NADH/NAD+ ratio. 

When the energy status is high (abundant ATP and NADH), the cycle is suppressed. Conversely, when the energy status is low (abundant ADP and NAD+), the cycle is stimulated to accelerate oxidative metabolism.

> [!warning] Diagram Alert
> flowchart showing the regulation of the citric acid cycle including the three key enzymes, their allosteric activators, and inhibitors

### Key Regulatory Enzymes

The regulation of the Citric Acid Cycle occurs primarily at three irreversible, highly exergonic steps catalyzed by specific allosteric enzymes.

#### 1. Citrate Synthase
This enzyme catalyzes the initial condensation of [[Acetyl-CoA carboxylase|acetyl-CoA]] and [[oxaloacetate]] to form [[citrate]].
*   **Inhibitors:** It is allosterically inhibited by high levels of ATP, NADH, citrate, succinyl-CoA, and long-chain acyl-CoA derivatives.
*   **Activators:** It is stimulated by high concentrations of its substrate, oxaloacetate, and by ADP. 

#### 2. [[Isocitrate Dehydrogenase]]
This enzyme catalyzes the oxidative decarboxylation of isocitrate to alpha-ketoglutarate and is considered the major rate-limiting step of the cycle in many tissues.
*   **Inhibitors:** Strongly inhibited by ATP and NADH (which signal high cellular energy).
*   **Activators:** Allosterically activated by ADP (a signal of low energy) and NAD+. In skeletal and cardiac muscle, it is also activated by intracellular calcium ions (Ca2+).

#### 3. alpha-Ketoglutarate Dehydrogenase Complex
This multi-enzyme complex catalyzes the conversion of alpha-ketoglutarate to succinyl-CoA.
*   **Inhibitors:** Inhibited by the products of its own reaction, succinyl-CoA and NADH, as well as by high levels of ATP and GTP.
*   **Activators:** Like isocitrate dehydrogenase, it is strongly activated by calcium ions (Ca2+).

| Enzyme | Activators | Inhibitors |
| :--- | :--- | :--- |
| **Citrate synthase** | ADP | ATP, NADH, Citrate, Succinyl-CoA, Long-chain acyl-CoA |
| **Isocitrate dehydrogenase** | ADP, Ca2+, NAD+ | ATP, NADH |
| **[[alpha-Ketoglutarate dehydrogenase]]** | Ca2+ | ATP, GTP, NADH, Succinyl-CoA |

*Mnemonic to remember the three key regulatory enzymes of the TCA cycle:* **CIA**
*   **C** = **C**itrate synthase
*   **I** = **I**socitrate dehydrogenase
*   **A** = **A**lpha-ketoglutarate dehydrogenase

### Role of Calcium in Regulation
During skeletal muscle contraction or cardiac muscle activation, the release of calcium ions (Ca2+) from the [[Release of Calcium Ions by Sarcoplasmic Reticulum|sarcoplasmic reticulum]] not only triggers muscle contraction but also simultaneously accelerates energy production. The sudden rise in intracellular Ca2+ binds to and activates both isocitrate dehydrogenase and the alpha-ketoglutarate dehydrogenase complex. This anticipatory mechanism ensures that ATP production is rapidly scaled up to meet the increased energy demands of the contracting muscle tissue.

### Regulation by Substrate Availability
The cycle is fundamentally dependent on the continuous supply of its substrates, specifically acetyl-CoA and oxaloacetate. 
*   **Oxaloacetate availability:** If oxaloacetate is depleted (e.g., utilized for [[gluconeogenesis]] during fasting), the cycle slows down. It is replenished via anaplerotic reactions, predominantly through the carboxylation of [[pyruvate]] by pyruvate carboxylase.
*   **[[Pyruvate Dehydrogenase Complex]] (PDHC) Control:** The availability of acetyl-CoA from [[Metabolic Profile of Adipose Tissue#Carbohydrate Metabolism|carbohydrate metabolism]] is dictated by the PDHC, which links [[glycolysis]] to the Citric Acid Cycle. PDHC is inhibited by ATP, NADH, and acetyl-CoA, and is activated by pyruvate, ADP, and Ca2+.

### Toxicological and Pharmacological Inhibitors
Certain toxins and poisons act by directly inhibiting specific enzymes within the Citric Acid Cycle, thereby halting cellular respiration and ATP synthesis.

| Toxin / Inhibitor | Target Enzyme | Mechanism of Inhibition |
| :--- | :--- | :--- |
| **Fluoroacetate** | Aconitase | Fluoroacetate condenses with oxaloacetate to form fluorocitrate, which acts as a powerful competitive inhibitor of aconitase (often called "lethal synthesis" or suicide inhibition). |
| **Arsenite** | alpha-Ketoglutarate dehydrogenase complex | Non-competitively inhibits the enzyme by binding to its lipoic acid cofactor (also affects the pyruvate dehydrogenase complex). |
| **Malonate** | Succinate dehydrogenase | Competitively inhibits the enzyme because its structure closely resembles succinate. |

> [!warning] Diagram Alert
> metabolic pathway showing fluoroacetate, arsenite, and malonate inhibiting specific enzymes of the citric acid cycle

*Mnemonic to remember the toxins and their targets:* **FAM**ous Inhibitors
*   **F**luoroacetate blocks **A**conitase
*   **A**rsenite blocks **A**lpha-ketoglutarate dehydrogenase
*   **M**alonate blocks **S**uccinate dehydrogenase (Think **M-S**)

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
