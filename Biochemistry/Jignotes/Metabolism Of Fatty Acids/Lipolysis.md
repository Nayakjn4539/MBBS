---
status: pending
tags: []
subject: Biochemistry
topic: Metabolism Of Fatty Acids
up: 371
---

# Lipolysis

### Overview of Lipolysis

- **Definition:** The hydrolytic cleavage of stored triacylglycerol (TAG) to yield [[free fatty acids]] (FFA) and [[glycerol]].
- **Primary Site:** Adipose tissue (within the lipid droplets of adipocytes).
- **Physiological State:** This pathway is highly active during the fasting state, starvation, and during periods of physical exercise or stress when the body requires mobilization of energy reserves.

### Steps and Key Enzymes of Lipolysis

The complete degradation of a triacylglycerol molecule involves the sequential removal of its three fatty acid chains, catalyzed by distinct lipases:

1. **Initiation:** Adipose triglyceride lipase (ATGL) catalyzes the initial cleavage of TAG to diacylglycerol (DAG) and releases the first free fatty acid.
2. **Rate-Limiting Step:** [[Hormone-sensitive lipase]] (HSL) removes a fatty acid from DAG to form monoacylglycerol (MAG) and releases a second free fatty acid. 
3. **Completion:** Monoacylglycerol lipase (MAG lipase) cleaves the remaining MAG to yield the final free fatty acid and a glycerol backbone.

> [!warning] Diagram Alert
> flowchart showing the sequential breakdown of triacylglycerol into diacylglycerol then monoacylglycerol and finally glycerol with the respective lipases involved at each step

### Fate of the Products of Lipolysis

Once lipolysis is complete, the resulting products cannot be efficiently reused by the adipocyte and must be exported into the bloodstream to serve the metabolic needs of other organs.

| Product | Transport Mechanism | Destination & Metabolic Fate |
| :--- | :--- | :--- |
| **Glycerol** | Travels freely dissolved in the blood plasma. | Transported to the liver. It cannot be reused by adipose tissue due to the lack of the enzyme glycerol kinase. In the liver, it is phosphorylated into glycerol 3-phosphate and used as a substrate for either [[gluconeogenesis]] (to maintain blood glucose) or [[glycolysis]]. |
| **Free fatty acids** | Bind non-covalently to [[Albumin\|serum albumin]] in the blood. | Transported to extrahepatic tissues such as skeletal muscle, [[cardiac muscle]], and the liver to undergo [[beta-oxidation]] and generate ATP. *Note: The brain and erythrocytes cannot utilize free fatty acids for energy.* |

### Hormonal Regulation of Lipolysis

The activity of hormone-sensitive lipase (HSL) is tightly regulated by covalent modification (phosphorylation/dephosphorylation) which is primarily mediated by the body's hormonal state.

#### 1. Hormones that Stimulate Lipolysis (Lipolytic Hormones)
- **Key Hormones:** [[Glucagon]], [[Epinephrine]], and [[Norepinephrine]].
- **Secondary Hormones:** [[Adrenocorticotropic hormone]] (ACTH), [[Thyroid-stimulating hormone]] (TSH), [[Glucocorticoids]], [[Growth hormone]], and [[Thyroxine]].
- **Mechanism of Action:** These hormones bind to specific cell membrane receptors on the adipocyte -> Activate adenylate cyclase -> Increase intracellular levels of [[cyclic AMP]] (cAMP) -> Activate [[Protein Kinase|Protein Kinase A]] (PKA) -> PKA phosphorylates and *activates* hormone-sensitive lipase.

#### 2. Hormones that Inhibit Lipolysis (Antilipolytic Hormones)
- **Key Hormone:** [[Insulin]] (the dominant hormone of the well-fed state).
- **Other Inhibitors:** Prostaglandin E1, Nicotinic acid.
- **Mechanism of Action:** Insulin promotes the dephosphorylation and inactivation of hormone-sensitive lipase by activating specific protein phosphatases. It also activates phosphodiesterase, an enzyme that degrades cAMP into 5'-AMP, halting the entire lipolytic cascade.

> [!warning] Diagram Alert
> flowchart illustrating the cAMP mediated cascade activation of hormone sensitive lipase by glucagon and epinephrine versus the inhibition pathway driven by insulin and phosphodiesterase

### Clinical Significance & Pathologies

*   **[[Diabetes Mellitus]]:** In uncontrolled diabetes, the absolute or relative lack of insulin leaves hormone-sensitive lipase unchecked and constitutively active. This leads to massive, unregulated lipolysis, flooding the liver with free fatty acids. The liver converts this excess into [[ketone bodies]], culminating in dangerous [[diabetic ketoacidosis]] (DKA).
*   **[[Fatty Liver]] (Hepatic Steatosis):** Excessive mobilization of free fatty acids from adipose tissue that exceeds the liver's capacity for beta-oxidation and very-low-density lipoprotein (VLDL) export leads to the pathological accumulation of triglycerides within hepatocytes.

> **Mnemonic to remember Lipolytic vs. Antilipolytic hormones:**
> *Think of fat mobilization as **GEAR**ing up:*
> **G**lucagon
> **E**pinephrine
> **A**CTH
> **R**elease fat!
> *(While **IN**sulin keeps fat **IN**side the adipocyte!)*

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
