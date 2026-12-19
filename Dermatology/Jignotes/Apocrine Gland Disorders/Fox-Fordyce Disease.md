---
status: pending
tags: []
subject: Dermatology
topic: Apocrine Gland Disorders
up: 201
---

# Fox-Fordyce Disease

### Definition and Etiology
* **Fox-Fordyce disease** is an inflammatory disorder characterized by the obstruction of the **apocrine sweat duct**.
* It is also widely known as **apocrine miliaria**.
* Although predominantly idiopathic, cases of a Fox-Fordyce-like disease have been documented to occur following **laser hair removal**.

> [!warning] Diagram Alert
> illustration showing the obstruction of the apocrine sweat duct leading to the formation of a papule with localized inflammation in an apocrine gland rich area such as the axilla

### Clinical Features
* **Morphology**: Presents classically as **pruritic skin-colored papules**.
* **Sites of Predilection**: Lesions are strictly localized to areas rich in **apocrine glands**, most notably the **axilla** and the **areola** of the nipple.
* **Hallmark Finding**: **Perifollicular xanthomatosis** is a recognized histopathological and clinical hallmark of axillary **Fox-Fordyce disease**.

### Treatment and Management
There is no single form of therapy that is universally effective for all patients. Management often requires trial and error using various modalities.

| Treatment Category | Specific Agents and Procedures |
| :--- | :--- |
| **Topical Therapy** | **[[Corticosteroids\|Topical steroids]]** (weak **corticosteroid creams**)<br>**Topical retinoids** (e.g., **[[tretinoin]]**, **adapalene**)<br>**Topical pimecrolimus**<br>**Topical clindamycin solution**<br>**Benzoyl peroxide** |
| **Systemic Therapy** | **[[Oral contraceptives]]**<br>**Isotretinoin** |
| **Procedural Therapy** | **Intralesional steroids**<br>**Fractional CO2 laser**<br>**UV phototherapy** |
| **Surgical Therapy** | **Surgical excision**<br>**Liposuction-assisted curettage** (particularly successful for axillary lesions) |

### Mnemonic
To easily remember the key facts about Fox-Fordyce Disease, use the **FOX** mnemonic:
* **F** - **F**ollicular / **Apocrine sweat duct** obstruction
* **O** - **O**ral contraceptives (used as a systemic treatment)
* **X** - a**X**illa (most common site, along with the areola)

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
