---
status: pending
tags: []
subject: Dermatology
topic: Melanocytic Nevi
up: 275
---

# Congenital Melanocytic Nevi

Congenital melanocytic nevi (CMN) represent a localized, benign proliferation of melanocytes that are present at birth or appear within the first few months of life. These lesions grow proportionately with the body and carry unique clinical characteristics, histopathology, and risks compared to acquired nevi.

#### Classification by Size
The classification of congenital melanocytic nevi is primarily based on their projected size in adulthood. Size is a critical determinant for predicting the risk of malignant transformation.

| Classification | Projected Adult Size | Characteristics |
| :--- | :--- | :--- |
| **Small CMN** | < 1.5 cm | Most common; low risk for malignant transformation. |
| **Intermediate CMN** | 1.5 cm to 20 cm | Moderate clinical monitoring required. |
| **Giant CMN** | > 20 cm | High risk for complications; often presents with satellite nevi; classically includes bathing trunk nevi. |

#### Clinical Features
*   **Onset:** Readily apparent at birth. 
*   **Morphology:** Begin as well-demarcated, hyperpigmented macules or plaques. 
*   **Surface Changes:** As the child ages, the surface often becomes verrucous, coarse, elevated, and nodular.
*   **Hair Growth:** Profuse hair growth ([[hypertrichosis]]) is very common within the lesion.
*   **Distribution:** Can occur anywhere on the body. Giant lesions covering large anatomical regions are often termed bathing trunk nevi or garment nevi.
*   **Satellitosis:** Giant lesions are frequently accompanied by numerous smaller, scattered satellite nevi.

> [!warning] Diagram Alert
> visual algorithm for the classification and clinical progression of congenital melanocytic nevi from birth to adulthood

#### Histopathology
*   Characterized by the presence of nevus cells that extend much deeper than acquired nevi.
*   Nevus cells penetrate deeply into the lower dermis, subcutaneous fat, and sometimes underlying fascia or muscle.
*   The cells often track along neurovascular bundles, hair follicles, and sebaceous glands.

#### Complications and Risks
The management of CMN heavily depends on evaluating the risk of potentially fatal complications.

*   **[[Malignant Melanoma]]:** 
    *   Giant CMN carry a significantly elevated risk of malignant transformation.
    *   Approximately 40% of malignant melanoma cases seen in children occur within large congenital melanocytic nevi.
    *   The risk is greatest for axially located lesions and those > 40 cm in size.
    *   Notably, 94% of giant CMN that undergo malignant transformation have associated satellite nevi.
    *   *Pathology Note:* Unlike acquired nevi, melanomas in giant CMN usually arise deep within the dermis or subjacent tissues rather than at the dermoepidermal junction.
*   **Neurocutaneous Melanocytosis:**
    *   This is the proliferation of melanocytes in the central nervous system (CNS), specifically the leptomeninges.
    *   Risk is highest for large axial lesions (e.g., over the vertebral column) accompanied by multiple satellite nevi.
    *   Almost half of patients with symptomatic neurocutaneous melanocytosis will develop fatal leptomeningeal melanoma.
*   **[[Neural Tube defects|Spina Bifida]] and Meningeal Involvement:** Occurs primarily when the nevus is located directly over the vertebral column.

> **Mnemonic for Giant CMN Complications:**
> **M & M**
> **M**elanoma (Deep dermal origin)
> **M**eningeal involvement (neurocutaneous melanocytosis and spina bifida)

#### Investigations
*   **[[Magnetic Resonance Imaging#Magnetic Resonance Imaging|Magnetic resonance imaging]] (MRI):** Indicated for patients with large axial nevi or multiple satellite nevi to screen for asymptomatic neurocutaneous melanocytosis and underlying CNS anomalies.
*   **Incisional Biopsy:** Mandatory if any deep nodule, rapid growth, or surface change suggests malignant transformation.

#### Treatment and Management
Treatment decisions must be highly individualized, balancing the risk of malignancy against the functional and cosmetic morbidity of extensive surgery.

**1. Surgical Excision:**
*   **Serial Excision:** The treatment of choice when feasible.
*   **Reconstructive Techniques:** Large defects often require tissue expansion, skin grafts, flap closure, or the use of cultured autologous skin substitutes.
*   *Caveat:* Because nevus cells extend deeply, surgical removal of the upper portions reduces but *does not completely eliminate* the risk of melanoma. Furthermore, for patients with neurocutaneous melanocytosis, the risk of CNS melanoma remains high regardless of cutaneous surgery.

**2. Non-Surgical and Destructive Modalities:**
*   Include dermabrasion, curettage, and laser ablation (e.g., Carbon dioxide (CO2) laser, Q-switched Nd:YAG, ruby, or alexandrite lasers).
*   *Pros:* Can improve cosmetic appearance and eliminate some superficial nevus cells.
*   *Cons:* These methods alter the skin surface, which can obscure the clinical detection of deep-seated malignant melanoma later in life. Malignant transformation has been reported up to 20 years post-dermabrasion.

**3. Conservative Management:**
*   Lesions involving functionally critical areas (like the eye or vital neurovascular structures) may not be amenable to excision.
*   **Lifelong Surveillance:** Requires periodic cutaneous examinations and general medical evaluations to monitor for any nodular growth or neurological symptoms.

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
