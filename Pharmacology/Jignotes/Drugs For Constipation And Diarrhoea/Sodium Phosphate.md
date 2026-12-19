---
status: pending
tags: []
subject: Pharmacology
topic: Drugs For Constipation And Diarrhoea
up: 851
---

# Sodium Phosphate

#### Classification and Overview
*   **Drug Class:** Sodium phosphate is classified as an **osmotic laxative** or saline laxative.
*   **Action Category:** It belongs to the broader category of [[laxatives]] and cathartics utilized for managing bowel motility disorders and [[constipation]].

> [!warning] Diagram Alert
> flowchart showing the mechanism of osmotic laxatives drawing water into the intestinal lumen leading to bowel distension and evacuation

#### Clinical Indications
Sodium phosphate is a potent agent utilized primarily when thorough and rapid evacuation of the bowel is required. Its main indications include:
*   **Colon preparation:** Widely prescribed to clear the bowel prior to lower gastrointestinal surgery.
*   **Colonoscopy:** Given to ensure a completely clean visual field for endoscopic examination of the large intestine.
*   **Acute Constipation:** Used to stimulate bowel movements and relieve severe constipation.

#### Routes of Administration
Depending on the clinical requirement, sodium phosphate can be administered via two primary routes:
1.  **Oral route:** Commonly ingested by mouth (often formulated as a liquid solution) for complete bowel cleansing prior to medical procedures.
2.  **Rectal route:** Administered locally as an **enema** for rapid, targeted relief of constipation located in the distal colon and rectum.

#### Contraindications and Precautions

| Patient Population | Clinical Recommendation | Rationale |
| :--- | :--- | :--- |
| **Cardiac patients** | **Strictly Avoid** | Administration of sodium salts can produce significant fluid volume shifts and electrolyte imbalances, posing a severe risk to patients with compromised cardiac function. |

#### Mnemonic to Remember Sodium Phosphate
To easily recall the key pharmacological profile of Sodium Phosphate, use the mnemonic **PHOS**:

*   **P** – **[[Urinary catheterisation#Preparation|Preparation]]** (Primary use is bowel preparation for colonoscopy or surgery)
*   **H** – **Heart patients** (Strictly avoid in cardiac patients)
*   **O** – **Osmotic laxative** (Mechanism of action is osmotic retention of water)
*   **S** – **Sodium salt** / **Suppository** (It is a saline laxative that can be given orally or as an enema)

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
