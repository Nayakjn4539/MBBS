---
status: pending
tags: []
subject: Pathology
topic: Kidney
up: 694
---

# Alport Syndrome

## Definition and Etiology
**Alport syndrome** is an inherited disorder characterized by a genetic defect in the synthesis of **collagen type IV**. Because **collagen type IV** is a critical structural component of the **basement membrane** throughout the body, its deficiency leads to structural abnormalities in the **glomerular basement membrane** of the **kidney**, as well as in the eye and the cochlea.

## Genetics and Inheritance
The disease arises from mutations in the genes encoding the alpha chains of **collagen type IV** (specifically the $\alpha$3, $\alpha$4, or $\alpha$5 chains). 
*   **Modes of Inheritance:** It can follow all modes of inheritance.
*   **Most Common Form:** **X-linked dominant inheritance** is the most common (m/c) pattern observed. 

## Pathogenesis
**Alport syndrome** is a classic example of **nonimmunological mechanisms** causing **glomerular injury**. 
*   The defective **collagen type IV** compromises the structural integrity of the **glomerular basement membrane**.
*   Over time, the membrane undergoes irregular thinning, thickening, and longitudinal splitting, which allows blood and protein to leak into the urine and eventually leads to progressive **[[Acute renal failure|renal failure]]**.

> [!warning] Diagram Alert
> molecular structure of collagen type iv highlighting the alpha chains and their locations within the glomerular basement membrane

## Clinical Features
The classic clinical presentation is a distinct triad affecting the kidneys, ears, and eyes.

| Organ System | Clinical Manifestation         | Description                                                                                                                                                          |
| :----------- | :----------------------------- | :------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Kidney**   | **[[Hematuria]]**              | Usually the earliest sign; typically presents as persistent microscopic or episodic macroscopic blood in the urine, slowly progressing to **chronic renal disease**. |
| **Ear**      | **[[Sensorineural deafness]]** | Bilateral, high-frequency hearing loss that typically develops during late childhood or adolescence.                                                                 |
| **Eye**      | **Anterior lenticonus**        | Abnormal conical bulging of the anterior lens capsule of the eye.                                                                                                    |

> **Mnemonic: The "ASH" Triad**
> **A**nterior lenticonus (Eye)
> **S**ensorineural deafness (Ear)
> **H**ematuria (Kidney)
>
> *Alternative classic rhyme to remember the clinical presentation: "Can't pee (renal failure/hematuria), can't see (lenticonus), can't hear a bee (deafness)."*

## Laboratory and Pathological Findings
A **renal biopsy** is heavily relied upon to definitively diagnose **Alport syndrome**, with ultrastructural changes being the gold standard.

### Microscopy Findings

| Microscopy Modality | Typical Findings |
| :--- | :--- |
| **Light microscopy** | Non-specific in early stages. Later stages may demonstrate mesangial proliferation, progressive **[[glomerulosclerosis]]**, **tubular atrophy**, and **interstitial fibrosis**. |
| **[[Immunofluorescence]]** | Generally inconclusive for immune complexes (negative for immunoglobulins and complement). However, specialized staining for the $\alpha$3, $\alpha$4, and $\alpha$5 chains of **collagen type IV** will show an abnormal absence of these proteins in the **glomerular basement membrane**. |
| **Electron microscopy** | **Diagnostic hallmark!** Ultrastructural evaluation reveals alternating areas of irregular thickening and thinning, with pronounced splitting and lamination of the **lamina densa**. This creates the pathognomonic **basket weave pattern** of the **glomerular basement membrane**. |

> [!warning] Diagram Alert
> electron micrograph comparing a normal glomerular basement membrane with the alternating thickened and thinned basket weave pattern characteristic of alport syndrome

## Differential Diagnosis
*   **[[Goodpasture syndrome]]**: Also involves a pathology of **collagen type IV**, but is an autoimmune disease (Type II hypersensitivity) where autoantibodies attack a fixed intrinsic tissue antigen (the $\alpha$3 chain of **collagen type IV**). It presents with **[[Common Respiratory symptoms#Hemoptysis|hemoptysis]]** and **hematuria**, and shows a linear deposition pattern on **immunofluorescence**, distinguishing it from the hereditary, non-immune nature of **Alport syndrome**.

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
