---
status: pending
tags: []
subject: Dermatology
topic: Cysts
up: 274
---
# Milia

### Classification and Pathogenesis
Milia are small, benign epidermoid cysts that can be classified into two primary categories based on their origin and clinical behavior:

*   **Primary milia**: Derived from the infundibulum of the vellus hair. These lesions are fixed and persistent.
*   **Secondary milia**: Derived from eccrine ducts or hair follicles attempting to reepithelialize eroded [[epidermis]]. These commonly appear spontaneously during the healing process of subepidermal bullae (blistering). Unlike the primary variant, secondary milia are often transient and may spontaneously disappear over time.

> [!warning] Diagram Alert
> Cross-section of skin showing primary milia deriving from the infundibulum of the vellus hair versus secondary milia deriving from eccrine ducts or damaged hair follicles

### Clinical Features
*   **Morphology**: Present as pinhead-sized, white, hard papules.
*   **Distribution**: Most frequently located on the upper cheeks and the face. 
*   **Variants**: Can present in unique clinical patterns such as **milia en plaque** (clustered within an erythematous plaque) or **eruptive milia** (sudden onset of numerous lesions).
*   **Associations**: Patients with cutaneous T-cell lymphoma who exhibit prominent follicular mucinosis may also present with numerous milia.

### Associated Genodermatoses
Multiple milia are frequently reported in a variety of genodermatoses. 

*Mnemonic to remember associated syndromes:* **C**ats **N**ever **B**ite **B**rooke's **L**ittle **R**ed **P**aws **A**gain.
*   **C**ats: Congenital ectodermal defect & Congenital absence of dermal ridges (with syndactyly and facial milia)
*   **N**ever: [[Naegeli-Franceschetti-Jadassohn syndrome]] (also known as reticular pigmented genodermatosis with milia)
*   **B**ite: Bazex syndrome & Basal cell nevus syndrome (also known as Gorlin syndrome)
*   **B**rooke's: Brooke-Spiegler syndrome
*   **L**ittle: Loey-Pictz syndrome
*   **R**ed: Rombo syndrome
*   **P**aws: Pachyonychia congenita type 2
*   **A**gain: Atrichia with papular lesions

### Differential Diagnosis
Clinically, milia must be distinguished from several other facial or papular dermatoses. 

| Condition | Key Distinguishing Features |
| :--- | :--- |
| **Milialike idiopathic calcinosis cutis** | Hard, calcium deposits in the skin; may require biopsy or imaging for definitive differentiation. |
| **Miliary osteomas** | Small areas of bone formation within the skin; extremely firm on palpation. |
| **Syringomas** | Skin-colored or yellowish papules (sweat gland tumors), often periocular, possessing distinct "milialike structures". |
| **Trichoepitheliomas** | Benign appendageal tumors; often larger, skin-colored, and commonly familial. |
| **Comedonal acne** | Features open/closed comedones (blackheads/whiteheads); associated with excess sebum and keratin plug, easily extracted compared to fixed cysts. |
| **Flat warts** | Flat-topped, skin-colored to pink papules caused by [[Human Papilloma Virus\|human papillomavirus]]. |
| **[[High Density Lipoprotein\|Xanthelasma]]** | Yellowish plaques usually on the medial eyelids, associated with [[hyperlipidemia]]. |

### Treatment and Management
Treatment is largely cosmetic, as the lesions are benign. Interventions vary based on the extent and type of the disease.

*   **Physical Extraction**: The standard treatment for individual lesions involves incision and expression of the cystic contents. This is performed using a beveled cutting-tipped hypodermic needle, an 11 blade, or a comedo extractor. No anesthesia is needed for this simple procedure.
*   **Topical Therapy**: Topical tretinoin can produce a rapid and successful response for cases of eruptive milia and milia en plaque.
*   **Systemic Therapy**: Oral [[minocycline]] has been successfully used to treat generalized facial forms and milia en plaque.
*   **Laser Ablation**: Erbium:YAG laser ablation is a safe and effective therapeutic option, particularly for periocular milia en plaque.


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
