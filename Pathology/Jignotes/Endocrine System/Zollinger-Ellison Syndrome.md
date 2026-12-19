---
status: pending
tags: []
subject: Pathology
topic: Endocrine System
up: 891
---

# Zollinger-Ellison Syndrome

### Definition and Classic Triad

Zollinger-Ellison syndrome (ZES) is a rare gastrointestinal disorder characterized by severe gastric acid hypersecretion and the formation of multiple, treatment-resistant mucosal ulcers. 

The classical diagnostic triad of Zollinger-Ellison syndrome consists of:

| Diagnostic Triad Components |
| :--- |
| 1. Fulminant [[peptic ulcer disease]] |
| 2. Gastric acid hypersecretion |
| 3. Presence of a non-$\beta$ pancreatic islet cell tumour (gastrinoma) |

### Etiopathogenesis and Genetics

The core pathology of ZES is driven by a gastrinoma, which is a gastrin-producing neuroendocrine tumour. 
*   **Origin and Location**: These tumours originate from the endocrine cells of the gut and the [[pancreas]]. While definite G cells have not been identified in the normal human pancreas, the neoplastic cells of these tumours show ultrastructural similarities to intestinal G cells and gastric G cells. The most frequent anatomic locations for a gastrinoma are the [[Parts of GI System|duodenum]] and peripancreatic soft tissues.
*   **Genetic Associations**: A significant proportion of gastrinoma cases are associated with [[Multiple endocrine neoplasia type 1]] (MEN 1 syndrome or Wermer's syndrome). In MEN 1, hyperplasia or adenomas of pancreatic islet cells are observed in approximately 80% of cases, frequently presenting alongside ZES. 

> [!warning] Diagram Alert
> flowchart showing the pathogenesis of Zollinger-Ellison syndrome from gastrinoma formation and gastrin hypersecretion to oxyntic mucosal hyperplasia and multiple gastrointestinal ulcerations

### Pathophysiology and Morphological Changes

The unregulated, massive elaboration of [[gastrin]] by the islet-cell tumour creates a continuous hyperstimulatory state within the [[Right-Sided Heart Failure#Gastrointestinal Tract|gastrointestinal tract]].
*   **Mucosal Hyperplasia**: Excess gastrin induces marked hyperplasia of the oxyntic mucosa (specifically the acid-producing [[parietal cells]]), as well as hyperplasia of the mucous neck cells and other gastric endocrine cells. 
*   **Ulceration**: The resulting hypergastrinaemia drives gross hypersecretion of gastric acid. This immense acidic load overwhelms normal mucosal defense mechanisms, leading to multiple [[peptic ulcers]]. 
*   **Atypical Ulcer Locations**: Unlike typical peptic ulcer disease localized to the gastric antrum or first part of the duodenum, the ulcers in ZES are characteristically multiple and can extend into unusual, distal sites such as the upper jejunum. 

### Clinical Features

*   **Age of Onset**: The usual age of presentation is between 50 and 60 years.
*   **Refractory Ulcers**: Patients typically present with severe, fulminant peptic ulcer disease that is notoriously resistant to standard medical treatments. 
*   **Diarrhoea**: The massive volume of gastric acid inactivates pancreatic enzymes and damages the intestinal mucosa, while the hyperplastic mucous neck cells further contribute to secretory changes, commonly manifesting as severe [[diarrhoea]].

### Laboratory Diagnosis and Investigations

Definitive diagnosis requires a combination of secretory tests and biochemical assays to document both the acid output and the elevated hormone levels. 

#### 1. Gastric Analysis
Gastric analysis is performed to quantify the amount of gastric acid secreted by the stomach, measuring both the Basal acid output (BAO) and the Peak acid output (PAO) following stimulation by a pentagastrin test.
*   **Basal acid output (BAO)**: Normal BAO is up to 5 mEq/hour. In Zollinger-Ellison syndrome, BAO is typically **>20 mEq/hour**.
*   **Peak acid output (PAO)**: Normal PAO is 1–20 mEq/hour. In Zollinger-Ellison syndrome, PAO is typically **>60 mEq/hour**.

#### 2. Biochemical Hormone Assays
*   **Serum gastrin Levels**: Measurement of fasting and secretin-stimulated serum gastrin is the most sensitive and specific test for confirming the diagnosis of Zollinger-Ellison syndrome. In patients with ZES, the administration of [[secretin]] paradoxically triggers a massive surge in gastrin release from the gastrinoma, whereas it would suppress or have no effect on normal G cells. 

### Mnemonic

To easily recall the core features and complications of Zollinger-Ellison Syndrome, remember the acronym **GASTRIN**:
*   **G**astrinoma (non-$\beta$ islet cell tumor)
*   **A**cid hypersecretion (BAO >20 mEq/hr, PAO >60 mEq/hr)
*   **S**tomach, duodenum, and jejunum ulcers (unusual distal sites)
*   **T**reatment-resistant peptic ulcer disease
*   **R**elated to MEN-1 syndrome
*   **I**slet cell origin 
*   **N**eck cell hyperplasia (causing prominent diarrhoea)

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
