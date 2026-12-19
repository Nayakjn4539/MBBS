---
status: pending
tags: []
subject: Pathology
topic: Gastro-Intestinal Diseases
up: 612
---

# Colitis Associated neoplasia

### Colitis Associated Neoplasia (CAN)

**Definition and Overview**
Colitis Associated Neoplasia (CAN) refers to the development of mucosal dysplasia and subsequent [[Adenocarcinoma#Colorectal Adenocarcinoma|colorectal adenocarcinoma]] in the setting of chronic [[inflammatory bowel disease]] (IBD). It is a well-recognized, severe complication of long-standing colonic inflammation. 

**Prevalence in Inflammatory Bowel Disease:**
*   **[[Ulcerative Colitis]] (UC):** The risk of CAN is **more prominent** and significantly elevated.
*   **[[Crohn's disease]] (CD):** The risk of CAN is **less prominent** compared to UC, but patients are still at a higher risk than the general population, especially when there is extensive colonic involvement.

### Risk Factors for Development of CAN
The risk of developing neoplasia in IBD is directly proportional to several clinical factors. 

*Mnemonic for IBD neoplasia risk factors: **D E E P*** *(Note: This mnemonic and specific clinical criteria are integrated from general medical pathology knowledge to enhance exam readiness).*
*   **D - Duration of disease:** The risk increases significantly in diseases of more than **10 years' duration**. 
*   **E - Extent of disease:** Pancolitis (involvement of the entire colon) carries a much higher risk than localized diseases like left-sided colitis or [[proctitis]].
*   **E - Endoscopic/Histologic Severity:** Persistent, active chronic inflammation increases cellular turnover and DNA damage.
*   **P - [[Primary Sclerosing Cholangitis]] (PSC):** Co-existence of PSC dramatically increases the risk of CAN.

### Pathogenesis and Molecular Alterations
*(Note: The specific molecular sequence contrasting p53 and APC mutations is derived from broader pathology knowledge to provide a complete understanding of the topic).*

The development of CAN follows an **inflammation-dysplasia-carcinoma sequence**, which fundamentally contrasts with the classic adenoma-carcinoma sequence seen in sporadic [[colorectal cancer]].

*   **Role of Chronic Inflammation:** A continuous cycle of mucosal injury and healing leads to oxidative stress. The production of [[reactive oxygen species]] (ROS) and release of inflammatory cytokines cause cumulative DNA damage in the epithelial cells.
*   **Molecular Sequence:**
    *   **Early events:** Mutation or loss of the **p53 tumour suppressor gene** occurs *early* in the pathogenesis of CAN (whereas it is a late event in sporadic cases).
    *   **Late events:** Mutations in the **APC gene** occur *late* in CAN (whereas they act as the initiating "first hit" in sporadic cases).

> [!warning] Diagram Alert
> Flowchart illustrating the inflammation-dysplasia-carcinoma sequence in Colitis Associated Neoplasia, contrasting early p53 loss with late APC loss

### Morphological Features

**Gross Appearance:**
*   Unlike sporadic colorectal cancer which usually arises from a distinct adenomatous polyp, CAN often arises from **flat, visually unremarkable mucosa**.
*   It may manifest as a subtle mucosal irregularity, plaque-like lesions, nodularity, or a fibrotic stricture.
*   Because it is difficult to visualize endoscopically, random quadrant biopsies during surveillance colonoscopy are required to detect early changes.

**Microscopic Features (Histopathology):**
*   **Dysplasia:** The hallmark precursor lesion is epithelial cytologic atypia. 
*   **Grading of Dysplasia:**
    1.  *Negative for dysplasia*
    2.  *Indefinite for dysplasia*
    3.  *Low-grade dysplasia (LGD)*
    4.  *High-grade dysplasia (HGD)*
*   **Cellular Characteristics:** Enlarged, hyperchromatic nuclei, increased nuclear-to-cytoplasmic ratio, loss of cellular polarity, and increased mitotic figures. [[Goblet cells]] are markedly diminished or mucin-depleted in areas of active disease and dysplasia.
*   **Multifocality:** Dysplastic changes are often multifocal due to a "field cancerization" effect across the chronically inflamed mucosa.
*   **Progression:** Left untreated, dysplasia progresses to carcinoma in situ and eventually frank [[adenocarcinoma]].

### Comparison: Sporadic Colorectal Carcinoma vs. Colitis Associated Neoplasia

| Feature | Sporadic Colorectal Carcinoma | Colitis Associated Neoplasia |
| :--- | :--- | :--- |
| **Pathogenic Sequence** | Adenoma-carcinoma sequence | Inflammation-dysplasia-carcinoma sequence |
| **Precursor Lesion** | Distinct adenomatous polyp | Often flat, unremarkable mucosa |
| **p53 Mutation** | Late event | Early event |
| **APC Mutation** | Early event (First hit) | Late event |
| **Multifocality** | Usually solitary | Often multifocal |
| **Distribution** | Left colon/Rectosigmoid predominant | Can be anywhere, dependent on extent of colitis |
| **Age of Onset** | Older adults (usually > 50 years) | Younger age (dependent on IBD onset and duration) |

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
