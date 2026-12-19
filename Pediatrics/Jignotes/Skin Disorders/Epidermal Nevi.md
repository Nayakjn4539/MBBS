---
status: pending
tags: []
subject: Pediatrics
topic: Skin Disorders
up: 509
---

# Epidermal Nevi

Epidermal nevi are a type of developmental skin disorder characterized by the circumscribed hyperplasia of epidermal structures or dermal structures. These lesions typically present at birth or shortly thereafter. 

#### **Clinical Presentation**
*   **Classic Appearance**: They classically manifest as multiple brown papules that are arranged linearly. 
*   **Distribution**: The linear arrangement of the lesions characteristically follows the lines of Blaschko.

> [!warning] Diagram Alert
> Illustration showing the clinical appearance of a linear epidermal nevus following the lines of Blaschko on a patient's limb or trunk

#### **Variants of Epidermal Nevi**
Several distinct variants of epidermal nevi are recognized based on their morphology and the specific skin appendages involved:
*   Verrucous epidermal nevus 
*   Inflammatory linear verrucous epidermal nevus (ILVEN)
*   Nevus comedonicus
*   Nevus sebaceous (Sebaceous naevus)

*Mnemonic to remember the variants of Epidermal Nevi:* **VINS**
*   **V**errucous epidermal nevus
*   **I**nflammatory linear verrucous epidermal nevus (ILVEN)
*   **N**evus comedonicus
*   **S**ebaceous nevus

#### **Focus: Nevus Sebaceous**
Nevus sebaceous is a specific variant derived from adnexial structures, especially the apocrine glands and [[sebaceous glands]].
*   **Site of Predilection**: Typically found on the scalp, but can also occur on the face or neck.
*   **Evolution**:
    *   *At Birth/Infancy*: The changes are often subtle. It usually presents as a flat, round, oval, or linear patch of [[Alopecia Areata|alopecia]] (hairless area). The affected skin patch displays a different color from the surrounding skin, commonly appearing slightly pink, yellow, or orange. 
    *   *Adolescence*: Under hormonal influence, the lesion becomes slightly raised and warty.
*   **Complications**: There is a very small risk of the lesion developing into benign or [[Tumors of Nasal Cavity#Malignant Tumors|malignant tumors]] later in life. 

#### **Syndromic Associations**
*   **[[Proteus syndrome]]**: Epidermal nevi can be a prominent cutaneous manifestation of Proteus syndrome, a complex disorder characterized by asymmetrical, sometimes massive overgrowth of body parts, along with other vascular and lymphatic malformations.

#### **Management and Treatment**
*   **General Epidermal Nevi**: Medical and procedural management includes the application of topical retinoic acid and the use of dermabrasion to flatten the lesions and improve cosmetic appearance.
*   **Nevus Sebaceous**: Because of the inherent, albeit small, risk of developing malignant tumors in adulthood, the definitive treatment is surgical excision, which is usually performed in late childhood or adolescence.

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
