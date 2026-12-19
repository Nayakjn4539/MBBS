---
status: pending
tags: []
subject: Physiology
topic: Carbohydrate Metabolism
up: 707
---

# Glycolysis

### Overview of Glycolysis
Glycolysis represents the primary metabolic pathway utilized by cells to initiate the release of energy from [[carbohydrates]]. The term translates to the "splitting of glucose," which accurately describes the overarching goal of the pathway: splitting one molecule of [[glucose]] into two molecules of pyruvic acid. 

Instead of decomposing glucose all at once—which would release a massive amount of energy (686,000 calories per gram-mole) wastefully as heat—the cell utilizes specific protein enzymes to dismantle the molecule progressively. This allows the energy to be released in manageable packets, forming molecules of [[Adenosine triphosphate]] (ATP).

### The Glycolytic Pathway
Glycolysis occurs through 10 successive chemical reactions, with each specific step catalyzed by at least one protein enzyme.

> [!warning] Diagram Alert
> flowchart of the 10 successive steps of glycolysis from glucose to pyruvic acid

While there are 10 total steps, three key irreversible reactions heavily regulate the passage of molecules through the pathway:

1. **Initial Phosphorylation:** Upon entering the cell, glucose is trapped inside by being phosphorylated into Glucose-6-phosphate. 
    * *Enzyme:* [[Glycolysis|Glucokinase]] (a low-affinity hexokinase) in cells such as pancreatic [[beta cells]] and [[Bilirubin Metabolism\|hepatocytes]].
2. **Commitment Step:** Through further metabolism, the molecule is converted into Fructose-1,6-diphosphate, which is the step right before the sugar ring is structurally split in half. 
    * *Enzyme:* Phosphofructokinase 1. 
3. **Formation of Pyruvate:** The final step yields the end product of the pathway, pyruvic acid.
    * *Enzyme:* Pyruvate kinase.

> **Mnemonic:** To remember the three highly regulated, irreversible enzymes of glycolysis, think: **G**irls **P**refer **P**ink!
> * **G**lucokinase
> * **P**hosphofructokinase 1 (PFK-1)
> * **P**yruvate kinase

#### Summary of Key Glycolytic Enzymes
| Enzyme | Action / Role | Regulatory Influence |
| :--- | :--- | :--- |
| **Glucokinase** | Phosphorylates glucose to Glucose-6-phosphate; acts as a "glucose sensor" | Stimulated during digestive phase |
| **Phosphofructokinase 1** | Converts intermediate to Fructose-1,6-diphosphate | Promoted by [[insulin]] |
| **Pyruvate kinase** | Catalyzes the final formation of pyruvic acid | Promoted by insulin |

### Energy Yield
It requires approximately 12,000 calories to form one gram-mole of ATP. By progressively splitting glucose and shuttling its end products into mitochondrial oxidation, the cell is able to capture enough energy to form a total of 38 moles of ATP for each mole of glucose completely metabolized.

### Hormonal Regulation
* **Insulin:** Functions as the primary anabolic hormone during the digestive phase, strongly up-regulating the activity and transcription of glycolytic enzymes (Glucokinase, Phosphofructokinase 1, and Pyruvate kinase) to utilize glucose for ATP and clear it from the bloodstream.
* **Counterregulatory Hormones:** During the fasting phase, hormones like [[glucagon]] shift the liver away from glycolysis and toward [[gluconeogenesis]] to spare glucose for the central nervous system.

### Post-Glycolytic Fates of Pyruvic Acid
Once glycolysis concludes, the resulting pyruvic acid faces different metabolic fates depending on cellular conditions and oxygen availability:
* **Aerobic Oxidation:** Pyruvic acid enters the mitochondria where it is converted into Acetyl-CoA by the enzyme Pyruvate dehydrogenase. Acetyl-CoA then enters the [[Citric acid cycle]] (TCA cycle) to generate high-energy electron carriers, ultimately producing large amounts of ATP, water, and $CO_2$ via [[Oxidative Phosphorylation|oxidative phosphorylation]].
* **Anaerobic/Alternative Conversion:** In certain tissues like skeletal muscle, large amounts of pyruvate can be converted to lactate (lactic acid), which then diffuses out of the cell into the systemic circulation.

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
