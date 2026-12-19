---
status: pending
tags: []
subject: Pathology
topic: Salivary Glands
up: 563
---

# Adenoid Cystic Carcinoma

### Adenoid Cystic Carcinoma (Cylindroma)

Adenoid cystic carcinoma, also historically referred to as a cylindroma, is a highly malignant and aggressive neoplasm arising primarily from the salivary glands. It is characterized by a dual population of [[Simple diffusion|epithelial cells]] and myoepithelial cells and is notorious for its relentless infiltrative nature, particularly along nerve sheaths. 

#### Clinical Presentation
* **Age of Onset:** Peak incidence is typically in the fifth decade of life.
* **Symptoms:** Usually presents as a gradually enlarging salivary mass. 
* **Neurological Signs:** Unlike many other salivary gland tumors, it is frequently accompanied by pain and paraesthesias due to its strong propensity for perineural invasion. 

#### Gross Morphology
Despite its name containing the word "cystic", the gross appearance is typically solid. 
* **Appearance:** Appears as a well-defined but unencapsulated solid mass.
* **Cut Surface:** The cut surface is firm and solid; it rarely displays actual cystic spaces to the naked eye.
* **Infiltration:** In late stages, the tumor can be seen grossly infiltrating the surrounding normal tissue.

#### Microscopic Features
The tumor is composed of a mixture of duct-lining epithelial cells and myoepithelial cells. It exhibits three primary histological patterns, which often coexist within the same lesion. 

> [!warning] Diagram Alert
> Microscopic representation of the cribriform 'Swiss-cheese' pattern showing nests of tumor cells around cylindrical spaces filled with basophilic material

| Histological Pattern | Microscopic Description | Clinical Significance |
| :--- | :--- | :--- |
| **Cribriform pattern** | The most common and easily recognizable pattern. Tumor cells are arranged in nests around cylindrical spaces, creating a classic **Swiss-cheese appearance**. | Spaces contain mucinous, hyalinized, or PAS-positive basophilic material. |
| **Tubular pattern** | Tumor cells are arranged in distinct layers that form well-defined ductal structures. | Usually implies a slightly better degree of differentiation. |
| **Solid pattern** | Composed of dense, solid sheets of tumor cells with no intervening spaces or ductal formations. | Associated with a higher grade and more aggressive clinical behavior. |

* **Key Pathological Hallmark:** Perineural invasion is a striking and almost universal microscopic feature. The malignant cells typically infiltrate and spread extensively along the nerve sheaths. 

#### Treatment and Prognosis
* **Surgical Management:** Complete surgical resection is the primary modality of treatment. 
* **Nerve Involvement:** Due to extensive perineural invasion, radical surgery often necessitates the sacrifice of the [[facial nerve]] for complete tumor eradication.
* **Adjuvant Therapy:** Postoperative radiation therapy is strongly recommended.
* **Prognosis:** The tumor is highly malignant. Even though it may grow slowly, it has a high rate of local recurrence and can metastasize hematogenously (most commonly to the lungs) late in the disease course. 

#### Mnemonic for Quick Recall
To remember the key high-yield features of Adenoid Cystic Carcinoma, use the mnemonic **SWISS**:
* **S** - Solid gross appearance (rarely actually cystic)
* **W** - Widespread perineural invasion (causes pain)
* **I** - Intervening spaces containing PAS-positive basophilic material
* **S** - Salivary gland tumor (most common in minor and major glands)
* **S** - Swiss-cheese appearance (classic cribriform pattern)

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
