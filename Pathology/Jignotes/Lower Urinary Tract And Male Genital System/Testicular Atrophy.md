---
status: pending
tags: []
subject: Pathology
topic: Lower Urinary Tract And Male Genital System
up: 756
---

# Testicular Atrophy

Testicular atrophy is a regressive change characterized by a decrease in the size and weight of the testis, accompanied by a loss of reproductive function and marked structural alterations in the seminiferous tubules and interstitium. 

#### Aetiology (Causes)
The condition has a highly varied aetiology, ranging from genetic anomalies to acquired systemic states. 

**Mnemonic to remember the causes:** ***"MAC CHOKE P"***
*   **M**alnutrition and cachexia
*   **A**therosclerotic narrowing of testicular blood vessels (progressive vascular compromise, typically seen in old age)
*   **C**ryptorchidism (undescended testis)
*   **C**hronic inflammatory conditions or the end-stage of [[orchitis]] (e.g., mumps orchitis)
*   **H**ormone administration (Prolonged exposure to female sex hormones)
*   **O**bstruction to the flow of semen
*   **K**linefelter syndrome (a cytogenetic disorder featuring XXY intersexuality)
*   **E**xhaustion atrophy (resulting from persistently high levels of pituitary follicle-stimulating hormone)
*   **P**ituitary disorder ([[Hypopituitarism]])

#### Morphologic and Microscopic Features

> [!warning] Diagram Alert
> microscopic appearance of testicular atrophy showing hyalinised seminiferous tubules, loss of germ cells, and prominent interstitial leydig cells

The diagnosis and severity of testicular atrophy are primarily established through a testicular biopsy demonstrating distinct microscopic changes. 

| Feature | Normal Testis | Atrophic Testis |
| :--- | :--- | :--- |
| **Seminiferous tubules** | Normal size, densely packed with active [[spermatogenesis]] | Shrunken, diminished in number, and displaying marked hyalinisation |
| **Tubular borders** | Thin, delicate basement membrane | Prominent peritubular fibrosis |
| **Spermatogenic elements** | Full spectrum of germ cells from spermatogonia to spermatozoa | Markedly diminished or completely absent (arrested spermatogenesis) |
| **[[Sertoli cells]]** | Normal distribution alongside germ cells | Present and often the *only* cells lining the tubular remnants |
| **[[Leydig cells]]** | Normal presence in the interstitium | Appear prominent or hyperplastic in the widened interstitial space |

##### Key Histopathological Highlights:
1.  **Tubular Changes:** The defining feature is the thickening and hyalinisation of the basement membranes of the seminiferous tubules, leading to eventual peritubular fibrosis and tubular sclerosis.
2.  **Germ Cell Depletion:** There is a progressive loss of spermatogenic elements. In advanced stages, no spermatogenesis is observed.
3.  **Sertoli Cell Survival:** Despite the loss of germ cells, the more resilient Sertoli cells usually persist and line the contracted tubules.
4.  **Interstitial Alterations:** Due to the shrinkage of the tubules, the interstitial connective tissue expands. The Leydig cells (interstitial cells) may undergo relative or absolute hyperplasia, making them appear highly prominent.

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
