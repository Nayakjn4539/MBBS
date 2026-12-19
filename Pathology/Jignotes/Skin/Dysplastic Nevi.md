---
status: pending
tags: []
subject: Pathology
topic: Skin
up: 909
---


*Please note: The specific entity Dysplastic Nevi is not directly detailed within the provided sources. The information regarding its specific pathogenesis and histologic criteria is drawn from outside medical knowledge, which you should independently verify. However, the comparative foundational concepts regarding Benign Mole (naevi) and [[Malignant Melanoma]] are directly supported by the provided sources.*

# Dysplastic Nevi (Atypical Moles)

### Overview and Definition
A Dysplastic Nevus is an atypical, acquired melanocytic neoplasm that shares some clinical and histologic features with Malignant Melanoma but is generally a benign lesion. They are considered potential precursors to melanoma and act as markers for an increased risk of developing melanoma, especially in patients with a strong family history. 

> [!warning] Diagram Alert
> flowchart showing the stepwise progression from normal melanocytes to benign nevus to dysplastic nevus and ultimately to malignant melanoma

### Clinical Presentation
Clinically, a Dysplastic Nevus often presents as a flat or slightly elevated macule or papule that mimics early melanoma. Unlike typical benign naevi, they may:
1.  Be larger than most acquired nevi (often >5 mm or 6 mm in diameter).
2.  Display **variegated pigmentation** (mixture of tan, brown, pink, or black).
3.  Have **irregular borders** that fade into the surrounding skin.
4.  Appear on both sun-exposed areas (like the back) and non-sun-exposed areas (like the buttocks or scalp).

#### The ABCDE Criteria for Pigmented Lesions
To clinically evaluate a pigmented lesion and differentiate benign, dysplastic, and malignant potential, the **ABCDE** rule is classically applied:
*   **A - Asymmetry:** One half of the lesion does not match the other.
*   **B - Border irregularity:** Ragged, notched, or blurred edges.
*   **C - Colour change/variation:** Non-uniform pigmentation (shades of brown, black, red, or blue).
*   **D - Diameter:** Greater than 6 mm (size of a pencil eraser).
*   **E - Elevated margins / Evolution:** Changes over time or elevated surfaces.
*(Note: Dysplastic Nevi may show mild to moderate ABCDE changes without being fully malignant).*

### Pathogenesis and Genetics (Outside Source)
*   **Sporadic vs. Familial:** Can occur sporadically or as part of Dysplastic Nevus Syndrome (also known as Familial Atypical Multiple Mole Melanoma Syndrome or FAMMM).
*   **Gene Mutations:** Frequently associated with activating mutations in NRAS or BRAF genes, as well as loss-of-function mutations in CDKN2A (p16), which normally acts as a tumor suppressor. 

### Morphologic Features
Accurate diagnosis heavily relies on histopathology to distinguish a Dysplastic Nevus from a Benign Mole and Malignant Melanoma.

**1. Architectural Atypia:**
*   **Lentiginous hyperplasia:** Melanocytes replace the normal basal layer cells, often proliferating in a single-file linear pattern along the dermoepidermal junction.
*   **Bridging:** The nests of melanocytes within adjacent rete ridges fuse or "bridge" together.
*   **Dermal fibroplasia:** Concentric, linear eosinophilic fibrosis surrounds the epidermal rete ridges. 
*   **Host Response:** A patchy, subepidermal lymphocytic infiltrate is frequently present.

**2. Cytologic Atypia:**
*   Enlarged, hyperchromatic, and irregularly shaped nuclei.
*   Prominent nucleoli may be observed in the atypical melanocytes.

### Diagnostic Markers
If distinguishing between a highly atypical Dysplastic Nevus and Malignant Melanoma proves difficult, immunohistochemistry (IHC) is employed. Melanocytic cells typically stain positive for:
*   **HMB-45** (most specific)
*   **[[Tumour Markers|S-100]]** (highly sensitive but less specific)
*   **Melan-A**

> [!warning] Diagram Alert
> microscopic comparison showing the architectural differences between a normal junctional nevus, a dysplastic nevus with bridging and fibroplasia, and an invasive malignant melanoma

### Comparative Pathology Table

| Feature | Benign Mole (Intradermal/Junctional) | Dysplastic Nevus | Malignant Melanoma |
| :--- | :--- | :--- | :--- |
| **Symmetry** | Symmetrical | Mildly asymmetrical | Markedly asymmetrical |
| **Border** | Well-demarcated | Irregular, fading | Highly irregular, notched |
| **Colour** | Uniformly pigmented | Variegated (mild-mod) | Highly variegated (Colour change) |
| **Diameter** | Small, < 6 mm | Often > 5-6 mm | Usually > 6 mm |
| **Architecture** | Uniform nests of cells | Bridging of rete ridges, Lentiginous hyperplasia | Solid sheets, alveoli, islands, destructive invasion |
| **Cytology** | Uniform naevus cells | Random nuclear atypia | Malignant cells, severe atypia, frequent mitoses |
| **Dermal Stroma** | Normal | Concentric eosinophilic fibroplasia | Desmoplasia, dense inflammation, necrosis |
| **Clinical Behavior**| Cosmetic concern only, confined | Stable, but is a risk marker for melanoma | Early haematogenous and/or lymphatic spread |

### Mnemonic for Dysplastic Nevus Histology
To remember the key microscopic features of a Dysplastic Nevus, remember that the mole is **FAB**!
*   **F** - **F**ibroplasia (dermal concentric fibrosis)
*   **A** - **A**typia (cytologic/nuclear changes)
*   **B** - **B**ridging (fusion of adjacent rete ridges)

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
