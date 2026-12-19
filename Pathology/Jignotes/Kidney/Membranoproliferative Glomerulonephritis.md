---
status: pending
tags: []
subject: Pathology
topic: Kidney
up: 689
---

# Membranoproliferative Glomerulonephritis

### Membranoproliferative Glomerulonephritis (MPGN)

**Membranoproliferative Glomerulonephritis** (MPGN) is a significant form of primary glomerular disease characterized by a mixed clinical picture and distinct histological alterations involving both the basement membrane and mesangium. 

#### Classification and Pathogenesis
MPGN is classified into three main types based on ultrastructural and pathogenetic differences:
*   **Type I MPGN:** This is an immune complex disease driven by the activation of the classical complement pathway. It can be primary or secondary in nature.
*   **Type II MPGN** (also known as **[[Dense Deposit Disease]]**): This type is characterized by the activation of the alternate complement pathway.
*   **Type III MPGN:** A rare variant that exhibits overlapping features of Type I MPGN and [[membranous nephropathy]], usually occurring in association with systemic diseases or specific drugs.

#### Clinical Presentation
Patients classically present with a mixed nephrotic-nephritic syndrome. 

#### Morphologic Features

> [!warning] Diagram Alert
> Microscopic features of Membranoproliferative Glomerulonephritis showing tram-track appearance and double contour of the glomerular basement membrane

**1. Gross Appearance**
*   The kidneys generally appear pale in color and are firm in consistency.

**2. Light Microscopy (LM)**
Under light microscopy, all three types of MPGN share similar morphological features:
*   **Glomeruli:** Highly characteristic changes are seen. The glomeruli are enlarged with an accentuated lobular pattern resulting from variable degrees of mesangial cell proliferation and an increase in mesangial matrix.
*   **Glomerular Basement Membrane (GBM):** The GBM is considerably thickened. When viewed with silver stains, the GBM displays two basement membranes with a clear zone between them, creating the hallmark **"double contour"**, **"splitting"**, or **"tram track" appearance**.
*   **Renal Tubules:** Tubular [[Simple diffusion|epithelial cells]] may exhibit vacuolation and the presence of hyaline droplets.
*   **Interstitium:** The surrounding tissue may contain scattered chronic inflammatory cells and finely granular foam cells.
*   **[[Blood Vessels]]:** Secondary vascular changes are prominent in cases where the patient develops [[systemic hypertension]].

**3. Electron Microscopy (EM)**
Ultrastructural evaluation is critical for differentiating the specific types of MPGN:
*   **Type I MPGN:** Shows characteristic **subendothelial deposits**. Additional mesangial deposits may also be observed.
*   **Type II MPGN:** Characterized by **intramembranous deposits** of highly electron-dense material (giving it the name Dense Deposit Disease).

**4. Immunofluorescence Microscopy (IFM)**
*   **Type I MPGN:** Reveals granular deposits of [[IgG]] and complement C3.
*   **Type II MPGN:** Shows irregular, linear deposition of complement C3.

#### Summary Table: Distinguishing Features of MPGN Types

| Feature | Type I MPGN | Type II MPGN (Dense Deposit Disease) |
| :--- | :--- | :--- |
| **Pathogenesis** | Classical complement pathway activation | Alternate complement pathway activation |
| **Light Microscopy** | Mesangial proliferation, "tram track" GBM | Mesangial proliferation, "tram track" GBM |
| **Electron Microscopy** | Subendothelial deposits | Intramembranous deposits |
| **Immunofluorescence** | Granular IgG and complement C3 | Irregular, linear complement C3 |

*Mnemonic to easily remember the location of EM deposits in MPGN:*
*   *Type **1** = sub-**EN**-dothelial (1 and EN rhyme).*
*   *Type **2** = In-**TWO**-membranous (Intramembranous).*

---

```dataviewjs
const current = dv.current();

// 1. TEMPLATE PROTECTION
if (current.file.folder.toLowerCase().includes("template")) {
    dv.paragraph("❄️ *Template View: Navigation disabled.*");
} else {
    const upValue = parseFloat(current.up);

    // 2. CHECK FOR VALID NUMBER
    if (!isNaN(upValue)) {
        
        // 3. GET SUBJECT FOLDER
        const subjectFolder = current.file.folder.split("/")[0];

        // 4. FETCH AND SORT NOTES
        const series = dv.pages(`"${subjectFolder}"`)
            .where(p => p.up !== undefined && !isNaN(parseFloat(p.up)))
            .sort(p => parseFloat(p.up), 'asc');

        // 5. FIND NEIGHBORS
        const currentIndex = series.findIndex(p => p.file.path === current.file.path);

        const prevPage = currentIndex > 0 ? series[currentIndex - 1] : null;
        const nextPage = currentIndex < series.length - 1 ? series[currentIndex + 1] : null;

        // 6. RENDER CLICKABLE LINKS (Pure Markdown)
        let nav = "---\n**";
        
        if (prevPage) {
            nav += `← [[${prevPage.file.path}|${prevPage.up}. ${prevPage.file.name}]]`;
        } else {
            nav += `⏺ Start of Subject`;
        }

        // Add spacing and a divider between the links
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
