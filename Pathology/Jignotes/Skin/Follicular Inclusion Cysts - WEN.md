---
status: pending
tags: []
subject: Pathology
topic: Skin
up: 914
---

# Follicular Inclusion Cysts - WEN

### Definition and Terminology
A **"Wen"** is a traditional clinical term used to describe a slow-growing, benign cutaneous cyst commonly found on the scalp, face, or trunk. Pathologically, these are non-neoplastic **follicular cysts** that arise from the downward growth of the [[epidermis]] or its appendages, specifically the hair follicle. 

The two most common variants of a "wen" are:
1. **[[Epidermal inclusion cyst]]** (Most common)
2. **Pilar cyst** (Also known as [[trichilemmal cyst]] or colloquially, sebaceous cyst)

*Note: Though frequently referred to clinically as "sebaceous cysts", they rarely originate from the sebaceous glands themselves and do not contain sebum, but rather keratin.*

---

### Pathogenesis
* Originates from the infundibular or isthmic portion of the hair follicle.
* Often caused by the occlusion of the follicular orifice or traumatic implantation of epidermal cells into the dermis.
* The trapped epithelial cells continue to multiply, mature, and desquamate, leading to the accumulation of a paste-like, pultaceous material consisting of [[Keratinocytes|keratin]], sebaceous secretions, and lipid debris within the cystic cavity.

---

### Gross Morphology
* **Appearance:** Firm, dome-shaped, well-circumscribed, and mobile nodule located within the dermis or subcutaneous tissue.
* **Punctum:** An Epidermal inclusion cyst often has a central, dark-colored comedone (punctum) connecting it to the surface.
* **Cut Section:** Exudes a foul-smelling, cheese-like or paste-like, greyish-white material (composed of desquamated keratin).

---

### Histopathology (Microscopic Features)

Accurate diagnosis and differentiation between the subtypes rely heavily on the histologic evaluation of the cyst wall lining and the characteristics of the luminal contents.

#### 1. Epidermal Inclusion Cyst
* **Origin:** Infundibulum of the hair follicle.
* **Cyst Wall:** Lined by true stratified squamous epithelium that completely mimics the surface epidermis. 
* **Granular Layer:** A prominent **stratum granulosum** is unequivocally present.
* **Luminal Content:** Contains loosely arranged, flaky, lamellated layers of keratin.

#### 2. Pilar Cyst (Trichilemmal Cyst)
* **Origin:** Outer root sheath of the hair follicle (isthmus).
* **Location:** Over 90% occur on the scalp.
* **Cyst Wall:** Lined by squamous epithelium that undergoes abrupt keratinization.
* **Granular Layer:** **Lacks a stratum granulosum**.
* **Luminal Content:** Filled with solid, dense, homogeneous, non-laminated keratin (unlike the flaky keratin of the epidermal cyst).

> [!warning] Diagram Alert
> Microscopic comparison side-by-side highlighting an Epidermal inclusion cyst with a visible dark granular layer and flaky luminal keratin, versus a Pilar cyst showing abrupt cornification lacking a granular layer and filled with dense homogeneous keratin.

---

### Comparative Summary

| Feature | Epidermal inclusion cyst | Pilar cyst (Trichilemmal cyst) |
| :--- | :--- | :--- |
| **Anatomic Site** | Face, neck, upper trunk | Overwhelmingly the scalp |
| **Origin** | Infundibulum of hair follicle | Outer root sheath of hair follicle |
| **Stratum granulosum** | **Present** (prominent) | **Absent** |
| **Keratin type** | Flaky, laminated (layered) | Dense, homogeneous, amorphous |
| **Clinical punctum** | Often present | Usually absent |

> **💡 Easy-to-Remember Mnemonic:**
> To differentiate the histology of the two cysts:
> * **E**pidermal cyst = **E**very layer is present (including the granular layer).
> * **P**ilar cyst = **P**rominent on scalp, but **P**asses on the granular layer.

---

### Secondary Changes and Complications
* **Rupture:** The most frequent complication. If the cyst wall ruptures, the spillage of keratin into the adjacent dermis incites a brisk [[granulomatous inflammation]]. 
* **Histiocytic Response:** Microscopy of a ruptured cyst will show numerous foreign body giant cells and [[macrophages]] engulfing the keratin flakes.
* **Calcification:** Dystrophic calcification commonly occurs within the necrotic debris of older cysts.
* **Infection:** Susceptible to secondary bacterial infection, leading to a skin abscess or suppuration.
* **Malignant Transformation:** Extremely rare, but the epithelial lining can theoretically give rise to [[squamous cell carcinoma]] or [[basal cell carcinoma]].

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
