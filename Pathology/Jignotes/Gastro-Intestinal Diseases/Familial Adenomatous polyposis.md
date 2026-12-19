---
status: pending
tags: []
subject: Pathology
topic: Gastro-Intestinal Diseases
up: 618
---

# Familial Adenomatous polyposis
Familial Adenomatous Polyposis (FAP) is a well-characterized hereditary cancer syndrome of the colon. It is part of the hereditary polyposis syndromes and is notorious for its extremely high potential to progress to [[colorectal cancer]]. 

#### Genetics and Inheritance
*   **Mode of Inheritance:** It is an autosomal dominant disorder.
*   **Genetic Defect:** The condition is caused by a genetic defect localized to the APC gene (Adenomatous Polyposis Coli gene).
*   **Chromosomal Location:** The APC gene is a tumor suppressor gene located on chromosome 5.

#### Morphologic Hallmarks
*   **Polyp Burden:** The disease is morphologically characterized by the development of 100s to 1000s of [[adenomatous polyps]] throughout the colon. 
*   **Diagnostic Threshold:** The presence of more than 100 polyps (>100) is typically considered the classical threshold for this diagnosis.

> [!warning] Diagram Alert
> Gross and endoscopic view of the colon demonstrating carpeted mucosa with 100s to 1000s of adenomatous polyps typical of FAP

#### Pathogenesis: The Adenoma-Carcinoma Sequence
The progression from a normal colonic mucosa to invasive cancer in FAP is the prototypical example of the adenoma-carcinoma sequence. 

*Mnemonic:* **AAS** can be used to remember the **A**denoma-c**A**rcinoma **S**equence typically seen in polypoid cancers.

The step-wise accumulation of genetic mutations occurs as follows:

| Step in Progression | Genetic Alteration / Event | Affected Pathway / Chromosome |
| :--- | :--- | :--- |
| **First Hit** | Mutation or loss of the first APC gene allele | Involves the tumor suppressor gene on chromosome 5 |
| **Second Hit** | Loss of the second APC gene allele | Dysregulation of the beta catenin pathway |
| **Intermediate Progression** | K-RAS mutation | Proto-oncogene activation |
| **Malignant Transformation** | p53 mutation | Located on chromosome 17p |

> [!warning] Diagram Alert
> Flowchart illustrating the step-wise adenoma-carcinoma sequence starting from normal colon mucosa -> APC gene hits -> adenoma formation -> K-RAS and p53 mutations -> invasive colorectal carcinoma

#### Clinical Consequences and Management
*   **Malignant Potential:** If left untreated, the risk of progression to colorectal cancer is practically inevitable due to the sheer volume of [[neoplastic polyps]].
*   **Clinical Goal:** The primary objective in managing FAP patients is to aggressively monitor and remove the adenomatous polyps *before* they can progress to invasive carcinoma.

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
