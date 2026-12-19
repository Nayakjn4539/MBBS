---
status: pending
tags: []
subject: Pharmacology
topic: Pharmacovigilance
up: 61
---

# Drug Tolerance

Drug tolerance is a pharmacological phenomenon wherein repeated administration of a given dose of a drug produces a progressively decreased therapeutic or physiological effect. Consequently, a higher dose of the medication is required to achieve the original desired clinical response. In the context of Pharmacovigilance, monitoring for tolerance is critical as escalating doses to maintain efficacy can increase the risk of [[Tricyclic Antidepressants - Predominantly NA reuptake Inhibitors#Adverse Drug Reactions|Adverse Drug Reactions]] (ADRs) and drug toxicity.

#### Types of Tolerance

1. **Pharmacokinetic Tolerance (Dispositional Tolerance)**
    * Arises from adaptive changes in the absorption, [[Acne Conglobata#Distribution|distribution]], [[Cellular Metabolism|metabolism]], or [[Folic Acid#Excretion|excretion]] (ADME) of a drug over time.
    * Often caused by the induction of hepatic microsomal enzymes (e.g., the cytochrome P450 system). 
    * *Key Example:* [[Carbamazepine]] acts as a strong enzyme inducer that accelerates its own clearance, a process known as autoinduction. Thus, treatment starts at a low dose to prevent initial toxicity and is gradually increased over weeks as the hepatic enzymes are induced.
    * This form of tolerance is typically less marked than pharmacodynamic tolerance.

2. **Pharmacodynamic Tolerance (Cellular or Tissue Tolerance)**
    * Occurs at the level of the drug target (e.g., receptors, ion channels, or [[Enzyme|enzymes]]).
    * Mechanisms include [[receptor down-regulation]], receptor desensitization, or altered intracellular signaling pathways.
    * *Key Example:* Chronic use of opioids or [[benzodiazepines]] leads to significant cellular adaptation, necessitating substantial dose escalation to maintain [[analgesia]] or [[sedation]].

3. **Conditional Tolerance**
    * A form of tolerance that is environmentally or context-dependent, often seen in substance use disorders and addiction where environmental cues mitigate the physiological response to a drug.

4. **Cross-Tolerance**
    * Occurs when the development of tolerance to one drug results in a diminished response to another drug, typically within the same pharmacological class (e.g., between different [[opioid analgesics]] or various sedative-hypnotics).

#### Clinical Significance and Pharmacovigilance Implications

*   **Subsiding of Adverse Effects:** Tolerance is not always a negative outcome. Many mild to moderate Adverse Drug Reactions will spontaneously subside with continuous drug use as the patient develops tolerance to the side effects. For example, headache due to amlodipine, drowsiness caused by [[paroxetine]], and orthostatic hypotension from [[prazosin]] usually subside after a few days as the patient's body adapts.
*   **Risk of Dependence and Overdose:** Escalating doses to overcome tolerance can push the plasma concentration closer to the toxic threshold, especially for drugs with a narrow therapeutic index. For instance, [[barbiturates]] have a high propensity for inducing both tolerance and severe [[drug dependence]], whereas benzodiazepines are associated with comparatively milder tolerance and dependence liability.
*   **Incomplete Tolerance (Selective Tolerance):** Tolerance does not develop equally to all pharmacological effects of a drug. While a patient may become highly tolerant to the therapeutic effects, they may remain entirely sensitive to the toxic effects, heavily narrowing the margin of safety.

#### Tolerance in Specific Drug Classes

| Drug Class | Characteristics of Tolerance |
| :--- | :--- |
| **Opioid Analgesics** | Rapid development of tolerance to euphoria, analgesia, and respiratory depression. Notably, tolerance does **not** develop to certain autonomic and gastrointestinal effects. |
| **Benzodiazepines** | Tolerance readily develops to the sedative and anticonvulsant effects, but less so to the anxiolytic effects. |
| **Antiepileptic Drugs** | Pharmacokinetic tolerance is common due to [[Gamma-glutamyl transferase\|enzyme induction]] (e.g., [[phenobarbitone]], carbamazepine), requiring careful therapeutic drug monitoring. |
| **Nitrates** | Rapid tolerance (tachyphylaxis) develops to the vasodilatory effects (e.g., headache reduction), requiring a structured nitrate-free interval to restore sensitivity. |

***

**Mnemonic: Exceptions to Opioid Tolerance**
Tolerance **CANNOT** develop to the **3 Cs** of Opioids:
*   **C**onstipation
*   **C**onstriction of Pupil (Miosis)
*   **C**onvulsions

> [!warning] Diagram Alert
> Flowchart demonstrating the comparative pathways of Pharmacokinetic Tolerance (enzyme autoinduction leading to decreased plasma concentration) versus Pharmacodynamic Tolerance (receptor downregulation leading to a decreased cellular response despite normal plasma concentration)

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
