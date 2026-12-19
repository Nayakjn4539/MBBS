---
status: pending
tags: []
subject: Pharmacology
topic: Drugs For Constipation And Diarrhoea
up: 832
---
# Diphenylmethanes

### **Diphenylmethanes (Stimulant Laxatives)**

Diphenylmethanes belong to the broader category of stimulant laxatives (also known as irritant laxatives). The most clinically relevant drugs in this class are **[[Bisacodyl]]** and **[[Sodium picosulfate]]**. These agents are highly effective for short-term management of constipation and for bowel clearance before medical procedures.

#### **Mechanism of Action**
Diphenylmethane derivatives work through direct and local stimulation of the gastrointestinal tract:
*   **Direct Stimulation:** They directly stimulate [[Absorption of Carbohydrates|enterocytes]], enteric neurons, and GI smooth muscle.
*   **Inflammatory Response:** They induce a limited, low-grade mucosal inflammation in the small bowel and colon.
*   **Fluid Accumulation:** The localized inflammation and irritation promote the accumulation of water and [[Normal maintenance fluid and electrolyte requirements|electrolytes]] within the intestinal lumen.
*   **Enhanced Motility:** Increased fluid volume and direct muscle stimulation drastically increase intestinal motility and trigger [[peristalsis]].

> [!warning] Diagram Alert
> Flowchart illustrating the conversion of prodrug bisacodyl by endogenous esterases, subsequent mucosal irritation, fluid accumulation, and eventual reflex peristalsis

#### **Key Drugs in the Class**

##### **1. Bisacodyl**
Bisacodyl is the prototype diphenylmethane and is widely used in both inpatient and outpatient settings. 
*   **Prodrug Activation:** It is administered as a prodrug and requires hydrolysis by endogenous esterases in the bowel to become active.
*   **Absorption and Excretion:** It acts locally in the gut and is predominantly excreted in the stool. Only about 5% of the drug is absorbed systemically, which is then conjugated in the liver and excreted in the urine as a glucuronide.

##### **2. Sodium picosulfate**
*   Similar in action and efficacy to Bisacodyl. It is most frequently used as a liquid preparation for extensive bowel cleansing regimens.

#### **Pharmacokinetics & Administration of Bisacodyl**

| Route of Administration | Formulation Type | Onset of Action | Clinical Application |
| :--- | :--- | :--- | :--- |
| **Oral** | Enteric-coated tablets, Regular tablets | 6 to 10 hours | Given at bedtime to produce a morning bowel movement. |
| **Rectal** | Suppository | 15 to 60 minutes | Used for rapid evacuation of the distal bowel. |

*Dosage Guidelines (Bisacodyl):*
*   **Adults:** 10 mg daily (maximum up to 30 mg).
*   **Children (6–12 years):** 5 to 10 mg daily.

#### **Therapeutic Uses**
1.  **[[Constipation]]:** Used primarily for atonic constipation (sluggish bowel) in patients who do not respond to bulk-forming laxatives or osmotic laxatives.
2.  **Bowel Cleansing:** Essential for complete bowel evacuation prior to colonoscopy, abdominal X-ray, or gastrointestinal surgeries.

#### **Adverse Effects & Precautions**
While effective, diphenylmethanes carry significant risks if abused or used chronically.

*   **Atonic Nonfunctioning Colon (Cathartic Colon):** Chronic use leads to the loss of normal bowel tone and dependency on the drug for defecation. *Crucial Rule: These agents should **not** be used for more than 10 consecutive days.*
*   **Fluid and Electrolyte Deficits:** Overdosage or chronic abuse leads to severe catharsis, resulting in dehydration and dangerous [[hypokalemia]].
*   **Mucosal Damage:** Can cause significant mucosal irritation and colonic ischemia.
*   **Gastrointestinal Upset:** Cramping, abdominal pain, and nausea are common due to aggressive peristalsis.

***

### 🧠 **Mnemonic for Bisacodyl:** **BISA**
Remember the key features of Bisacodyl using the acronym **BISA**:
*   **B** - **Bowel cleansing** (Excellent for colonoscopy prep)
*   **I** - **[[Inflammation]]** (Acts by inducing low-grade mucosal inflammation)
*   **S** - **Short-term use only** (Do not use for > 10 days!)
*   **A** - **Atonic colon** (Major risk of chronic abuse)

***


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
