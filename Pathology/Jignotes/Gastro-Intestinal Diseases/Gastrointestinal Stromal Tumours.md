---
status: pending
tags: []
subject: Pathology
topic: Gastro-Intestinal Diseases
up: 585
---

# Gastrointestinal Stromal Tumours

### Overview of Gastrointestinal Stromal Tumours (GIST)

Gastrointestinal Stromal Tumour (GIST) is the most common mesenchymal tumour of the [[Right-Sided Heart Failure#Gastrointestinal Tract|gastrointestinal tract]]. Understanding its origin, molecular characteristics, and diagnostic markers is highly crucial for pathology examinations. 

#### Cell of Origin and Location
*   **Origin:** GISTs arise from the interstitial cells of Cajal. These are specialized pacemaker cells responsible for regulating gut peristalsis. 
*   **Anatomic Site:** Normally, these cells are located within the muscularis propria of the gut wall. While GISTs can occur anywhere along the gastrointestinal tract, their most common location is the stomach.

#### Demographics and Clinical Presentation
*   **Age and Gender:** GISTs typically present in the 5th and 6th decades of life and exhibit a male predominance.
*   **Associated Syndrome:** GISTs can occasionally present as part of a classic triad. 
    *   **Carney’s triad**: A rare syndrome that includes:
        1. Gastric [[Gastrointestinal Stromal Tumours|GIST]]
        2. Paraganglioma
        3. Pulmonary chondroma.

> [!warning] Diagram Alert
> Flowchart illustrating the origin of GIST from interstitial cells of Cajal in the muscularis propria, highlighting the molecular mutations (c-KIT, PDGF-RA) leading to tumor formation

#### Molecular Pathogenesis & Genetics
The pathogenesis of GIST is characteristically driven by gain-of-function point mutations in genes encoding for [[BCR-ABL Tyrosine Kinase Inhibitors|tyrosine kinase]] receptors. The continuous activation of these signalling pathways leads to unregulated cellular proliferation.

*   **c-KIT mutation**: This is the most common mutation seen in GISTs. The c-KIT gene encodes the receptor for Steel factor.
*   **PDGF-RA**: Mutation in the Platelet-Derived Growth Factor Receptor Alpha gene is also a frequent driver.
*   **SDH-B**: Succinate Dehydrogenase subunit B mutations can be seen, particularly in wild-type or pediatric GIST cases.

#### Laboratory Diagnosis and Immunohistochemistry (IHC)
The definitive diagnosis of GIST relies heavily on specific [[Merkel cells#Immunohistochemical Markers|immunohistochemical markers]] that help differentiate it from other smooth muscle or neural tumours (like [[leiomyoma]] or schwannoma).

*   **DOG-1**: This is considered the **most specific** diagnostic marker for GIST.
*   **CD117** (c-KIT): Highly sensitive, testing positive in approximately 95% of cases.
*   **CD34**: Frequently positive in GISTs, although less specific than DOG-1 and CD117.

> **Mnemonic for GIST Markers:**
> *A **DOG** named **KIT** bit **34** GHOSTS (GISTs)*
> *   **DOG** = DOG-1 (Most specific)
> *   **KIT** = c-KIT / CD117 (Most sensitive)
> *   **34** = CD34

#### Summary Table: Key Features of GIST

| Feature | Characteristics |
| :--- | :--- |
| **Origin** | Interstitial cells of Cajal |
| **Histological Layer** | Muscularis propria |
| **Most Common Location** | Stomach |
| **Molecular Mutations** | c-KIT gene, PDGF-RA, SDH-B |
| **IHC Markers** | DOG-1, CD117 (c-KIT), CD34 |
| **Associated Syndrome** | Carney's triad |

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
