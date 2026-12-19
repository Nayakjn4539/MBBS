---
status: pending
tags: []
subject: Dermatology
topic: Appendageal Tumors
up: 259
---

# Poroma

A poroma is a benign adnexal tumor originating from the intraepidermal portion of the terminal sweat duct, known as the acrosyringium. It belongs to a broader group of tumors called acrospiromas (tumors of the sweat duct). 

#### Clinical Features
*   **Location:** Classically occurs on the hair-free parts of the foot (soles), but can occur on any skin surface. 
*   **Presentation:** Appears as a solitary, flesh-colored to pink/red papule or nodule. Due to its highly vascular stroma, it can easily be mistaken for a vascular lesion. 
*   **Pigmentation:** While often flesh-colored, pigmented variants exist because melanocytes can be dispersed throughout the tumor.
*   **Associations:** May develop in the setting of hidrotic ectodermal dysplasia, profound immunosuppression, chemotherapy, or occasionally within a nevus sebaceus.

#### Histopathologic Variants (The Acrospiroma Family)
Depending on the specific level of the skin and morphological growth pattern, this tumor spectrum is classified into the following entities:

| Variant | Location / Key Histologic Feature |
| :--- | :--- |
| **Eccrine poroma** | The classic type. Tumor extends from the lower epidermis into the dermis. |
| **Hidroacanthoma simplex** | Strictly intraepidermal eccrine poroma. Resembles a clonal [[seborrheic keratosis]] but features focal duct differentiation. |
| **Dermal duct tumor** | Manifests as small dermal islands of tumor cells with ductal differentiation without epidermal connection. |
| **Nodular hidradenoma / [[Adnexal Tumours\|Clear cell hidradenoma]]** | Deeper, larger nodular variants frequently affecting the head and neck. Characterized by areas of eosinophilic hyalinized stroma, clear cells, and cystic degeneration. |

#### Histopathology
*   **Architecture:** Composed of solid masses and broad columns extending downward from the normal epidermis. 
*   **Cytology:** Uniform, cuboidal [[Simple diffusion|epithelial cells]] with ample cytoplasm. A key diagnostic clue is that the tumor cells are *smaller* than the keratinocytes of the contiguous normal epidermis. 
*   **Differentiation:** Focal ductal differentiation is present. Clear cell and cystic degeneration may be observed.
*   **Stroma:** The surrounding dermal stroma is characteristically highly vascularized and contains telangiectatic vessels. 

> [!warning] Diagram Alert
> Histopathological features of poroma showing columns of small cuboidal epithelial cells extending from the epidermis into the dermis surrounded by a highly vascular stroma

#### Immunohistochemistry
Staining patterns help confirm the origin from the sweat duct ridge and acrosyringium:
*   **K5/14**: Positive in all tumor cells (except the entrapped ducts).
*   **K1/10**: Focally positive.
*   **K77**: Uniformly negative.

#### Differential Diagnosis
Because of its varying appearance and vascularity, a poroma must be differentiated clinically and histologically from several other benign and malignant conditions:
*   **Pyogenic granuloma** (due to prominent vascularity and frequent acral location)
*   **Amelanotic melanoma** and **[[Melanoma]]**
*   **[[Kaposi sarcoma]]**
*   **[[Basal cell carcinoma]]**
*   **Seborrheic keratosis**
*   **Clear cell acanthoma** (also frequently on the lower extremities, but contains glycogen-rich cells that are periodic acid–Schiff positive)

#### Management and Prognosis
*   **Treatment:** Simple complete excision is recommended.
*   **Recurrence:** They are benign but tend to recur frequently if excision is inadequate.
*   **Malignant Degeneration:** Can undergo malignant transformation into a **porocarcinoma** (also known as eccrine porocarcinoma). 
    *   **Porocarcinoma** features a high local recurrence rate (approaching 20%), regional lymph node metastasis (20%), and distant metastasis (10%). 
    *   Treatment for porocarcinoma often involves wide local excision or **[[Mohs micrographic surgery]]**, especially on the face, to ensure complete clearance of tumor islands and stroma.

***

**Mnemonic to Remember Poroma:**
**POROMA**
*   **P**lantar surfaces (hair-free foot) are classic locations.
*   **O**riginates from the acrosyringium.
*   **R**ecurs if incompletely excised.
*   **O**ften confused with pyogenic granuloma.
*   **M**alignant transformation to porocarcinoma is possible.
*   **A**crospiroma variant.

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
