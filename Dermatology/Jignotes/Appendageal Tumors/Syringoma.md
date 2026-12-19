---
status: pending
tags: []
subject: Dermatology
topic: Appendageal Tumors
up: 257
---

# Syringoma

Syringoma represents a common, benign adnexal neoplasm that differentiates toward the [[Sweat#Eccrine Sweat Glands|eccrine sweat glands]]. They typically develop slowly, persist indefinitely, and remain asymptomatic. 

#### Clinical Features
The classic presentation of a syringoma includes the following characteristics:
*   **Morphology:** Multiple, skin-colored to yellowish, flat-topped, angulated papules.
*   **Location:** Predominantly found on the upper eyelids and lower eyelids. 
*   **Associated lesions:** They are frequently associated with [[milia]]. 

#### Clinical Variants
While the periorbital presentation is most classic, several atypical variants exist:
1.  **Eruptive syringomas:** Appear suddenly as numerous lesions in young persons. They characteristically erupt on the neck, chest, axillae, upper arms, and periumbilically. Some evidence suggests they may represent a proliferative process of inflamed normal eccrine glands, analogous to a traumatic neuroma. For instance, numerous lesions have been noted to appear after waxing in the pubic areas. 
2.  **Localized Variants:** Can be limited to the scalp (often associated with [[Alopecia Areata|alopecia]]), the [[vulva]] or penis, or the distal extremities.
3.  **Distribution Variants:** Can manifest in a unilateral linear or nevoid distribution.
4.  **Morphological Variants:** Lichen planus-like, milia-like, and plaque-type. A plaque-type syringoma can clinically mimic [[microcystic adnexal carcinoma]]. In some instances, syringomas may calcify, mimicking subepidermal calcified nodules.

#### Associated Syndromes and Conditions
*   **[[Down syndrome]]:** Syringomas occur in 18% of adults with Down syndrome, particularly in females. This is approximately 30 times the frequency observed in the general population.
*   **Familial syringoma:** Familial cases have been reported, occasionally with a unique association with [[steatocystoma multiplex]].

#### Histopathology
The microscopic appearance of a syringoma is highly distinctive and a favorite for board examinations.
*   **Core Features:** The tumor is characterized by dilated cystic spaces lined by two layers of cuboidal cells and epithelial strands of similar cells.
*   **Classic Pattern:** Some of the cysts possess small, comma-like tails, producing a distinctive picture that resembles tadpoles or the pattern of a paisley tie.
*   **Stroma:** The epithelial islands are embedded in a dense fibrous stroma.
*   **Clear Cell Variant:** In the clear cell syringoma variant, cells contain abundant clear cytoplasm resulting from accumulated [[glycogen]].
*   **Immunohistochemistry:** The inner cell layer stains positive for keratins 5, 6, 14, 16, 19, and 77, while the outer cell layer stains positive for K5 and K14. This staining pattern is identical to the intraglandular eccrine duct.

> [!warning] Diagram Alert
> illustration of the characteristic tadpole or paisley tie appearance of epithelial islands embedded in a dense fibrous stroma

#### Differential Diagnosis
A key challenge for dermatopathologists is differentiating the "paisley tie" epithelial islands in a sclerotic stroma from malignant entities.

| Benign Entities | Malignant Entities (Must Exclude Histologically) |
| :--- | :--- |
| Eccrine hidrocystoma | Microcystic adnexal carcinoma (sclerosing sweat duct carcinoma) |
| Desmoplastic trichoepithelioma | Morpheaform basal cell carcinoma | 
| [[Trichoepithelioma]] | |

*Mnemonic to remember Syringoma features:*
**"DOWN to the Paisley Tie"**
*   **D**own syndrome association
*   **O**rbit (Eyelids are the most common site)
*   **W**omen (More common in females, especially in Down syndrome)
*   **N**eck/Chest (Common sites for eruptive variant)
*   **Paisley Tie** / Tadpole histology 

#### Management
Because syringomas are benign and usually asymptomatic, treatment is strictly for cosmetic purposes. As the lesions are embedded in the dermis, complete removal without scarring can be challenging.
*   **Surgical Options:** Excision.
*   **Destructive Modalities:** Ablative 10,600-nm carbon dioxide laser (often using a multiple-drilling method).
*   **Other:** Electrocautery.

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
