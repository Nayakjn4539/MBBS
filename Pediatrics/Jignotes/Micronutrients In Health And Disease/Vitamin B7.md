---
status: pending
tags: []
subject: Pediatrics
topic: Micronutrients In Health And Disease
up: 97
---

# Vitamin B7
Also known as biotin

#### Physiology and Functions
*   Biotin acts as a vital coenzyme for several carboxylase enzymes in the body. 
*   It plays a critical role in regulating multiple metabolic pathways, fundamentally supporting:
    *   [[Gluconeogenesis]]
    *   Amino acid metabolism
    *   Fatty acid synthesis
*   In addition to dietary intake, there is significant bacterial production of biotin in the large intestine, which supplements the body's requirements, making primary dietary deficiency extremely rare under normal circumstances.

#### Dietary Sources
Biotin is widely distributed in naturally occurring foods. Rich dietary sources include:
*   Liver
*   Egg yolk
*   [[Milk]]
*   Meat
*   Yeast extracts

#### Etiology of Biotin Deficiency
**1. Dietary / Acquired Causes**
*   **Raw Egg Consumption:** The most classical acquired cause of deficiency. Consuming a large number of raw eggs leads to biotin deficiency because raw egg whites contain avidin. 
*   Avidin is a glycoprotein that strongly binds to biotin and prevents its intestinal absorption. It is resistant to gastrointestinal enzymes but is easily denatured and destroyed by cooking.

**2. Genetic / [[Inborn Errors of Metabolism]]**
*   **Multiple carboxylase deficiency:** A genetic disorder affecting the activity of carboxylase synthetase (also referred to as holocarboxylase synthetase deficiency).
*   **Biotinidase deficiency:** A genetic defect affecting the enzyme biotinidase, which is crucial for the normal recycling of biotin within the body.

> [!warning] Diagram Alert
> Flowchart illustrating the normal absorption of biotin in the gut, the inhibitory binding effect of avidin from raw eggs, and the intracellular recycling pathway involving the biotinidase enzyme

#### Clinical Features
Deficiency of biotin presents with a constellation of dermatological, gastrointestinal, and neurological signs:
*   **Gastrointestinal:** Anorexia, vomiting.
*   **Dermatological:** Dry, scaly [[Atopic Dermatitis|dermatitis]], glossitis.
*   **Neurological:** Developmental delay, [[seizures]].

> **Mnemonic for Biotin Deficiency Symptoms: "VAG DS"**
> *   **V**omiting
> *   **A**norexia
> *   **G**lossitis
> *   **D**ermatitis (dry, scaly)
> *   **S**eizures / Slow development (Developmental delay)

#### Diagnosis
*   **Clinical Evaluation:** Often based on a characteristic dietary history (e.g., raw egg diet) combined with the classic symptoms.
*   **Biochemical/Genetic Testing:** For genetic forms, the diagnosis is confirmed via urinary organic acid analysis. Both biotinidase deficiency and multiple carboxylase deficiency fall under the category of [[Organic Aciduria#Organic Acidurias|organic acidurias]].
*   **Screening:** Biotinidase deficiency is frequently identified early in life through newborn screening programs utilizing a dried blood spot.

#### Management and Treatment
Treatment is highly effective and consists of oral biotin supplementation as a form of cofactor therapy. The dosage varies based on the underlying etiology.

| Condition | Recommended Therapy | Duration |
| :--- | :--- | :--- |
| **Nutritional Biotin Deficiency** | Oral biotin 5-10 mg daily | 2 to 3 weeks |
| **Biotinidase deficiency** | Oral biotin 5-10 mg daily | Lifelong |
| **Propionic acidemia** | Oral biotin 5-10 mg daily | Lifelong |
| **Multiple carboxylase deficiency** | Oral biotin 10-40 mg daily | Lifelong |

*Note: Biotin replacement is an inexpensive, highly effective, and non-immunogenic treatment that readily crosses the Blood-Brain Barrier, making it an excellent targeted therapy for these specific metabolic and nutritional defects.*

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
