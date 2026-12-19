---
status: pending
tags: []
subject: Pharmacology
topic: Antiemetic, Prokinetic And Biliary Drugs
up: 822
---

# Preparations of Pancreatic or Digestive Enzymes

Pancreatic enzyme preparations are commercially available combinations of digestive enzymes designed to replace endogenous pancreatic secretions in patients with compromised pancreatic function.

> [!warning] Diagram Alert
> Flowchart illustrating the normal physiology of pancreatic enzyme secretion, the pathophysiology of exocrine pancreatic insufficiency, and the site of action for pancreatic enzyme replacement therapy in the duodenum

#### Composition of Enzyme Formulations
These formulations primarily consist of three major pancreatic enzymes that are secreted together naturally. 

*Mnemonic to remember the major pancreatic enzymes: **PAL***
*   **P**rotease: Essential for protein digestion (maldigestion leads to protein loss).
*   **A**mylase: Essential for carbohydrate digestion.
*   **L**ipase: Essential for fat digestion. Dosing of enzyme formulations is almost exclusively titrated based on the lipase content.

*Note: Pancrelipase is the primary licensed preparation available (with six different products on the U.S. market). Different commercial pancrelipase products contain varying ratios of [[lipase]], protease, and amylase. Because of these formulation differences, they are generally **not interchangeable**.*

#### Clinical Indications
Replacement therapy with pancreatic enzymes is indicated when the [[pancreas]] loses more than 90% of its ability to synthesize and secrete digestive enzymes, leading to [[Bile Salts|fat malabsorption]] ([[Bile Salts\|steatorrhea]]) and protein maldigestion. Specific indications include:
*   [[Chronic pancreatitis]]
*   [[Cystic fibrosis]]
*   Post-pancreatectomy
*   Other conditions causing severe exocrine pancreatic insufficiency

#### Dosing and Administration
Proper administration is critical for the clinical efficacy of pancreatic enzyme supplements.

*   **Timing:** Must be administered **with meals and snacks** to mimic physiological secretion and ensure the enzymes properly mix with chyme in the [[Right-Sided Heart Failure#Gastrointestinal Tract|gastrointestinal tract]].
*   **Target Delivery:** The therapeutic goal is to deliver approximately **90,000 USP units** of pancreatic lipase to the [[Parts of GI System|duodenum]] during a 4-hour period corresponding to and following a meal.
*   **Dietary Titration:** Alternatively, dosages can be titrated according to the fat content of the patient's diet (approximately **8,000 USP units** of lipase activity are required to digest each 17 g of dietary fat).

| Patient Population | Initial Dose | Maximum Dose |
| :--- | :--- | :--- |
| **Adults and Children > 4 years** | 500 USP units of lipase/kg per meal | 2,500 USP units of lipase/kg per meal <br> *OR* <br> 10,000 USP units of lipase/kg per day |
| **Children < 4 years** | Have increased baseline needs; generally start at higher initial doses | Do not exceed maximum recommended daily/meal doses |
| **Breastfeeding Infants** | Require special customized dosing regimens | Do not exceed maximum recommended daily/meal doses |

*Available preparations vary widely in strength, typically containing:*
*   *3,000 to 40,000 USP units of lipase*
*   *10,000 to 136,000 USP units of protease*
*   *15,000 to 218,000 USP units of amylase*

#### Clinical Pearls and Precautions
*   **Maximum Limits:** It is critical **not** to exceed the maximum dosing recommendations (2,500 USP units/kg/meal or 10,000 USP units/kg/day) to avoid serious gastrointestinal toxicity.
*   **Interchangeability:** Do not switch a patient from one brand of pancrelipase to another without careful dosage recalculation, as the enzyme ratios and release mechanisms differ significantly among manufacturers.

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
