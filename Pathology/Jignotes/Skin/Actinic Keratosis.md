---
status: pending
tags: []
subject: Pathology
topic: Skin
up: 916
---

# Actinic Keratosis

Actinic keratosis, also referred to clinically as solar keratosis or senile keratosis, is a common pre-malignant lesion of the [[epidermis]]. It represents a localized, atypical proliferation of epidermal [[keratinocytes]] and is widely recognized as an early point on the biological continuum that can lead to invasive skin cancer. 

#### Etiology and Pathogenesis
The fundamental driver in the development of actinic keratosis is cumulative, chronic environmental insult to the skin. 
*   **Primary Trigger:** Prolonged exposure to sunlight is the most significant inciting factor.
*   **Molecular Mechanism:** The sun exposure leads to ultraviolet B radiation (UVB)-induced DNA damage within the epidermal cells. This damage initiates cellular atypia and uncontrolled proliferation.
*   **High-Risk Conditions:** Any condition that increases susceptibility to UV damage heightens the risk of developing these lesions. Notable examples include:
    *   [[Albinism]]: Lack of protective [[melanin]] pigment.
    *   [[Xeroderma pigmentosum]]: An inherited defect in nucleotide excision repair, drastically reducing the cell's ability to repair UV-induced DNA damage.

> [!warning] Diagram Alert
> flowchart showing the stepwise progression from chronic UVB exposure to actinic keratosis and its potential transformation into invasive squamous cell carcinoma

#### Clinical Presentation
Because it is driven by UV exposure, actinic keratosis is almost exclusively found on heavily sun-exposed anatomical sites. 

*   **Morphology:** It characteristically presents as a hyperkeratotic plaque. 
*   **Texture:** The lesions are notably *scaly* and often rough or "sandpaper-like" to the touch. 
*   **Common Locations:** 
    *   Face
    *   Neck
    *   Back

#### Clinical Significance and Complications
The primary clinical concern regarding actinic keratosis is its neoplastic potential. 
*   **Malignant Transformation:** It is a direct precursor lesion to [[squamous cell carcinoma]]. 
*   *Note:* While not every lesion will transform, the presence of multiple actinic keratoses strongly indicates severe, generalized sun damage and a high overall risk for developing skin malignancies. 

#### Summary of Actinic Keratosis

| Feature | Description |
| :--- | :--- |
| **Synonyms** | Solar keratosis, senile keratosis |
| **Lesion Type** | Pre-malignant lesion |
| **Primary Cause** | Prolonged sunlight exposure causing UVB-induced DNA damage |
| **Predisposing Factors** | Albinism, Xeroderma pigmentosum |
| **Macroscopic Appearance** | Scaly, hyperkeratotic plaque |
| **Typical Sites** | Face, neck, back |
| **Associated Malignancy** | Squamous cell carcinoma |

#### Mnemonic for Actinic Keratosis Features
Remember the acronym **SUN**:
*   **S**caly, hyperkeratotic plaques
*   **U**V radiation-induced (UVB DNA damage)
*   **N**eoplastic precursor (to Squamous Cell Carcinoma)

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
