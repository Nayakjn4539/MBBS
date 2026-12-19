---
status: pending
tags: []
subject: Pharmacology
topic: Drugs For Constipation And Diarrhoea
up: 835
---

# Anthraquinones or Emodins

### Anthraquinones (Emodins)

Anthraquinones, also known as emodins, belong to the pharmacological class of stimulant laxatives or irritant laxatives. They are widely used in the management of [[constipation]] and are primarily derived from natural plant sources. 

#### Common Examples
*   **[[Senna]]** (containing active sennosides)
*   **[[Cascara sagrada]]**
*   **Aloe**

#### Mechanism of Action
Anthraquinones exert their laxative effects directly on the [[Right-Sided Heart Failure#Gastrointestinal Tract|gastrointestinal tract]], primarily targeting the lower bowel.
*   **Activation:** The parent compounds are mostly inactive prodrugs. Upon reaching the colon, they undergo hydrolysis by endogenous bacterial flora to release their active principles (free emodins).
*   **Motility Stimulation:** The active principles directly stimulate the myenteric plexus (Auerbach's plexus) of the [[enteric nervous system]]. This increases [[peristalsis]] and decreases non-propulsive segmentation contractions, propelling the fecal mass forward. 
*   **Fluid Secretion:** They induce a low-grade, localized mucosal inflammation in the large intestine. This promotes active fluid secretion and inhibits the absorption of salt and water in the colon, thereby softening the stool.

> [!warning] Diagram Alert
> Flowchart showing the oral ingestion of inactive Anthraquinones, their transit to the colon, bacterial hydrolysis into active emodins, and subsequent stimulation of the myenteric plexus leading to increased peristalsis and fluid secretion.

#### Pharmacokinetics and Administration
*   **Onset of Action:** Due to the time required for transit to the colon and subsequent bacterial activation, the therapeutic effect typically takes **6 to 8 hours** to manifest. 
*   **Dosing Schedule:** They are ideally administered orally at bedtime. This produces a single, soft, but formed evacuation the following morning.

#### Adverse Effects
While effective for short-term use, the side effect profile limits their utility for chronic administration. 

**Acute Adverse Effects:**
*   Abdominal cramps and griping pain.
*   Excessive purging leading to fluid and electrolyte deficits.
*   Dermatological reactions, including skin rashes and [[fixed drug eruption]].
*   Harmless discoloration of urine (red, pink, or yellow-brown), which can alarm uninformed patients.

**Chronic Adverse Effects (Occurring after 4–12 months of regular use):**
*   **Melanosis coli:** A benign, reversible, dark pigmentation of the colonic mucosa.
*   **Colonic atony (Cathartic Colon):** Loss of normal bowel tone and dependence on laxatives for bowel movements, resulting from damage to the myenteric plexus.

### Clinical Summary Table

| Feature | Description |
| :--- | :--- |
| **Drug Class** | Stimulant laxatives / Irritant laxatives |
| **Key Drugs** | Senna, Cascara sagrada, Aloe |
| **Target Site** | Colon |
| **Onset of Action** | 6–8 hours (taken at bedtime for morning bowel movement) |
| **Major Chronic Toxicity** | Melanosis coli, Colonic atony |

#### Mnemonic for Anthraquinone Side Effects
To remember the adverse effects of Anthraquinones, remember the word **SCREAM**:
*   **S**ecretion of fluid (Excessive purging)
*   **C**olonic atony (with chronic use)
*   **R**ed/Pink/Yellow-brown urine
*   **E**ruptions (fixed drug eruption)
*   **A**bdominal cramps
*   **M**elanosis coli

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
