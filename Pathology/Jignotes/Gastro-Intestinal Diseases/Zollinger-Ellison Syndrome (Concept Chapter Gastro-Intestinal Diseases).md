---
status: pending
tags: []
subject: Pathology
topic: Gastro-Intestinal Diseases
up: 581
---

# Zollinger-Ellison Syndrome (Concept Chapter Gastro-Intestinal Diseases)

### Zollinger-Ellison Syndrome (ZE Syndrome)

[[Zollinger-Ellison syndrome]] is a rare, severe disorder characterized by the triad of fulminant [[peptic ulcer disease]], massive gastric acid hypersecretion, and the presence of a non-beta pancreatic islet cell tumour known as a gastrinoma. The tumour continuously secretes the hormone [[gastrin]], overriding normal physiological feedback mechanisms.

#### 1. Aetiopathogenesis and Epidemiology
*   **Age of Onset:** Typically presents in patients between 50 and 60 years of age.
*   **Tumour Origin & Location:** Gastrinoma usually originates from the endocrine cells of the gut and [[pancreas]]. The most frequent locations are the [[Parts of GI System|duodenum]] and peripancreatic soft tissues.
*   **Syndromic Association:** While many cases are sporadic, gastrinoma is strongly associated with [[Multiple endocrine neoplasia type 1]] (MEN 1 syndrome or Wermer's syndrome). Approximately 80% of patients with MEN 1 syndrome show hyperplasia or adenomas of pancreatic islet cells, frequently manifesting as Zollinger-Ellison syndrome alongside parathyroid and pituitary adenomas.

#### 2. Pathophysiology
The continuous overproduction of gastrin from the gastrinoma drives several key morphological and functional changes in the gastrointestinal tract:
*   **Mucosal Hyperplasia:** Excessive gastrin induces the marked hyperplasia of the oxyntic mucosa (parietal cells) leading to monumental gastric acid production.
*   **Glandular Changes:** It also triggers the hyperplasia of mucous neck cells and other endocrine cells.
*   **Ulceration:** The unremitting hyperacidity overwhelms the protective mucosal barrier of the gastrointestinal tract, leading to multiple mucosal ulcers. 

> [!warning] Diagram Alert
> Flowchart illustrating the pathogenesis of Zollinger-Ellison syndrome starting from Gastrinoma formation -> Hypergastrinaemia -> Hyperplasia of oxyntic mucosa -> Hypersecretion of gastric acid -> Treatment-resistant multiple peptic ulcers

#### 3. Clinical Features
Patients with Zollinger-Ellison syndrome present with prominent and often severe gastrointestinal complaints:
*   **Atypical Peptic Ulcers:** Patients develop multiple, treatment-resistant [[peptic ulcers]]. Unlike typical peptic ulcers, these can extend beyond the first portion of the duodenum into unusual sites like the upper jejunum.
*   **Chronic Diarrhoea:** Hyperplasia of the mucous neck cells and the sheer volume of highly acidic gastric juice inactivating pancreatic enzymes in the small intestine result in severe, chronic [[diarrhoea]].

#### 4. Laboratory Diagnosis and Findings
The diagnosis relies on establishing the presence of severe gastric acid hypersecretion and elevated serum gastrin.

*   **Gastric Analysis:** Aspirational studies of gastric juice generally reveal extreme hyperacidity.
    *   **Basal acid output (BAO):** Markedly elevated, typically >20 mEq/hour (Normal is up to 5 mEq/hour).
    *   **Peak acid output (PAO):** Following a pentagastrin stimulation test, PAO is typically >60 mEq/hour.
*   **Biochemical Blood Tests:**
    *   **Fasting Serum Gastrin:** Measurement of fasting and secretin-stimulated serum gastrin is the most sensitive and specific test for diagnosing Zollinger-Ellison syndrome. 

| Diagnostic Parameter | Normal Individual / Typical Peptic Ulcer | Zollinger-Ellison Syndrome |
| :--- | :--- | :--- |
| **Basal acid output (BAO)** | Up to 5 mEq/hour (or 5-15 in regular DU) | **>20 mEq/hour** |
| **Peak acid output (PAO)** | 1–20 mEq/hour (or 20-60 in regular DU) | **>60 mEq/hour** |
| **Fasting Serum Gastrin** | Normal limits | **Markedly elevated** |
| **Ulcer Characteristics** | Solitary, mostly proximal duodenum/stomach | **Multiple, extending into jejunum, refractory to standard therapy** |

#### Mnemonic to Remember Zollinger-Ellison Syndrome
**"ZEST"**
**Z** – **Z**ollinger-Ellison (Hypersecretion)
**E** – **E**ndocrine tumour (Gastrinoma, think **E**xtra association with MEN-1)
**S** – **S**ecretin test (used for diagnosis; paradoxically increases gastrin)
**T** – **T**reatment-resistant multiple ulcers (often reaching the jejunum)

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
