---
status: pending
tags: []
subject: Pathology
topic: Gastro-Intestinal Diseases
up: 578
---

# Autoimmune Atrophic Gastritis

**Definition**
Autoimmune Atrophic Gastritis (also known as Type A gastritis) is a form of chronic gastritis characterized by an immune-mediated destruction of the [[Parietal cells]] in the Body-fundic mucosa of the stomach. This leads to profound gastric mucosal atrophy, decreased acid production, and impaired absorption of [[Vitamin B12]].

**Etiopathogenesis**
The primary mechanism involves an autoimmune attack directed against the gastric mucosa. 
*   **Autoantibodies**: Three main types of autoantibodies are detected in the serum and gastric juice:
    *   **Type I Antibodies**: Present in about 75% of patients. These are blocking antibodies that prevent the binding of Vitamin B12 to Intrinsic factor.
    *   **Type II Antibodies**: These antibodies prevent the binding of the already formed Intrinsic factor-Vitamin B12 complex to its receptor in the terminal ileum.
    *   **Type III Antibodies**: Present in 85% to 90% of patients. They specifically recognize and attack the alpha and beta subunits of the Gastric proton pump, which is a crucial component of the canalicular microvilli of the Parietal cells.
*   **Associated Conditions**: It is frequently associated with other organ-specific [[Autoimmune diseases]], such as [[Hashimoto Thyroiditis\|Hashimoto's thyroiditis]] and [[adrenocortical hypofunction - Addison's disease|Addison's disease]].

> [!warning] Diagram Alert
> Flowchart depicting the pathogenesis of autoimmune atrophic gastritis leading to achlorhydria, hypergastrinemia, and pernicious anemia

**Pathophysiology**
The autoimmune destruction targets the glandular compartment, setting off a cascade of events:
1.  **Destruction of Parietal Cells**: Leads to a marked reduction in gastric acid secretion, resulting in hypochlorhydria or complete Achlorhydria.
2.  **Loss of Intrinsic Factor**: The loss of Parietal cells severely impairs the secretion of Intrinsic factor. The absence of Intrinsic factor leads to a failure in Vitamin B12 absorption.
3.  **Endocrine Compensation**: The depletion of the gastric acid-producing mucosal area leads to a compensatory hyperplasia of gastrin-producing G cells in the pyloric antrum, which results in marked Hypergastrinaemia.
4.  **Loss of Chief Cells**: The profound atrophy of the glands also involves the loss of [[Chief cells]], resulting in impaired secretion of the proteolytic enzyme pepsin.

**Morphological Features**
*   **Gross/Macroscopic Appearance**:
    *   The condition mainly affects the Body-fundic mucosa, causing significant thinning and atrophy.
*   **Microscopic Appearance**:
    *   **Inflammatory Infiltrate**: The lamina propria displays a prominent, dense infiltration by chronic inflammatory cells, mainly [[Lymphocytes]] and Plasma cells.
    *   **Glandular Atrophy**: There is diffuse chronic atrophic gastritis marked by a disappearance of gastric glands and a loss of both Parietal cells and Chief cells.
    *   **Intestinal metaplasia**: The native gastric epithelium undergoes metaplasia, being replaced by intestinal-type epithelium containing goblet cells.
    *   **Megaloblastic Changes**: The nuclei of the mucosal epithelial cells may appear similarly enlarged to those of megaloblasts found in erythroid precursors.

**Clinical Consequences & Complications**
*   **Pernicious anaemia**: A proportion of patients develop Pernicious anaemia, a specific type of [[Megaloblastic anemia]] caused by the Intrinsic factor deficiency and the resulting Vitamin B12 malabsorption. 
*   **Increased Risk of Malignancy**:
    *   **Gastric carcinoma**: Patients with profound atrophy and Intestinal metaplasia of the gastric mucosa due to Pernicious anaemia are at a significantly increased risk for developing Gastric carcinoma.
    *   **Carcinoid tumour**: The sustained Hypergastrinaemia can drive hyperplasia of neuroendocrine cells, creating a fertile ground for the development of gastric carcinoid tumours.

**Comparison of Gastritis Types**

| Feature | Type A (Autoimmune) Gastritis | Type B (H. pylori) Gastritis |
| :--- | :--- | :--- |
| **Primary Location** | Body-fundic mucosa | Antral mucosa |
| **Pathogenesis** | Autoantibodies against Parietal cells & Intrinsic factor | Infection by *Helicobacter pylori* |
| **Acid Secretion** | Decreased (Achlorhydria) | Variable, often increased or normal |
| **Gastrin Levels** | Markedly increased (Hypergastrinaemia) | Normal or mildly increased |
| **Complications** | Pernicious anaemia, Gastric carcinoma | Peptic ulcers, Gastric carcinoma, MALToma |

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
