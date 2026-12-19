---
status: pending
tags: []
subject: Pharmacology
topic: Drugs For Constipation And Diarrhoea
up: 842
---

# Liquid Paraffin

### Liquid Paraffin (Mineral Oil)

Liquid paraffin, commonly referred to as mineral oil, is an orally administered pharmacological agent classified under lubricant laxatives. It is primarily utilized in the management of [[constipation]] to ease defecation without stimulating bowel motility directly.

#### Mechanism of Action
Liquid paraffin acts purely via a physical mechanism. Once administered, it coats the faecal matter and the [[intestinal mucosa]] with a hydrophobic film. This lubrication retards water reabsorption from the stool, keeping the stool soft and facilitating the smooth passage of hard stools through the [[Right-Sided Heart Failure#Gastrointestinal Tract|gastrointestinal tract]]. 

> [!warning] Diagram Alert
> Flowchart demonstrating the coating of hard stools by liquid paraffin, retention of water in the intestinal lumen, and subsequent facilitated bowel evacuation

#### Clinical Indications
*   **Routine Constipation:** Used to relieve episodic or acute constipation.
*   **High-Risk Patients:** Highly beneficial for bedridden patients or those recovering from conditions where straining during defecation must be strictly avoided, such as post-[[Myocardial Infarction)|myocardial infarction]], [[Stroke and Rheumatic Heart Disease|stroke]], fractures, or postoperative convalescence.

#### Administration Guidelines
*   **Posture:** The drug *must* be taken orally in a strictly upright position. 
*   **Timing:** It should **never** be administered at bedtime or in a lying-down position to minimize the risk of aspiration. 

#### Adverse Effects
Chronic or improper usage of liquid paraffin is associated with several distinct side effects, limiting its utility for long-term management of constipation.

| Adverse Effect | Description / Clinical Significance |
| :--- | :--- |
| **Lipid Pneumonia** | Aspiration of the oil into the lungs can cause severe lipoid or lipid pneumonia. This is why administration in an upright position is mandatory. |
| **Vitamin Malabsorption** | Prolonged or chronic use impairs the intestinal absorption of [[Vitamins (Fat Soluble - A, D, E, K)\|fat-soluble vitamins]] (Vitamins A, D, E, and K), potentially leading to deficiency syndromes. |
| **Faecal Leakage** | The oil can cause involuntary leakage of faecal matter through the anal sphincter, which often leads to soiling of clothes and distressing perianal itching (pruritus ani). |

#### Important Drug Interactions
*   **[[Docusates]] (Dioctyl sodium sulfosuccinate):** Liquid paraffin should **not** be co-administered with docusates. Docusates act as anionic detergents that disrupt the mucosal barrier. This disruption inappropriately enhances the systemic absorption of the non-absorbable mineral oil, leading to toxic systemic reactions and foreign body granuloma formation in tissues.

#### Mnemonic for Liquid Paraffin
To easily remember the precautions and adverse effects, use the mnemonic **LIPID**:
*   **L** - **L**eakage from the anal sphincter (soiling).
*   **I** - **I**nteracts dangerously with docusates.
*   **P** - **P**neumonia (lipid pneumonia) risk upon aspiration.
*   **I** - **I**nterferes with fat-soluble vitamins (A, D, E, K).
*   **D** - **D**o NOT give in a lying-down position or at bedtime.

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
