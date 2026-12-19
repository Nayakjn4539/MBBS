---
status: pending
tags: []
subject: Physiology
topic: Metabolism By Liver
up: 742
---

# Hepatic Fatty Acid Oxidation

> [!warning] Diagram Alert
> Flowchart showing the steps of beta-oxidation of free fatty acids in the hepatocyte, leading to the formation of acetyl-CoA, ATP generation, and subsequent ketogenesis

#### Overview of Hepatic Lipid Metabolism
The liver plays a massive and highly active role in overall [[Metabolic Profile of Adipose Tissue#Lipid Metabolism|lipid metabolism]]. The primary functions of the liver in fat processing include:
* **Oxidation of [[fatty acids]]** to supply energy for other body functions.
* **Synthesis of [[cholesterol]], [[phospholipids]], and most [[lipoproteins]].**
* **Synthesis of fat** from [[Protein|proteins]] and [[carbohydrates]].

#### Mechanism of [[Beta-Oxidation]]
To derive energy from neutral fats ([[triglycerides]]), the molecules are first split into [[glycerol]] and [[free fatty acids]] (FFAs). The FFAs are then catabolized rapidly within the [[Bilirubin Metabolism|hepatocytes]] via a process called beta-oxidation.

1. **Activation:** The fatty acid is activated in the cytoplasm by combining with [[Co-enzymes\|coenzyme A]] (CoA) and [[Adenosine Triphosphate|ATP]] to form fatty acyl-CoA. This reaction is catalyzed by the enzyme thiokinase.
2. **Mitochondrial Transport:** The activated fatty acyl-CoA is transported into the [[mitochondria]] (long-chain fatty acids utilize the carnitine shuttle). Note: [[Peroxisomes]] also assist by catabolizing long-chain fatty acids.
3. **Oxidation Cycle:** The fatty acyl-CoA undergoes a repeating cycle of four enzymatic reactions:
   * *Dehydrogenation* (by acyl dehydrogenase), producing FADH2.
   * *Hydration* (by enoyl hydrase).
   * *Oxidation* (by beta-hydroxyacyl dehydrogenase), producing [[NADH]].
   * *Cleavage* (by thiolase).
4. **Energy Yield:** Each cycle cleaves off a two-carbon acetyl radical, forming one molecule of [[Acetyl-CoA carboxylase|acetyl-CoA]]. The process liberates massive amounts of energy by supplying electron carriers (NADH and FADH2) to the [[electron transport chain]] for [[Oxidative Phosphorylation\|oxidative phosphorylation]].

*Mnemonic for the repeating reaction steps of Beta-Oxidation:*
**O**h **H**oly **O**ver **C**leavage!
* **O**xidation (Dehydrogenation)
* **H**ydration
* **O**xidation
* **C**leavage

#### Fate of Acetyl-CoA and [[Ketogenesis]]
While beta-oxidation occurs in essentially all cells, it is exceptionally rapid in hepatic cells. Consequently, the liver produces significantly more acetyl-CoA than it can utilize for its own intrinsic energy needs.

| Metabolic Pathway | Description | Systemic Consequence |
| :--- | :--- | :--- |
| **[[Citric Acid Cycle]]** (Krebs Cycle) | Acetyl-CoA combines with [[oxaloacetate]] to enter the cycle within the [[Bilirubin Metabolism\|hepatocyte]]. | Oxidized to liberate large amounts of cellular energy (ATP) for local liver function. |
| **Ketogenesis** | High levels of intramitochondrial acetyl-CoA condense. Two molecules of acetyl-CoA form acetoacetic acid. | Acetoacetic acid (a highly soluble ketone body) diffuses into the [[extracellular fluid]] and is transported to peripheral tissues. |

* **Peripheral Utilization:** Peripheral tissues (such as skeletal muscle and [[cardiac muscle]]) absorb the circulating acetoacetic acid, reconvert it into acetyl-CoA, and oxidize it in their own citric acid cycle for energy. Thus, the liver performs the initial heavy lifting of fat metabolism for the entire body.
* **Other [[Ketone Bodies]]:** A portion of the acetoacetic acid produced is also converted into beta-hydroxybutyric acid and acetone, which together make up the circulating ketone bodies.

#### Metabolic Shifts During the Fasting Phase
During periods of fasting or starvation, hepatic fatty acid oxidation becomes critical for overall survival and glucose homeostasis.
* **[[Lipolysis]]:** Adipocytes undergo catabolism, releasing stored FFAs into the bloodstream.
* **Hepatic Processing:** Hepatocytes import these FFAs and aggressively convert them to acetyl-CoA via beta-oxidation.
* **Glucose Sparing:** The resulting high levels of intramitochondrial acetyl-CoA in the hepatocyte drive three major shifts:
  1. Inhibits the conversion of [[pyruvate]] to acetyl-CoA.
  2. Promotes the conversion of pyruvate to oxaloacetate (strongly stimulating [[gluconeogenesis]]).
  3. Promotes massive synthesis of ketone bodies.
* **Systemic Adaptation:** Peripheral tissues switch to using FFAs and ketone bodies for ATP production. After several days of fasting, the [[central nervous system]] adapts to utilize ketone bodies as well, profoundly sparing [[Blood glucose homeostasis|blood glucose]] for obligatory users like [[Red Cells\|erythrocytes]].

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
