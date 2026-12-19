---
status: pending
tags: []
subject: Pharmacology
topic: Drugs For Constipation And Diarrhoea
up: 840
---

# Stool Softeners

### Stool Softeners (Faecal Softeners / Emollient Laxatives)

Stool softeners are mild [[laxatives]] commonly used in the pharmacological management of [[constipation]] to soften the faeces and facilitate easier bowel movements without stimulating active [[peristalsis]].

#### Mechanism of Action
*   **Surfactant Action:** These agents act as anionic detergents.
*   **Fluid Penetration:** They soften the stool by lowering the surface tension of the intestinal contents, which allows more water and lipids to penetrate and be retained in the faecal mass. 
*   **Emulsification:** They emulsify the colonic contents and promote net water accumulation in the intestinal lumen through direct action on the [[intestinal mucosa]].

> [!warning] Diagram Alert
> schematic drawing showing an anionic detergent molecule lowering the surface tension of a hard fecal mass, allowing water and lipid molecules to penetrate and soften the stool

#### Key Drug: Docusate Sodium
The prototype and most widely used drug in this class is **Docusate sodium**, also known as **Dioctyl sodium sulfosuccinate** or **DOSS**.

| Pharmacological Parameter | Description |
| :--- | :--- |
| **Onset of Action** | Slow-acting; requires 1 to 3 days to produce a clinical effect. |
| **Oral Dosage** | 100–400 mg/day. |
| **Routes of Administration**| Administered orally (capsules/tablets) or rectally as an enema (50–150 mg dissolved in 50–100 mL). |

#### Clinical Indications
Stool softeners are primarily indicated for mild constipation and situations where forming a soft stool is clinically necessary. 
1.  **Avoidance of Straining:** Highly preferred in conditions where **straining at stools** must be strictly avoided. This includes:
    *   Myocardial infarction (to prevent vagal stimulation/Valsalva maneuver).
    *   [[Haemorrhoids]] and anal fissures.
    *   Post-operative recovery periods.
2.  **Bedridden patients:** Used regularly to prevent the development of atonic constipation or sluggish bowel in immobilized individuals.

#### Adverse Effects & Drug Interactions
While generally safe for short-term use, Docusate sodium has notable side effects and an important drug interaction profile.
*   **Gastrointestinal Effects:** The drug is unpalatable (bitter taste) and can cause nausea and [[Chronic abdominal pain|abdominal pain]].
*   **Genitourinary Effects:** Can cause a harmless pink or yellow-brown discoloration of the urine.
*   **Crucial Drug Interaction:** Because of its powerful detergent properties, docusate sodium disrupts the mucosal barrier of the [[Right-Sided Heart Failure#Gastrointestinal Tract|gastrointestinal tract]]. This enhances the systemic absorption of many otherwise nonabsorbable drugs and toxins. 
    *   *Clinical Pearl:* It should **never** be combined with **[[liquid paraffin]]** (a mineral oil), as the enhanced absorption of the oil can lead to systemic lipid granulomas.

#### Mnemonic for Docusate Sodium (DOSS)
*   **D** – **Detergent** action (lowers surface tension)
*   **O** – **One** to three days for the onset of action
*   **S** – **Straining** at stools is avoided (indicated post-myocardial infarction)
*   **S** – **Synergistic absorption** toxicity (Do not mix with liquid paraffin)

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
