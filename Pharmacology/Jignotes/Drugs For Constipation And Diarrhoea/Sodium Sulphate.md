---
status: pending
tags: []
subject: Pharmacology
topic: Drugs For Constipation And Diarrhoea
up: 850
---

# Sodium Sulphate

### Classification
**Sodium sulphate** belongs to the pharmacological class of **saline purgatives** (also known as **osmotic laxatives**). These are poorly absorbable inorganic salts that act rapidly to clear the bowel.

### Mechanism of Action
*   **Osmotic Effect:** After oral administration, **sodium sulphate** remains in the **intestinal lumen** because its ions are poorly absorbed across the **[[intestinal mucosa]]**.
*   **Water Retention:** It exerts a high osmotic pressure, drawing and retaining large amounts of water within the **[[Right-Sided Heart Failure#Gastrointestinal Tract|gastrointestinal tract]]** by the process of **[[osmosis]]**.
*   **Bowel Distension:** The retained water significantly increases the bulk and volume of the **intestinal contents**.
*   **Peristalsis Stimulation:** The mechanical distension of the bowel wall stimulates stretch receptors, triggering vigorous **[[peristalsis]]** and leading to rapid, watery evacuation.

> [!warning] Diagram Alert
> Flowchart illustrating the osmotic mechanism of action of saline purgatives in the intestinal lumen leading to bowel evacuation

### Clinical Uses
Because of its drastic and rapid action, **sodium sulphate** is not used for routine or habitual constipation. Its primary clinical indications include:
1.  **Bowel preparation**: Used to completely empty and cleanse the bowel prior to **gastrointestinal surgery**, **[[Pharyngeal Pouch and Zenker's Diverticulum#Endoscopy|endoscopy]]** (like colonoscopy), or **radiological examination**.
2.  **[[Poisoning]]**: Administered as a purge to speed up the transit and excretion of ingested toxins, unabsorbed drugs, or in cases of **[[food poisoning]]**. 

*Mnemonic to remember the specific uses of Saline Purgatives:* **BP**
*   **B**owel preparation
*   **P**oisoning

### Dosage and Administration
*   **Dose:** 20–30 g given orally.
*   **Onset of Action:** Very rapid; typically produces watery or fluid stools within **1 to 3 hours**.
*   **Administration Instructions:** It is critical that the drug is administered with adequate **fluid intake**. Without sufficient water, the drug can draw fluid directly from the body's systemic circulation, leading to severe volume depletion.

### Precautions and Adverse Effects
*   **[[Metabolic Acidosis|Dehydration]]**: Rapid fluid shifts into the gut can cause systemic fluid volume depletion if adequate water is not co-administered.
*   **Electrolyte imbalance**: The profound purging effect can lead to the loss of essential electrolytes.
*   **Caution in specific populations**: Should be used with extreme caution or avoided in patients with **[[Acute renal failure\|renal failure]]**, **cardiac disease**, or **[[Systemic hypertension\|hypertension]]**. A small portion of sodium may be systemically absorbed, creating a risk for **fluid retention**, **[[edema]]**, and exacerbation of **[[Heart failure|congestive heart failure]]**. 

### Summary Profile

| Feature | Description |
| :--- | :--- |
| **Drug Class** | Saline purgative / Osmotic laxative |
| **Mechanism** | Retains water in the gut via osmosis |
| **Onset of Action** | 1 to 3 hours (watery evacuation) |
| **Standard Dose** | 20–30 g orally |
| **Primary Indications** | Bowel preparation, drug poisoning, food poisoning |
| **Key Requirement** | Must be given with plenty of fluids |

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
