---
status: pending
tags: []
subject: Pharmacology
topic: Pharmacokinetics
up: 20
---

# Inhibition of Drug Metabolism

**Definition and Basic Principles**
Inhibition of drug metabolism occurs when a precipitant drug (the inhibitor) decreases the enzymatic breakdown of an object drug. This interaction primarily involves the [[cytochrome P450]] (CYP450) enzyme system located in the liver and the [[intestinal mucosa]]. Because these enzymes are responsible for the biotransformation of a vast majority of xenobiotics, their inhibition leads to the accumulation of the unmetabolized drug in the body.

> [!warning] Diagram Alert
> Flowchart illustrating the mechanism of competitive CYP450 inhibition, showing two drug molecules competing for the same active site on a CYP450 enzyme, resulting in decreased metabolism of the object drug and increased plasma concentration.

### Mechanisms of Enzyme Inhibition
1. **[[Competitive Inhibition]]**: Occurs when two coadministered drugs are metabolized by the same CYP isoenzyme. They compete for binding at the enzyme's active site, leading to decreased metabolism of one or both drugs.
2. **[[Non-competitive Inhibition]]**: A drug may inhibit a specific isoenzyme without being a primary substrate for that exact enzyme. For instance, Pharmacology/Jignotes/Cvs-Antiarrythmic Drugs/Quinidine is metabolized primarily by CYP3A4, but it is a powerful inhibitor of CYP2D6.
3. **Auto-inhibition**: Certain drugs can inhibit their own metabolism over time with chronic dosing. For example, the continuous use of verapamil inhibits its own breakdown, nearly doubling its oral bioavailability and prolonging its plasma half-life.

### Pharmacokinetic Consequences
When an enzyme inhibitor is administered alongside a susceptible substrate, several distinct pharmacokinetic changes occur:
*   **Decreased systemic clearance**: The body eliminates the drug at a much slower rate.
*   **Increased plasma half-life ($t_{1/2}$)**: The drug remains active in the systemic circulation for a prolonged duration.
*   **Increased AUC (Area Under the Curve)**: Total systemic exposure to the drug is significantly elevated.
*   **Increased oral bioavailability**: Drugs that normally undergo extensive first-pass metabolism will enter the systemic circulation in much higher concentrations.

### Clinical Significance and Dangers
The inhibition of drug-metabolizing enzymes is a leading cause of severe [[Tricyclic Antidepressants - Predominantly NA reuptake Inhibitors#Adverse Drug Reactions|adverse drug reactions]] (Adverse Drug Reactions). 

*   **Drug Accumulation and Toxicity**: If a drug is metabolized too slowly, its plasma concentration rises rapidly. This is exceptionally dangerous for drugs with a narrow therapeutic index (e.g., [[digoxin]], theophylline, [[phenytoin]], and [[lithium]]), where a slight increase in concentration can precipitate severe, life-threatening drug toxicity.
*   **Prodrug Failure**: Some drugs are administered in an inactive form and rely on CYP enzymes to be converted into their active metabolites. If the activating enzyme is inhibited, the prodrug cannot exert its therapeutic effect.
    *   *Clinical Example*: [[Clopidogrel]] is a prodrug that requires activation by CYP2C19. Co-administration with [[omeprazole]] (a strong CYP2C19 inhibitor) blocks this activation, drastically reducing the drug's antiplatelet efficacy and potentially leading to [[Myocardial Infarction)|myocardial infarction]] or stent thrombosis.

### Dietary and Environmental Inhibitors
Drug metabolism can be significantly influenced by diet. 
*   **Grapefruit juice**: Contains naringin and furanocoumarins, which are potent inhibitors of intestinal CYP3A4. 
*   Consuming grapefruit juice can drastically alter the oral bioavailability of numerous drug classes, including statins, [[antihypertensives]], [[immunosuppressants]], and antihistamines, leading to dangerous toxicity.

### Beneficial Application: Pharmacokinetic Boosting
While inhibition is usually an unwanted interaction, it can be harnessed therapeutically. 
*   **Boosted therapy**: In the treatment of [[HIV  AIDS|HIV]], a potent CYP3A4 inhibitor like low-dose [[ritonavir]] is deliberately co-administered with other HIV protease inhibitors (e.g., [[atazanavir]], [[lopinavir]], or [[saquinavir]]). The inhibition of CYP3A4 "boosts" the plasma levels of the primary antiviral drugs, allowing for lower doses, less frequent administration, and improved patient compliance.

### Common CYP450 Inhibitors

| Inhibitor Drug | Target Enzyme | Clinical Impact / Note |
| :--- | :--- | :--- |
| **Ritonavir** | CYP3A4 | Used intentionally to boost levels of co-administered antiretrovirals. |
| **Omeprazole** | CYP2C19 | Decreases activation of clopidogrel, increasing cardiovascular risk. |
| **[[Erythromycin]] / [[Clarithromycin]]** | CYP3A4 | Can precipitate severe toxicity when given with statins or digoxin. |
| **Valproate** | Multiple | Increases levels of other antiepileptics. |
| **[[Ciprofloxacin]]** | CYP1A2 | Can cause theophylline toxicity. |
| **[[Ketoconazole]]** | CYP3A4 | Broadly increases levels of many co-administered drugs. |

### ðŸ§  Mnemonic for Common Enzyme Inhibitors
To remember the most important and frequently tested enzyme inhibitors, use this funny phrase: 
**"Vampires Quit Chasing Cute English Knights & Ghouls"**

*   **V** = **Valproate**
*   **Q** = **Quinidine**
*   **C** = **[[Cimetidine]]**
*   **C** = **Ciprofloxacin**
*   **E** = **Erythromycin** (and Clarithromycin)
*   **K** = **Ketoconazole**
*   **G** = **Grapefruit juice**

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
