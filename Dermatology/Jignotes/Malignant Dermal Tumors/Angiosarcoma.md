---
status: pending
tags: []
subject: Dermatology
topic: Malignant Dermal Tumors
up: 292
---

# Angiosarcoma

Angiosarcoma is an aggressive, high-grade malignant dermal tumor originating from vascular endothelial cells. It is notorious for its rapid growth, high recurrence rate, and tendency for early metastasis. 

#### Clinical Settings and Etiology
Angiosarcoma can present in several distinct clinical scenarios:
*   **Head and Neck of the Elderly:** The most common presentation, frequently arising on the face or scalp of elderly individuals. Lesions are notoriously multicentric. 
*   **Post-Radiation:** Can develop at the site of prior [[radiation therapy]] (e.g., following treatment for [[breast carcinoma]]).
*   **Chronic Lymphedema ([[Angiosarcoma|Stewart-Treves syndrome]]):** Arises in areas of long-standing [[lymphedema]], such as in an extremity following a radical mastectomy and lymph node dissection.
*   **Miscellaneous:** Rare subsets exist, including tumors capable of producing granulocyte colony-stimulating factor, which presents with a prominent peripheral leukocytosis.

> [!warning] Diagram Alert
> Clinical photograph showing an ill-defined, spreading violaceous to erythematous plaque or nodule on the scalp of an elderly patient

#### Clinical Features
*   Presents as rapidly growing, violaceous, erythematous, or bruise-like macules, plaques, or nodules. 
*   Highly prone to **multicentricity**, making clinical margins incredibly difficult to define.
*   Early [[metastasis]] is a hallmark of the disease. 
*   **Prognosis:** Extremely poor. Because of rapid growth, early hematogenous spread, and multicentricity on the face/scalp, death occurs in most patients within 2 years of diagnosis. 

#### Histopathology
The microscopic diagnosis of angiosarcoma requires a high index of suspicion as it can mimic benign processes or other malignancies. 
*   **Growth Pattern:** Often displays a subtle infiltrative pattern in the dermis, producing the appearance of "cracks" or slit-like spaces between collagen bundles. 
*   **Cytology:** These crack-like spaces are lined by hyperchromatic nuclei. 
*   **Variants:** In more advanced or higher-grade areas, the tumor may form solid sheets of atypical epithelioid cells. 
*   *Differential Diagnosis:* May mimic intravascular papillary endothelial hyperplasia (Masson's tumor) or endovascular papillary angioendothelioma (Dabska tumor). 

> [!warning] Diagram Alert
> Histopathology of Angiosarcoma showing subtle slit-like crack spaces dissecting between dermal collagen bundles, lined by atypical hyperchromatic endothelial cells

#### Immunohistochemistry
Immunoperoxidase staining is critical to confirm the endothelial lineage of the malignant cells. 

| **Target Marker** | **Utility in Angiosarcoma** |
| :--- | :--- |
| **CD31** | Highly sensitive and specific endothelial marker. |
| **CD34** | General endothelial marker, strongly positive. |
| **Ulex europeus lectin** | Positive; binds to endothelial cell surface glycoproteins. |
| **Podoplanin (D2-40)** | Positive; typically identifies lymphatic endothelium and is positive in most malignant vascular tumors. |

*Mnemonic to remember the immunohistochemical markers for Angiosarcoma:* **"CUP"**
*   **C**D31 & CD34
*   **U**lex europeus lectin
*   **P**odoplanin (D2-40)

#### Treatment and Management
Management is challenging due to the poorly defined clinical margins and aggressive biology. 

*   **Localized/Early Disease:** 
    *   **Surgical excision:** Complete surgical removal is the primary goal but is often difficult due to subclinical extension. 
    *   **[[Breast - Radiotherapy|Radiotherapy]]:** Moderate-dose, very-wide-field radiation is highly recommended as an adjuvant therapy following surgery to achieve local control. 
*   **Extensive/High-Grade/Metastatic Disease (Palliative):**
    *   **[[Paclitaxel]]:** Currently utilized as a first-line palliative [[Rosacea#Systemic Therapy|systemic therapy]], demonstrating an objective response rate of 56%. 
    *   **[[Doxorubicin]] and Ifosfamide:** A combination [[Chemotherapy of Multi-bacillary Leprosy|chemotherapy]] regimen that produces a modest response rate.
    *   **[[Sirolimus]] and [[Interferons|Interferon]] (IFN):** Both of these agents have shown significant promise, specifically for scalp and facial angiosarcomas. 
    *   **IFN alfa-2a and Isotretinoin:** This specific combination has been reported to yield a dramatic response in some severe, recurrent cases (e.g., recurrent angiosarcoma of the face and scalp in elderly patients).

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
