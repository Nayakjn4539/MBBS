---
status: pending
tags: []
subject: Pharmacology
topic: Alcohols
up: 554
---
### Aldehyde Dehydrogenase Inhibitors

Aldehyde dehydrogenase inhibitors are pharmacological agents primarily used in the management of Alcohol Use Disorder (AUD). The prototype and most clinically significant drug in this class is [[Disulfiram]]. 

#### Mechanism of Action
To understand how these inhibitors work, it is essential to review the normal physiological breakdown of [[Effects of Alcohol|Ethanol]] in the liver.

1.  **Normal Metabolism:**
    *   Ethanol is oxidized to Acetaldehyde by the enzyme Alcohol dehydrogenase (ADH).
    *   Acetaldehyde (a highly toxic intermediate) is rapidly oxidized to non-toxic Acetate (or acetic acid) by the enzyme Aldehyde dehydrogenase (ALDH).
2.  **Inhibited Metabolism:**
    *   Disulfiram irreversibly inhibits Aldehyde dehydrogenase.
    *   When a patient on this medication consumes Ethanol, the metabolism stops at the second step.
    *   This results in a massive accumulation of Acetaldehyde in the blood, leading to highly unpleasant and aversive physiological responses.

> [!warning] Diagram Alert
> flowchart showing the metabolic pathway of ethanol to acetate highlighting the specific inhibition of aldehyde dehydrogenase by disulfiram

#### The Disulfiram-Alcohol Reaction
When a patient on Disulfiram consumes even small amounts of Alcohol, the buildup of Acetaldehyde produces a rapid and severe clinical syndrome known as the **Disulfiram-alcohol reaction**. 

*Clinical Manifestations include:*
*   Intense Flushing (vasodilation)
*   [[Tachycardia]] and Palpitations
*   Hyperventilation
*   Severe Nausea and [[Vomiting]]
*   Headache
*   Hypotension
*   Sweating and [[Vertigo]]

*Note: The anticipation of this severe reaction acts as a strong psychological deterrent against alcohol consumption.*

#### Therapeutic Uses and Dosing
*   **Indication:** Maintenance therapy for Alcohol Use Disorder (AUD) / Alcohol abstinence.
*   **Patient Selection:** Best suited for patients who are highly motivated and committed to sustained abstinence. It should only be started after the individual has undergone complete withdrawal and detoxification.
*   **Dosage:** Typically administered orally at 250–500 mg/day.

#### Pharmacokinetics and Drug Interactions
Disulfiram and its metabolites do not exclusively inhibit ALDH; they also interact with several other enzymatic pathways, making drug interactions a critical clinical consideration.

*   **Enzyme Inhibition:** It inhibits enzymes containing sulfhydryl groups.
*   **CYP450 Inhibition:** It acts as a potent inhibitor of hepatic Cytochrome P450 enzymes.
*   **Clinical Consequence:** This inhibition decreases the clearance and increases the plasma concentration (and potential toxicity) of several commonly co-administered drugs. 

| Drug Class/Name | Result of Interaction with Disulfiram |
| :--- | :--- |
| **[[Phenytoin]]** | Increased plasma levels leading to Phenytoin toxicity (e.g., ataxia, nystagmus). |
| **Warfarin** | Decreased metabolism leading to increased bleeding risk and elevated INR. |
| **[[Barbiturates]]** | Prolonged CNS depression. |
| **Chlordiazepoxide** | (and other specific [[Benzodiazepines]]) Increased sedation and respiratory depression. |

#### Related Concept: Alcohol Dehydrogenase Inhibitors
*Do not confuse Aldehyde Dehydrogenase inhibitors with Alcohol Dehydrogenase inhibitors.*
*   **Fomepizole:** A competitive inhibitor of Alcohol dehydrogenase. It prevents the *first* step of metabolism. It is used as an antidote for [[Alcohol - Acute and Chronic|Methanol poisoning]] and [[Ethylene glycol poisoning]] to prevent the formation of their toxic metabolites (like formic acid and oxalic acid), allowing the parent alcohols to be excreted unchanged in the urine. 

#### Mnemonic
To remember the drug and its specific enzyme:
*   **DIS-AL-firam** inhibits **AL-dehyde** dehydrogenase. 
*   **Disulfiram** makes you **DIS-like** **RUM** (due to the toxic acetaldehyde buildup).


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
