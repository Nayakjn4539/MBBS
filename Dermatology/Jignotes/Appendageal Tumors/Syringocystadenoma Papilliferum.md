---
status: pending
tags: []
subject: Dermatology
topic: Appendageal Tumors
up: 263
---

# Syringocystadenoma Papilliferum

### Syringocystadenoma Papilliferum (SCAP)

**Syringocystadenoma papilliferum** (also known as **syringadenoma papilliferum**) is an uncommon, benign adnexal neoplasm of the skin that frequently arises in association with a pre-existing hamartoma and classically presents on the head or neck.

#### Epidemiology and Disease Onset
*   **Congenital Presentation:** Around **50%** of these lesions are present at birth.
*   **Early Development:** An additional **15% to 30%** develop before puberty.
*   **Adolescent Changes:** They may grow or become more pronounced during adolescence, developing into extensive verrucous or papillary plaques.

#### Clinical Features
The clinical presentation of syringocystadenoma papilliferum can vary significantly depending on the stage of development and location:
1.  **Classic Locations:** The majority of lesions occur on the **scalp** and **face**. However, they can also be found in atypical locations such as the genital and inguinal regions.
2.  **Primary Morphology:**
    *   **Papules:** Present as rose-red papules of firm consistency, varying from 1 to 3 mm in size. These frequently occur in groups.
    *   **Vesicle-like Inclusions:** Pinpoint to pinhead-sized inclusions filled with clear fluid may be visible.
    *   **Umbilication:** Some papules may be centrally umbilicated, closely simulating **[[molluscum contagiosum]]**.
3.  **Plaque Formation:** Over time, especially during adolescence, they can evolve into extensive verrucous or papillary plaques.

#### Pathogenesis and Associations
*   **Nevus Sebaceus of Jadassohn**: This is the most highly tested association. Syringocystadenoma papilliferum develops within a pre-existing **nevus sebaceus** in approximately **one-third (33%)** of patients. 

> [!warning] Diagram Alert
> clinical photograph showing a verrucous, yellowish-pink plaque on the scalp with a localized nodular overgrowth representing syringocystadenoma papilliferum arising within a nevus sebaceus

#### Histopathology
The histopathological features of syringocystadenoma papilliferum are highly distinctive and represent high-yield material for dermatology and pathology board exams.

| Feature Category | Microscopic Findings |
| :--- | :--- |
| **Architecture** | **Ductlike structures** extend downward from the surface epithelium into the dermis. Cystic invaginations are common. |
| **Intraluminal Projections** | Numerous **papillary projections** extend into the cystic lumina. |
| **Cellular Lining** | The papillary projections are lined by a characteristic **glandular epithelium** consisting of **two rows of cells** (an inner columnar layer and an outer cuboidal layer). |
| **Stroma** | The dermal core of the papillae and the surrounding stroma contain a dense inflammatory infiltrate rich in **plasma cells**. |
| **Immunohistochemistry** | The tumor cells typically stain positive for **CEA** (carcinoembryonic antigen). |

> [!warning] Diagram Alert
> high-power microscopic illustration showing a cystic invagination lined by a double layer of epithelium with papillary projections and a dense stromal infiltrate of plasma cells

#### Complications and Malignant Transformation
While inherently benign, **syringocystadenoma papilliferum** has a well-documented, albeit rare, potential for malignant transformation. 
*   It can undergo malignant degeneration into **syringocystadenocarcinoma papilliferum**.
*   When associated with a nevus sebaceus, other secondary neoplasms (like [[basal cell carcinoma]] or [[trichoblastoma]]) may also arise in the same field.

#### Management
Due to the progressive nature of the plaques and the small risk of malignant transformation, the definitive treatment is surgical.
*   **Treatment of Choice:** **Excision** is the recommended modality. It allows for complete removal and provides tissue for histopathological confirmation to rule out any malignant changes.

---

### Mnemonic
To easily recall the high-yield board facts regarding this tumor, remember the acronym **SCAP** (for **S**yringo**C**ystadenoma **A**denoma **P**apilliferum):

*   **S** - **Scalp** is the most common location.
*   **C** - **CEA** positive / **C**ystic invaginations with double cell layers.
*   **A** - Associated with **Nevus sebaceus of Jadassohn** (in 1/3 of cases).
*   **P** - **Plasma cells** densely pack the stroma / **P**apillary projections.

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
