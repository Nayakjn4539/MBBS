---
status: pending
tags: []
subject: Dermatology
topic: Dermal Tumors
up: 268
---

# Meningioma

### Cutaneous Meningioma

**Definition and Pathogenesis**
*   **Cutaneous meningioma** represents a continuum with **rudimentary meningocele**.
*   It results from the aberrant presence of **meningocytes** outside the **calvarium**.
*   If actual brain tissue remnants are present within the lesion, it is specifically termed a **rudimentary cephalocele**.

**Classification**
Cutaneous meningiomas are divided into three distinct types based on their origin and age of onset:
*   **Type I:** Congenital lesions present at birth, characterized by ectopic **arachnoid cells**.
*   **Type II:** Acquired lesions that usually present in adults. These demonstrate **arachnoid cells** surrounding **nerve bundles**.
*   **Type III:** Lesions caused by direct extension or metastasis from **dural neoplasms**. These may develop in the scalp secondary to an **intracranial meningioma** (either through direct erosion of the skull or by extension through an operative defect) or may arise from cranial or spinal nerves.

**Clinical Features**
*   **Morphology:** Clinically, they present as small, hard, fibrous, calcified **subcutaneous nodules** that are adherent to the skin. They generally lack a specific or distinctive external appearance.
*   **Locations:** Most commonly occur over the **scalp**. Other sites include along the **spine**, on the **forehead**, or rarely in the **external ear canal**.
*   **Age of Onset:** Congenital types usually come to medical attention within the first year of life. 
*   **Classic Signs:** When located on the scalp, the lesion may present with a dark tuft of hair or an alopecic patch surrounded by a dark collar of hair, classically known as the **hair collar sign**.
*   *Clinical Pearl:* Some of these lesions may have a hidden connection to the **[[central nervous system]]** (CNS) or an underlying **bony abnormality**, necessitating careful evaluation before any surgical intervention.

**Histopathology and Immunohistochemistry**
*   **Microscopic Appearance:** The tumor is composed of vascular-like anastomosing spaces with **spindle cells** that form characteristic whorls around **collagen bundles**.
*   **Key finding:** Lamellar, calcified **psammoma bodies** are frequently present within the lesion.
*   **Immunostains:** The tumor cells are usually positive for **EMA** (Epithelial Membrane Antigen) and **p63**. This specific staining profile can create diagnostic confusion, as it mimics various **epithelial lesions**.

**Differential Diagnosis for Psammoma Bodies**
While common in meningiomas, **psammoma bodies** are not entirely specific and can also be encountered in the following conditions:
*   **Intradermal nevi**
*   **[[Juvenile xanthogranuloma]]**
*   **[[Schwannomas]]** (specifically those associated with **Carney syndrome**)
*   **[[Papillary carcinoma]]** of the thyroid
*   **Ovarian neoplasms**
*   **Mammary intraductal papilloma**
*   The **[[pituitary gland]]** of the fetus/newborn, **meninges**, **choroid plexus**, and **[[pineal gland]]**.

> [!warning] Diagram Alert
> Illustration showing the anatomical cross-section of the scalp and skull, differentiating the origins of Type I (ectopic), Type II (around nerve bundles), and Type III (extension from intracranial tumor) cutaneous meningiomas.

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
