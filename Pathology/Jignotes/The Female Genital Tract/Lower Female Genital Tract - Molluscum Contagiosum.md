---
status: pending
tags: []
subject: Pathology
topic: The Female Genital Tract
up: 779
---

# Lower Female Genital Tract - Molluscum Contagiosum

# Molluscum Contagiosum of the Lower Female Genital Tract

### Aetiopathogenesis and Transmission
*   **Causative Agent:** [[Molluscum contagiosum]] is a common, self-limited, and highly contagious viral disease caused by a poxvirus, which is a double-stranded DNA virus. 
*   **Mode of Infection:** The infection is primarily spread through direct skin-to-skin contact and autoinoculation. When involving the anogenital region in adults, it is typically transmitted venereally as a sexually transmitted infection.
*   **Demographics:** The condition most frequently affects children and young adults.

### Clinical and Gross Features
*   **Lesion Morphology:** The disease presents as multiple, discrete, firm, smooth, and dome-shaped papules. They generally range in diameter from 2 mm to 4 mm.
*   **Color and Texture:** Lesions are characteristically pink to skin-colored and frequently exhibit a waxy or pearly surface. They may be pruritic.
*   **Distinctive Feature:** A hallmark of a fully developed lesion is the presence of a characteristic central umbilication (a prominent central dimple).
*   **Expressible Core:** Upon lateral compression of the papule, a small amount of cheesy, paste-like, or curd-like keratinous material can be easily expressed from the central umbilicated pore.

> [!warning] Diagram Alert
> gross appearance of molluscum contagiosum showing multiple discrete dome-shaped pearly papules with central umbilication and an expressible cheesy white core

### Microscopic Pathology
The microscopic landscape of molluscum contagiosum is highly specific and pathognomonic, allowing for straightforward definitive diagnosis.

*   **Epidermal Changes:** The characteristic lesion is composed of a sharply circumscribed, lobulated, and cup-shaped mass of proliferating [[Simple diffusion|epithelial cells]] of the [[epidermis]] that invaginate downward into the underlying dermis.
*   **Viral Inclusions:** As the infected epithelial cells differentiate within this mass, their [[cytoplasm]] becomes engorged with viral inclusions called molluscum bodies (also widely known as Henderson-Paterson bodies).
*   **Characteristics of Molluscum Bodies:**
    *   They are large, ellipsoid, intracytoplasmic inclusions that eventually enlarge the affected cell and displace the [[nucleus]] to the cellular periphery.
    *   On standard hematoxylin and eosin stain, these inclusions initially appear as faintly granular, eosinophilic (pink-red) masses within the stratum granulosum.
    *   As they move upward into the stratum corneum, they transition to a pale blue hue. 
    *   Ultrastructurally, these bodies contain thousands of assembled viral particles.
*   **Cytological Smear:** A simple smear prepared from the expressed cheesy core and stained with a Giemsa stain will readily demonstrate the diagnostic molluscum bodies.

> [!warning] Diagram Alert
> microscopic cross-section of skin showing a cup-shaped lobulated epidermal proliferation extending into the dermis packed with large eosinophilic intracytoplasmic henderson-paterson bodies

### Summary of Diagnosis and Prognosis

| Feature | Description |
| :--- | :--- |
| **Diagnostic Methods** | Primarily clinical, supported by the extraction of the cheesy core. Confirmed pathologically via tissue biopsy demonstrating cup-like hyperplasia or a Giemsa smear showing Henderson-Paterson bodies. |
| **Symptomatology** | Often asymptomatic, but can occasionally be pruritic causing scratching and subsequent autoinoculation. |
| **Prognosis** | Excellent. The lesions are benign and most spontaneously regress over several months as the host develops localized immunity. |

### Mnemonic to Remember 
**"POX CUP"**
*   **P** - Poxvirus etiology
*   **O** - Oozes cheesy keratinous material when squeezed
*   **X** - X-tra large intracytoplasmic inclusions (Henderson-Paterson bodies)
*   **C** - Cup-shaped epidermal growth pattern
*   **U** - Umbilication centrally located on the papule
*   **P** - Pearly, pink, pruritic papules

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
