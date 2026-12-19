---
status: pending
tags: []
subject: Pharmacology
topic: Drugs For Constipation And Diarrhoea
up: 836
---

# Senna

**Class:** Stimulant laxative / Cathartic agent

#### Mechanism of Action
* Acts primarily on the large intestine (colon).
* Induces a low-grade inflammation of the [[intestinal mucosa]], which subsequently stimulates the [[enteric nervous system]].
* This local stimulation leads to increased intestinal contraction and enhances propulsive [[peristalsis]], promoting bowel evacuation.

> [!warning] Diagram Alert
> Flowchart showing Senna ingestion -> passage to large intestine -> mild mucosal inflammation -> stimulation of enteric nervous system -> increased peristalsis -> bowel evacuation

#### Pharmacokinetics & Administration
* **Onset of action:** Typically takes **6 to 8 hours** to produce a clinical effect.
* **Dosing schedule:** Due to its delayed onset, it is practically administered as a **night dose** (at bedtime) to produce a morning bowel movement.
* **Duration of therapy:** Should be restricted to **short-term therapy** (maximum of 10 days) to prevent the development of a laxative habit and abuse. 
* **Dosing principle:** Always use the lowest effective dosage for the shortest duration required to achieve regular evacuation.

#### Clinical Indications
| Indication | Details / Context |
| :--- | :--- |
| **Opioid-induced constipation** | Serves as an effective, initial non-prescription management strategy to counteract the bowel-slowing effects of [[opioid analgesics]] (e.g., [[morphine]]). |
| **Atonic constipation** | Used in patients with a sluggish bowel (e.g., advanced age, debility) when non-drug measures, bulk-forming agents, and osmotic laxatives fail to provide a satisfactory response. |
| **Bedridden Patients** | Administered orally to treat [[constipation]] in immobilized patients (e.g., post-[[Myocardial Infarction)\|myocardial infarction]], stroke, or fracture). |
| **Bowel Cleansing** | Often utilized as part of the regimen prior to radiological procedures or colonoscopy to completely evacuate the bowel. |

#### Adverse Effects
* **Melanosis coli:** A benign, reversible brownish-black pigmentation of the colonic mucosa seen with prolonged use of the drug.
* **Urine Discoloration:** Can cause the urine to turn a pink or yellow-brown color.
* **Laxative dependence:** Chronic use can lead to dependency, requiring the continuous use of the drug for normal bowel movements.
* **Fluid and Electrolyte Imbalance:** Chronic abuse may cause severe water loss, [[hypokalemia]], and secondary aldosteronism due to excessive loss of electrolytes in the stool.
* **Abdominal cramps:** May cause griping or colic due to intensely increased intestinal contractions.

#### Contraindications & Precautions
* **Spastic constipation / [[Irritable bowel syndrome]]:** Stimulant laxatives are strictly contraindicated because they can worsen the painful spasms.
* **Acute bowel obstruction:** Contraindicated in any form of mechanical obstruction or undiagnosed acute abdominal pain.
* **Prolonged continuous use:** Must be avoided to prevent the development of a "cathartic colon" (loss of normal bowel tone).

#### Mnemonic for Senna
**"SENNA"**
* **S**timulant laxative
* **E**ight hours to act (takes 6-8 hours, best given as a night dose)
* **N**ot for spastic constipation
* **N**on-prescription drug for Opioid-induced constipation
* **A**lters color of colon (Melanosis coli) & urine (Pink/Yellow-brown)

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
