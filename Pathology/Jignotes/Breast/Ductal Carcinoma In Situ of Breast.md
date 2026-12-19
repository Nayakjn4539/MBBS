---
status: pending
tags: []
subject: Pathology
topic: Breast
up: 845
---

# Ductal Carcinoma In Situ of Breast

# Ductal Carcinoma In Situ (DCIS) of the Breast

### Definition and Pathogenesis
**Ductal Carcinoma In Situ** (DCIS) is a pre-invasive, malignant clonal proliferation of epithelial cells within the breast ducts. 
*   **Key defining feature:** The malignant cell population is strictly limited to the ducts by an intact **basement membrane**.
*   **Cellular structure:** The outer layer of **myoepithelial cells** is preserved, although they may be decreased in number.
*   **Origin:** It typically involves a single ductal system and arises from the **terminal duct lobular unit**.

> [!warning] Diagram Alert
> normal breast duct architecture compared to a duct expanded by ductal carcinoma in situ with an intact basement membrane and preserved myoepithelial cell layer

### Architectural Subtypes
DCIS is morphologically heterogeneous and is classified into different architectural subtypes. The most critical distinction is between comedo and non-comedo types due to differing prognostic implications.

*Mnemonic to remember the subtypes:* **C**razy **S**urgeons **C**an't **P**redict **M**etastasis
(**C**omedo, **S**olid, **C**ribriform, **P**apillary, **M**icropapillary)

| Subtype | Characteristic Morphology | Clinical Significance |
| :--- | :--- | :--- |
| **Comedocarcinoma** | Characterized by solid sheets of high-grade, pleomorphic cells with prominent **central necrosis**. | Associated with a poor prognosis. Necrotic cell membranes frequently undergo **dystrophic calcification**. |
| **Solid** | The entire duct lumen is completely filled with tumor cells. | Lacks the central necrosis seen in the comedo subtype. |
| **Cribriform** | Tumor cells form back-to-back glands, creating a "sieve-like" or "cookie-cutter" appearance. | Often associated with a more indolent course compared to comedo types. |
| **Papillary** | Features large papillae growing inside the ductal lumen. | Can occasionally mimic benign intraductal papillomas. |
| **Micropapillary** | Features small papillae projecting into the duct lumen without fibrovascular cores. | Often multifocal within the breast. |

> [!warning] Diagram Alert
> microscopic cross sections showing the five architectural patterns of ductal carcinoma in situ comedo solid cribriform papillary and micropapillary

### Clinical Presentation and Diagnosis
*   **Asymptomatic:** The vast majority of DCIS cases do not form a palpable mass and are clinically silent.
*   **Incidental finding:** Often discovered as an incidental finding on a breast biopsy performed for another reason.
*   **Mammography**: The most common mode of detection is via screening mammography, which typically reveals clustered or linear **microcalcifications** (especially in the comedo subtype where necrotic debris calcifies). 

### Paget Disease of the Breast
**Paget disease of the breast** is a rare and unique clinical presentation of DCIS (incidence of 1–4%). 

#### Pathogenesis
*   Malignant cells from an underlying **ductal carcinoma** migrate upwards through the **lactiferous duct**.
*   These cells subsequently invade the epidermis of the nipple and areola without breaching the basement membrane.
*   It is almost always associated with an underlying *in situ* or invasive carcinoma of the breast.

#### Clinical Features
*   Presents as an erythematous, pruritic eruption with scaling and crusting of the nipple.
*   Because of its gross appearance, it is frequently and dangerously mistaken for **[[Acute Eczematous Dermatitis|eczema]]**.

#### Microscopic Features
*   **Paget cells**: Large, atypical cells with central nuclei and abundant clear cytoplasm (**perinuclear clearing**) found within the epidermis.
*   **Staining Profile**: Paget cells contain mucin and are **Periodic acid-Schiff** (PAS) positive and diastase resistant. They are also **Oil Red O** positive. They are Keratin positive but S-100 negative, which helps distinguish this disease from **[[melanoma]]**.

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
