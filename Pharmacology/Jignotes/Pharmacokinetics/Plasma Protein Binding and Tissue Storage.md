---
status: pending
tags: []
subject: Pharmacology
topic: Pharmacokinetics
up: 15
---
# Plasma Protein Binding and Tissue Storage

### Plasma Protein Binding

When a drug enters the systemic circulation, a specific fraction of it reversibly binds to [[plasma proteins]], while the remaining fraction remains free in the plasma. 

*   **Pharmacological Activity:** Only the **free fraction** of the drug is pharmacologically active, capable of crossing biological membranes, and available for drug metabolism and [[Folic Acid#Excretion|excretion]]. 
*   **Volume of Distribution (Vd):** Highly protein-bound drugs are restricted primarily to the vascular compartment, which results in a small apparent volume of distribution. 
*   **Renal Excretion:** High plasma protein binding significantly decreases the [[renal anatomy and Physiology#Glomerular Filtration|glomerular filtration]] of the drug.

#### Target Proteins for Binding
Different types of drugs exhibit affinity for different plasma proteins:

| Plasma Protein | Affinity | Examples of Highly Bound Drugs |
| :--- | :--- | :--- |
| **[[Albumin]]** | Binds predominantly to **acidic drugs**. | [[Aspirin#Aspirin\|Aspirin]], [[Barbiturates]], [[Phenytoin]], [[Sulfonamides]], Valproic acid, Warfarin. |
| **Alpha-1 acid glycoprotein** | Binds predominantly to **basic drugs**. | [[Antidepressant Drugs\|Tricyclic antidepressants]], Antiepileptics, Opioids, Beta blockers. |

*💡 **Mnemonic:** Remember **AAA** and **BBA**: **A**cidic drugs bind **A**lbumin; **B**asic drugs bind **B**eta-globulins/Alpha-1 acid glycoprotein.*

#### Clinical Significance of Plasma Protein Binding
*   **Displacement Interactions:** Drugs that are highly bound to plasma proteins can compete for the exact same binding sites. Co-administration can result in the displacement of one drug by another, temporarily increasing the free concentration of the displaced drug and leading to potential [[Folate#Toxicity|toxicity]].
*   **Pathological States:** 
    *   **Hypoalbuminemia:** Conditions such as [[Primary Biliary Cirrhosis\|liver cirrhosis]], [[General Medicine/Jignotes/Renal/Nephrotic Syndrome]], and severe malnutrition decrease serum albumin levels, which increases the free fraction of acidic drugs and heightens the risk of [[Tricyclic Antidepressants - Predominantly NA reuptake Inhibitors#Adverse Drug Reactions|adverse drug reactions]].
    *   **Inflammatory States:** Acute or chronic [[inflammation]] (e.g., [[Orthopaedics/Jignotes/Joint Disorders/Rheumatoid Arthritis]], [[Myocardial Infarction)|myocardial infarction]], [[inflammatory bowel disease]]) increases the levels of alpha-1 acid glycoprotein, decreasing the free fraction of basic drugs.
*   **Hemodialysis:** Drugs that are extensively bound to plasma proteins cannot be effectively removed from the body via hemodialysis during an overdose. 

> [!warning] Diagram Alert
> Flowchart showing an acidic drug entering the bloodstream, splitting into a large protein-bound fraction (attached to albumin) and a small free fraction, with only the free fraction crossing the capillary membrane to reach target receptors.

---

### Tissue Storage and Sequestration

In addition to plasma proteins, drugs can bind to and accumulate in specific tissues, which then act as drug reservoirs.

*   **Effect on Volume of Distribution:** When a drug is highly sequestered in body tissues, its apparent volume of distribution becomes extremely high, often far exceeding the total body fluid volume. 

#### Sites of Tissue Storage
*   **Adipose tissue:** Highly lipid-soluble drugs, such as general anesthetics (e.g., thiopentone), are heavily stored in fat tissues. 
*   **[[Physiological Anatomy of Skeletal Muscle|Skeletal muscle]] and Organs:** Drugs like [[digoxin]] distribute preferentially to muscle tissue and bind tightly to specific targets like Na+/K+-ATPase, leaving only a very small amount of the drug in the plasma.
*   **General Cumulation:** Drugs like [[emetine]] and [[chloroquine]] accumulate in specific tissues over time.

#### Clinical Significance of Tissue Storage
*   **Redistribution Phenomenon:** Highly lipid-soluble drugs (e.g., thiopentone, [[halothane]]) initially distribute rapidly to highly perfused organs (like the brain), causing an almost immediate onset of action. Subsequently, the drug is redistributed away from the [[central nervous system]] into less perfused, bulky tissues like skeletal muscle and adipose tissue, leading to a rapid termination of the clinical effect.
*   **Prolonged Action and Cumulation Toxicity:** The slow release of a drug from its tissue reservoir back into the bloodstream can prolong its therapeutic effect. However, if elimination is slow, repeated administration will result in accumulation in the body, leading to chronic toxicity (e.g., seen with digoxin or chloroquine).
*   **Dialysis Inefficacy:** Similar to highly plasma-protein bound drugs, drugs that are deeply sequestered in tissues (high Vd) are generally inaccessible and cannot be effectively cleared by hemodialysis.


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
