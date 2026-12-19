---
status: pending
tags: []
subject: Dermatology
topic: Appendageal Tumors
up: 258
---

# Hidrocystoma

Hidrocystoma is a benign cystic appendageal tumor derived from the sweat glands. It is categorized into two main histologic variants: eccrine hidrocystoma and apocrine hidrocystoma. 

#### Clinical Presentation
*   **Morphology:** They characteristically present as solitary or multiple dome-shaped, blue-gray cystic nodules.
*   **Primary Locations:** Most commonly located on the head and neck, particularly the periorbital region (eyelids) and cheeks. They can also occasionally present on the [[vulva]].
*   **Triggers:** Lesions classically exhibit exercise-induced and hot weather-induced enlargement due to active sweat secretion into the cystic space. 

> [!warning] Diagram Alert
> Clinical photograph of a blue-gray, dome-shaped cystic nodule on the eyelid, demonstrating a classic hidrocystoma.

#### Syndromic Associations
*   **Schöpf-Schulz-Passarge syndrome:** A rare genodermatosis characterized by multiple eccrine hidrocystomas, typically localized to the eyelids, along with [[palmoplantar keratoderma]], hypodontia, and hypotrichosis.

#### Differential Diagnosis
A critical clinical mimic of the hidrocystoma is cystic basal cell carcinoma, as both can present with an identical macroscopic appearance.

| Feature | Hidrocystoma | Cystic basal cell carcinoma |
| :--- | :--- | :--- |
| **Morphology** | Dome-shaped, blue-gray cystic nodules | Dome-shaped, blue-gray cystic nodules |
| **Heat/Exercise Exacerbation** | Yes (transient enlargement) | No |
| **Malignant Potential** | Benign | Malignant (locally invasive) |
| **Associated Syndromes** | Schöpf-Schulz-Passarge syndrome | [[Nevoid basal cell carcinoma syndrome]] (Gorlin syndrome) |

#### Management and Treatment
Therapy is often pursued for cosmetic reasons or if the cysts become symptomatic/obstructive in the periorbital region.
*   **Medical Therapy:** 
    *   **Botulinum toxin A:** Can be applied topically or injected intralesionally. It is highly useful in suppressing exercise-induced and hot weather-induced enlargement by paralyzing the innervated sweat glands.
    *   **Systemic retinoids:** Oral isotretinoin has been used as a precursor to laser therapy.
*   **Surgical & Destructive Modalities:**
    *   Surgical excision of the cystic lesions.
    *   Laser ablation utilizing a carbon dioxide (CO2) laser.
    *   Vascular targeting with a pulsed dye laser (595-nm long-pulsed dye laser).

> **Mnemonic for Hidrocystoma Features:**
> **B-O-T-O-X** 
> **B**lue-gray cystic nodules
> **O**rbital/periorbital location is classic
> **T**emperature (hot weather) causes enlargement
> **O**bserve for Schöpf-Schulz-Passarge syndrome if multiple
> **X**-out sweating with Botulinum toxin A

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
