---
status: pending
tags: []
subject: Dermatology
topic: Pigmentary Disorders
up: 217
---

# Vitiligo

### Etiology and Pathogenesis
Vitiligo is a common, acquired, idiopathic discoloration of the skin. It is an autoimmune disease with a familial predisposition that results in the progressive destruction of melanocytes. 

### Clinical Features
*   **Primary Lesion**: The hallmark of the disease is the presence of true, completely depigmented macules or patches that are 1 cm or greater in diameter. 
*   **Color and Texture**: These macules are ivory, milky white, or chalky white in color and sit entirely flush with the surrounding skin surface. 
*   **Borders**: The margins of the lesions are sharply demarcated and frequently scalloped.
*   **Trichrome Sign**: A lesion may be surrounded by a ring of tan or intermediate color, which is in turn surrounded by normal colored skin, creating a three-toned appearance.
*   **[[Vitiligo|Leukotrichia]]**: The hair overlying the affected patch may lose its pigment and turn white. The presence of leukotrichia in older lesions is a clinical indicator of a bad prognosis for repigmentation.
*   **[[Psoriasis|Koebner's phenomenon]] (Isomorphic response)**: True Koebner's phenomenon frequently occurs during the active, spreading phase of the disease, where new lesions develop at sites of skin trauma.

> [!warning] Diagram Alert
> illustration showing the trichrome sign in vitiligo with three distinct color zones: central milky white depigmentation, intermediate tan ring, and the normal outer skin

### Sites of Predilection
Depigmentation can occur anywhere on the body, but it has a strong tendency to favor pressure points. 

### Classification and Patterns
Vitiligo is broadly classified into non-segmental and segmental patterns based on its clinical distribution. 

**Table 1: Variants of Non-Segmental Vitiligo**

| Variant | Clinical Description |
| :--- | :--- |
| **Vitiligo vulgaris** | The most common type; presents with bilateral and symmetrical involvement. |
| **Vitiligo universalis** | Severe, widespread disease where greater than 80% to 90% of the total body surface area is involved. |
| **Acrofacial vitiligo** | Depigmentation primarily affects the face, head, and distal extremities, such as the tips of the hands and feet. |
| **Mucosal vitiligo** | Exclusive affliction of the mucous membranes, or occurring as a component of the vulgaris type. |
| **Focal vitiligo** | Small, isolated, and unclassified depigmented lesions. |

**Table 2: Segmental Vitiligo**

| Variant | Clinical Description |
| :--- | :--- |
| **[[Vitiligo\|Segmental vitiligo]]** | Also known as zosteriform vitiligo; macules are distributed unilaterally along a specific dermatome or a line of body cleavage. |

### Systemic Associations
Vitiligo is occasionally associated with other systemic autoimmune disorders. Proper screening for these co-morbidities is recommended during clinical evaluation. 

*Mnemonic to remember vitiligo associations:* **DATA**
*   **D** – **[[Diabetes mellitus]]**
*   **A** – **[[Alopecia areata]]**
*   **T** – **Thyroid diseases** (e.g., **[[Physiology/Jignotes/Thyroid Gland/Hypothyroidism]]**)
*   **A** – **[[Definition and Classification of Anemia|Anemia]]** (specifically, **[[pernicious anemia]]**)

### Differential Diagnosis
The primary mimic of this condition is **chemical leukoderma**. 
*   **Chemical leukoderma**: Depigmentation mimics idiopathic vitiligo but is concentrated in areas of repeated physical contact with specific chemicals.
*   Common chemical culprits include phenolic antiseptic detergents, monobenzyl ether of hydroquinone (found in rubber garments or footwear), and paratertiary butylphenol (found in adhesives like bindis). 
*   Radiation therapy and the topical application of **imiquimod** for genital warts can also induce cutaneous depigmentation closely resembling vitiligo.
*   Other conditions featuring partial pigment loss (hypopigmentation) rather than true depigmentation must be differentiated, such as **[[pityriasis versicolor]]** and **[[leprosy]]**.

### Investigations
*   **[[Wood's lamp examination]]**: This outpatient procedure utilizes long-wave ultraviolet radiation to distinguish total depigmentation from normal skin. Under the **Wood's lamp**, vitiligo lesions display a highly characteristic milky white fluorescence.

### Treatment and Management
Treatment strategies depend heavily on the extent of the body surface area (BSA) involved and the clinical activity of the disease. 

**Localized Disease (<30% BSA)**
*   **Topical corticosteroids**: Typically used as first-line therapy for newly developing lesions.
*   **Topical [[tacrolimus]]**: A 0.1% ointment formulation of this **calcineurin inhibitor** is highly effective for localized adult patches.
*   **Topical PUVA**: Utilized primarily for older, stable localized lesions.

**Extensive Disease (>30% BSA)**
*   **Narrowband UV-B phototherapy**: Utilizes a 311 nm wavelength and is considered a primary treatment modality for generalized repigmentation.
*   **Systemic PUVA**: Psoralen combined with UVA radiation is another phototherapy option for extensive patches.
*   **Systemic corticosteroids**: May be combined with phototherapy if the disease is rapidly progressing to halt melanocyte destruction.
*   **[[Azathioprine]]**: An oral immunosuppressant utilized in severe, generalized cases.

**Alternative and Surgical Modalities**
*   **Surgical grafting**: Normal-hair follicle autografts are successfully utilized for the surgical treatment of stable **segmental vitiligo**.
*   **Cosmetic camouflage**: Topically applied agents like **dihydroxyacetone** help improve cosmetic appearance and quality of life by camouflaging the depigmented lesions.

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
