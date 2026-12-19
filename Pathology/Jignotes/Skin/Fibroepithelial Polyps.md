---
status: pending
tags: []
subject: Pathology
topic: Skin
up: 913
---

# Fibroepithelial Polyps

### Fibroepithelial Polyps (Skin)

**Fibroepithelial polyps** are the most common benign [[Vitamin A#Cutaneous Lesions|cutaneous lesions]] encountered in dermatopathology practice. They represent harmless, focal overgrowths of the skin and are generally considered completely benign. 

#### Terminology and Synonyms
These lesions are widely known by several interchangeable terms in clinical and pathological practice:
*   **[[Fibroepithelial Polyps|Skin tags]]**
*   **Acrochordons**
*   **Soft fibromas**

#### Clinical Features and Gross Morphology
These growths are easily recognizable on clinical examination and possess characteristic macroscopic features:
*   **Appearance:** They present as soft, bag-like tumours protruding from the skin surface.
*   **Size:** Generally very small, typically measuring only a few millimeters in size.
*   **Number:** They are frequently multiple.
*   **Common Locations:** They typically arise in areas of skin friction or folds, most commonly found on the **neck**, **trunk**, and **axillae**. 

#### Microscopic Features (Histopathology)
The histological architecture of a fibroepithelial polyp is simple and distinctive:
*   **Stroma:** The center of the polyp consists of a loosely-arranged **fibrovascular core** (composed of loose connective tissue and prominent, small blood vessels).
*   **Epithelial Covering:** The stromal core is covered by an overlying **hyperplastic epidermis** (which consists of stratified squamous epithelium). 

> [!warning] Diagram Alert
> Microscopic cross-section of a fibroepithelial polyp showing a central loose fibrovascular core protruding outward, completely surrounded by a layer of hyperplastic squamous epidermis

#### Summary Table: Pathology of Fibroepithelial Polyps

| Feature Category | Description |
| :--- | :--- |
| **Common Synonyms** | Acrochordons, skin tags, soft fibromas |
| **Gross Appearance** | Soft, bag-like, small (few mm) polyps |
| **Predominant Sites** | Neck, axillae, trunk |
| **Microscopic Core** | Loosely-arranged fibrovascular core |
| **Microscopic Surface** | Overlying hyperplastic epidermis |

#### Mnemonic for Recall
To remember the key features and locations of **Fibroepithelial polyps**, remember the word **TAN BAGS**:
*   **T** - **Trunk** location
*   **A** - **Axillae** location
*   **N** - **Neck** location
*   **B** - **Bag**-like tumour appearance
*   **A** - **Acrochordon** (synonym)
*   **G** - **Grossly** small (few mm)
*   **S** - **Soft** fibroma / **Skin tag**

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
