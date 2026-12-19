---
status: pending
tags: []
subject: Pharmacology
topic: Drugs For Constipation And Diarrhoea
up: 844
---

# Lubiprostone

**Lubiprostone** is a novel, highly specific chloride channel activator classified under laxative and cathartic drugs used for the management of specific bowel motility disorders. 

#### **Mechanism of Action**
*   **Target:** It selectively activates **type 2 chloride channels** located in the apical membrane of the intestinal epithelium.
*   **Action:** This activation stimulates the active secretion of chloride-rich fluid into the intestinal lumen. 
*   **Result:** The increased luminal fluid effectively softens the stool and promotes bowel motility, facilitating easier bowel movements.

> [!warning] Diagram Alert
> Flowchart demonstrating Lubiprostone binding to type 2 chloride channels on the apical membrane, leading to chloride ion efflux, subsequent water secretion into the intestinal lumen, and increased bowel motility

#### **Pharmacokinetics**
*   **Absorption:** Lubiprostone is poorly bioavailable, meaning it has minimal systemic absorption.
*   **Site of Action:** It acts locally directly within the lumen of the bowel.

#### **Clinical Indications and Dosages**
Lubiprostone is highly effective for chronic forms of constipation. The dosage depends significantly on the underlying indication.

| **Clinical Indication** | **Standard Dosage** | **Notes** |
| :--- | :--- | :--- |
| **Constipation-predominant irritable bowel syndrome** | 8 μg twice daily | Used when general [[laxatives]] are inadequate. |
| **Chronic idiopathic constipation** | 24 μg twice daily | Higher dose required for chronic non-IBS cases. |
| **Opioid-induced constipation** | 24 μg twice daily | Acts to overcome the constipating effects of [[opioid analgesics]] without compromising central [[analgesia]]. |

#### **Adverse Effects**
Due to its localized mechanism of action, systemic side effects are limited, but gastrointestinal and idiosyncratic reactions can occur:
*   **Nausea**: The most common adverse effect, occurring in up to 30% of patients.
*   **[[Diarrhoea]]**: Excessive fluid secretion can overshoot and cause loose stools.
*   **Headache**.
*   **[[Common Respiratory symptoms#Dyspnea|Dyspnea]]** (shortness of breath).
*   **Allergic reactions**.

---
**💡 Mnemonic to Remember Lubiprostone:**
Think of **LUBI** to "Lube the Tube" (Lubricate the intestinal tube):
*   **L** - **Lumen** (acts locally in the gut lumen, poor bioavailability).
*   **U** - **Useful** for Opioid-induced constipation and [[Irritable bowel syndrome]].
*   **B** - **Bowel motility** increased by fluid secretion.
*   **I** - **Ion channel** activator (type 2 chloride channels).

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
