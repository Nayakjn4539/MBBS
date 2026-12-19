---
status: pending
tags: []
subject: Pathology
topic: Gastro-Intestinal Diseases
up: 593
---

# Lactase Deficiency

### Overview and Pathophysiology
*   [[Lactose]] (also known as milk sugar) is a carbohydrate consisting of one molecule of [[glucose]] and one molecule of [[galactose]].
*   Under normal physiological conditions, lactose is digested and split into glucose and galactose by the lactase enzyme, which is located in the brush border of [[Absorption of Carbohydrates|enterocytes]] in the small intestine.
*   In lactase deficiency (also referred to as disaccharidase deficiency), there is a decreased function or total lack of this enzyme. 
*   **Mechanism of Disease:** 
    1.  Due to the enzyme deficiency, lactose is not absorbed and continues down the gastrointestinal tract to reach the large intestine.
    2.  Once in the large intestine, the unabsorbed lactose undergoes bacterial fermentation. 
    3.  This fermentation process produces hydrogen gas. 
    4.  Additionally, the unabsorbed carbohydrates act as osmotically active solutes, increasing the intraluminal osmotic pressure and causing an outpouring of water into the intestinal lumen, which culminates in osmotic diarrhea.

> [!warning] Diagram Alert
> flowchart illustrating the normal digestion of lactose in the small intestine versus the pathological pathway in lactase deficiency leading to bacterial fermentation and osmotic diarrhea

### Clinical Features
Patients suffering from lactase deficiency classically present with gastrointestinal symptoms following the ingestion of dairy products. 
*   **Abdominal distension**
*   **Abdominal discomfort** and pain
*   **Flatulence**
*   **[[Acute Diarrhoeal Diseases|Diarrhea]]** (specifically, osmotic diarrhea with frothy, bulky stools)

> **Mnemonic:** To easily recall the clinical presentation of Lactase Deficiency, remember the acronym **FADD**:
> **F**latulence
> **A**bdominal distension
> **D**iscomfort / Pain
> **D**iarrhea

### Laboratory Diagnosis
The diagnosis of lactase deficiency relies on assessing the body's physiological response to a defined lactose load.

#### 1. Breath Hydrogen Test
This is considered the most reliable and preferred non-invasive test for detecting lactase deficiency. 
*   **Principle:** Mammalian cells cannot produce hydrogen; therefore, any hydrogen present in expired air is the direct result of bacterial fermentation of unabsorbed carbohydrates in the gut. 
*   **Procedure:** An oral dose of lactose is administered to the patient, and the levels of hydrogen in the patient's breath are measured.
*   **Interpretation:** About 20% of the hydrogen produced by colonic bacteria is absorbed by the [[intestinal mucosa]] and excreted through respiration. A significant increase in breath hydrogen following the lactose load firmly indicates lactase deficiency.

#### 2. [[Digestion of Carbohydrates|Lactose Tolerance Test]]
This test directly measures the absorption of glucose derived from lactose breakdown.
*   **Procedure:** A 50 g oral dose of lactose mixed in 400 mL of water is administered to the patient. 
*   **Monitoring:** The [[Blood glucose homeostasis|blood glucose]] response is measured sequentially at 0, 30, 60, and 120 minutes (similar to an oral glucose tolerance test). The patient is simultaneously observed for the provocation of symptoms.
*   **Interpretation:** 
    *   *Normal:* Peak rise of blood glucose > 30 mg/dL above the fasting value.
    *   *Abnormal (Deficiency):* Failure of the expected rise in blood glucose (peak rise < 20 mg/dL) alongside the provocation of clinical symptoms strongly indicates [[lactose intolerance]].
*   **Improving Specificity:** To rule out generalized [[malabsorption syndrome]], the test can be repeated by directly administering glucose (25 g) and galactose (25 g). A normal rise in blood glucose after this direct administration confirms that the primary issue is isolated lactose intolerance.

| Feature | Breath Hydrogen Test | Lactose Tolerance Test |
| :--- | :--- | :--- |
| **Substance Measured** | Hydrogen gas in expired air | Blood glucose levels |
| **Pathological Basis** | Bacterial fermentation of unabsorbed lactose | Inability to split lactose into absorbable glucose |
| **Diagnostic Marker** | Increased breath hydrogen | Failure of blood glucose to rise > 20 mg/dL |
| **Reliability** | Highly reliable (Test of choice) | Less reliable |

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
