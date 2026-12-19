---
status: pending
tags: []
subject: Pharmacology
topic: Drugs For Constipation And Diarrhoea
up: 829
---

# Isphagula

### Ispaghula ([[Psyllium]])

Ispaghula, also commonly known as Psyllium, belongs to the broad category of [[laxatives]] and cathartics. It is primarily utilized as a bulk-forming laxative and soluble fibre in the clinical management of [[constipation]]. 

#### Mechanism of Action
*   **Stool Softening and Motility:** Laxatives generally operate by accelerating the motility of the bowel, softening the stool, and increasing the overall frequency of bowel movements.
*   **Bulk Formation:** As a soluble fibre, Ispaghula acts by retaining fluid within the [[Right-Sided Heart Failure#Gastrointestinal Tract|gastrointestinal tract]], which increases the volume and alters the consistency of the stool. 
*   This increase in intraluminal mass mechanically stretches the intestinal wall, which indirectly stimulates [[peristalsis]] and normalizes bowel habits.

> [!warning] Diagram Alert
> Flowchart demonstrating the mechanism of action of bulk-forming laxatives from oral ingestion, water retention in the gut, stool volumization, to the stimulation of peristalsis

#### Therapeutic Indications
**1. Spastic Constipation (Irritable Bowel)**
*   **Clinical Presentation:** Patients typically present with stools that are hard, rounded, stone-like, and significantly difficult to pass.
*   **First-Line Therapy:** Ispaghula or other soluble fibres represent the first-choice laxative therapy for this specific type of constipation. 
*   **Duration of Therapy:** For optimal efficacy, these soluble fibres must be taken continuously over a period of weeks to months.
*   **Contraindication Alert:** In patients suffering from spastic constipation, the use of [[stimulant purgatives]] (such as [[senna]] or [[bisacodyl]]) is strictly contraindicated as they can exacerbate symptoms.

**2. Chronic Constipation and Functional Constipation**
*   Ispaghula serves as a critical pharmacological adjunct to nonpharmacologic approaches.
*   Guidelines universally recommend pairing such treatments with a diet rich in dietary fiber (aiming for 20–35 g daily), alongside adequate fluid intake and appropriate bowel training.

#### Precautions and Adverse Effects
While generally safe, the use of Ispaghula and other laxatives demands specific clinical precautions:
*   **Loss of Pharmacologic Effect of Concomitant Drugs:** By accelerating the transit time through the intestines, laxatives increase the potential for treatment failure of other co-administered medications. This is particularly problematic for poorly absorbed drugs, delayed-acting oral preparations, and extended-release oral preparations.
*   **Electrolyte Imbalances:** Chronic, unmonitored use of laxatives can precipitate dangerous electrolyte imbalances in the patient.
*   **Risk of Dependency:** Many laxatives carry a documented risk of dependency for the user if abused or used chronically without medical oversight.
*   **Mandatory Lifestyle Modifications:** Pharmacotherapy with Ispaghula must not replace healthy habits; fluid intake, dietary fiber consumption, and physical exercise must be strictly continued throughout the duration of laxative therapy.

#### Classification of Common Laxatives and Cathartics
To understand where Ispaghula fits within the broader treatment landscape, observe the different classes of bowel motility modifiers:

| Category | Examples of Laxatives |
| :--- | :--- |
| **Bulk-Forming Laxatives** | Ispaghula (Psyllium), Bran, Methylcellulose, Sodium carboxymethylcellulose |
| **Osmotic Laxatives / Saline** | [[Magnesium hydroxide]], [[Sodium phosphate]], Polyethylene glycol |
| **[[Stool Softeners]] (Emollients)** | Docusate, Mineral oil |
| **Stimulant Purgatives** | Castor oil, Bisacodyl, Cascara, Aloe, Senna |
| **Novel Secretory/Prokinetic Agents** | [[Lubiprostone]], [[Linaclotide]] |

#### Memory Aid for Bulk-Forming Laxatives
> **Mnemonic: "BULK"**
> *   **B** - **Bowel motility** is safely accelerated.
> *   **U** - **Unabsorbed** soluble fibre retains water.
> *   **L** - **Lots** of fluid intake is absolutely required.
> *   **K** - **Keeps** the stool soft for spastic constipation.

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
