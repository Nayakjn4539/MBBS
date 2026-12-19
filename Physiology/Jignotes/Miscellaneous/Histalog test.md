---
status: pending
tags: []
subject: Physiology
topic: Miscellaneous
up: 1523
---

# Histalog Test

The **Histalog test** is a specific, provocative gastric function test used to evaluate the secretory capacity of the stomach, specifically targeting the [[parietal cells]] to measure the maximum acid output (MAO). It serves as a diagnostic tool in various gastrointestinal disorders and hematological disorders linked to gastric atrophy.

### Principle of the Test
The test utilizes a subcutaneous injection of **Histalog** (an analogue of [[histamine]]), which acts as a potent secretagogue for gastric acid secretion. The test is designed to stimulate the parietal cells to their maximum capacity to evaluate if the stomach can produce [[Nitric Acid and Hydrochloric Acid|hydrochloric acid]] (HCl) under direct pharmacological stimulation. 

*Note: Historically, the **[[histamine test]]** utilized histamine phosphate (0.01 mg/kg), which required the simultaneous administration of an antihistaminic agent to prevent adverse systemic side effects. The Histalog test follows an identical procedural protocol to the histamine test.*

### Procedure and Protocol
The execution of the Histalog test is highly structured to accurately measure the acid output over a specified period:
1. **Preparation:** The patient is typically in a fasting state to ensure the stomach is clear of food and basal secretions can be accurately assessed.
2. **Administration:** **Histalog** is injected subcutaneously to provoke gastric acid secretion.
3. **Aspiration:** A Ryle's tube (nasogastric tube) is inserted to continuously or periodically aspirate the gastric juice. 
4. **Collection:** After the injection, up to 10 ml of gastric content is aspirated every 10 minutes for a total duration of 1 hour.
5. **Analysis:** The collected samples are analyzed in the laboratory to quantify the maximum acid output (MAO). The normal MAO range is typically 12–60 mEq/hour.

> [!warning] Diagram Alert
> Flowchart depicting the step-by-step clinical protocol of the Histalog test, from patient fasting and subcutaneous injection to timed gastric aspirations using a Ryle's tube

### Clinical Significance and Indications
The Histalog test is highly valuable in the differential diagnosis of conditions involving achlorhydria (absence of hydrochloric acid) or hypochlorhydria (decreased hydrochloric acid). Major clinical indications include:

* **[[Pernicious anemia]]:** A classic condition characterized by autoimmune destruction of parietal cells, leading to achlorhydria and a lack of [[Vitamin B12|intrinsic factor]]. The Histalog test confirms the complete inability of the stomach to secrete acid even under intense stimulation.
* **Subacute combined degeneration of spinal cord:** A neurological complication arising from severe [[vitamin B12 deficiency]] (often secondary to pernicious anemia). Confirming achlorhydria helps establish the underlying gastric etiology.
* **Post-Surgical Evaluation:** The test is highly useful in assessing the remaining maximum acid output following duodenal surgery or gastric surgery (e.g., assessing the efficacy of a vagotomy or antrectomy). 

### Comparison of Provocative Gastric Tests
| Test Name | Stimulant Used | Key Clinical Application |
| :--- | :--- | :--- |
| **Histamine Test** | Histamine phosphate (with antihistamines) | Measures MAO; assesses achlorhydria. |
| **Histalog Test** | Histalog (subcutaneous) | Measures MAO; safer alternative to histamine. |
| **[[Gastric Function Tests#Pentagastrin Test\|Pentagastrin Test]]** | Pentagastrin (6 µg/kg) | Synthetic [[gastrin]] analogue; highly potent stimulator for MAO. |
| **Insulin Test** (Hollander test) | Soluble [[Insulin]] (15 IU) | Induces [[Hypoglycemia in neonate\|hypoglycemia]] to stimulate vagal centers; used to check completeness of vagotomy. |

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
