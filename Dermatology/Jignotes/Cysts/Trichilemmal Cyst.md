---
status: pending
tags: []
subject: Dermatology
topic: Cysts
up: 270
---

# Trichilemmal Cyst

### Trichilemmal Cyst (Pilar Cyst)

#### Pathogenesis and Origin
*   A keratinous cyst that originates from the outer root sheath of the hair follicle.
*   It is less common than the epidermoid cyst.
*   There is a familial predisposition; the condition may be inherited and frequently presents as multiple lesions.

#### Clinical Features
*   **Location:** The vast majority of lesions occur on the scalp. They may also appear on the scrotum.
*   **Morphology:** Presents as a smooth-walled, dome-shaped subcutaneous nodule. 
*   **Palpation:** It is generally mobile and not as firm as an epidermoid cyst.

> [!warning] Diagram Alert
> macroscopic appearance of a smooth-dome shaped nodule on the scalp representing a pilar cyst

#### Histopathology
*   The cyst is lined by stratified squamous epithelium.
*   **Trichilemmal keratinization:** As the lining cells approach the cyst cavity, they progressively increase in size and undergo abrupt keratinization.
*   **Hallmark Feature:** The cyst lacks a granular cell layer.
*   **Cyst Contents:** The internal material is homogeneous and has a high tendency to undergo calcification; rarely, ossification may also be observed.
*   **Hybrid cysts:** Occasionally, cysts may exhibit overlapping features of both a pilar cyst and an epidermoid cyst.

#### Complications
*   **Secondary Infection:** The cyst can become infected.
*   **Rupture:** Spillage of cyst contents into the surrounding dermis provokes a marked foreign body reaction and [[inflammation]].
*   **Calcification:** Dystrophic calcification of the contents is highly characteristic.

#### Variants: Proliferating Trichilemmal Cyst 
Also known as a proliferating pilar tumor, this represents a spectrum ranging from localized epithelial proliferation within a standard cyst to a potentially aggressive neoplasm.
*   **Demographics:** Occurs approximately five times more frequently in women, with a mean onset age of 65 years.
*   **Clinical Presentation:** Manifests as a large, gradually enlarging, exophytic neoplasm (can grow up to 25 cm) typically localized to the scalp and the back of the neck. They may undergo ulceration.
*   **Malignant Transformation:** A true malignant proliferating pilar tumor is an entity that behaves like a [[squamous cell carcinoma]] (SCC). 
    *   *Histological signs of malignancy:* Increased cellularity, pronounced atypia, frequent mitoses, and deep invasion into the surrounding stroma.
    *   *Clinical red flags for aggressive behavior:* Tumors located off the scalp, exhibiting recent rapid growth, larger than 5 cm in diameter, or showing an infiltrative growth pattern.

#### Differential Diagnosis
*   **Epidermoid Cyst:** Typically found on the face, upper back, and retro-auricular regions, lacks trichilemmal keratinization, possesses a distinct granular layer, and expresses a central punctum yielding cheesy material.
*   **[[Adnexal Tumours|Cylindroma]]:** A benign appendageal tumor of the scalp that can clinically mimic a pilar cyst but is easily differentiated by its firm, rubbery consistency and distinct histological "jigsaw puzzle" appearance.

| Feature | Trichilemmal Cyst | Epidermoid Cyst |
| :--- | :--- | :--- |
| **Origin** | Outer root sheath | Infundibular portion of follicle |
| **Most Common Site(s)** | Scalp, scrotum | Face, neck, upper trunk |
| **Granular Layer** | Absent | Present |
| **Keratinization** | Abrupt (trichilemmal keratinization) | Gradual |
| **Surgical Removal** | Enucleates easily | Capsule can be delicate/adherent |

#### Management and Treatment
*   **Standard Cysts:** Surgical excision is the definitive treatment. 
    *   Because pilar cysts have a tough, firm wall, they are much more easily enucleated (popped out whole) compared to epidermoid cysts.
    *   Due to easy enucleation, a more limited surgical incision is typically required to remove the lesion successfully.
*   **Proliferating Trichilemmal Cyst:** The vast majority are successfully cured by complete local surgical excision.

***
**Mnemonic for Trichilemmal (Pilar) Cyst:**
Think **PILAR**
**P**roliferating variant exists (mostly in older women)
**I**nherited tendency (often presents as multiple cysts)
**L**acks a granular cell layer
**A**rea is almost always the scalp
**R**oot sheath origin (outer root sheath)
***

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
