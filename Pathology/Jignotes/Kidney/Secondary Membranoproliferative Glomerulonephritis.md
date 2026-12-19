---
status: pending
tags: []
subject: Pathology
topic: Kidney
up: 690
---

# Secondary Membranoproliferative Glomerulonephritis

### Secondary Membranoproliferative Glomerulonephritis (MPGN)

**Overview and Etiology**
[[Membranoproliferative glomerulonephritis]] (MPGN) is a pattern of glomerular injury that can arise as a primary (idiopathic) condition or secondarily due to other underlying pathologies. Secondary MPGN is recognized to occur in association with various systemic diseases or from exposure to certain drugs. 
*   **Systemic Associations:** Type III MPGN, a rare variant showcasing features of both type I MPGN and [[membranous nephropathy]], is specifically noted to arise in association with systemic diseases or drugs.
*   **Autoimmune Associations:** MPGN-type injury can be seen secondary to [[systemic lupus erythematosus]] (SLE), which is classically associated with the formation of subendothelial deposits.

**Morphological Features**
Grossly and by light microscopy, the structural changes observed across the different types of MPGN are remarkably similar, regardless of whether the etiology is primary or secondary.

*Gross Appearance*
*   The kidneys generally display a pale appearance.
*   They are characteristically firm in consistency upon palpation.

*Light Microscopy (LM)*
*   **Glomeruli:** The glomeruli are enlarged and exhibit a highly characteristic accentuated lobular pattern. This appearance is driven by a variable degree of mesangial cellular proliferation coupled with an increase in the mesangial matrix.
*   **Glomerular basement membrane (GBM):** The GBM becomes considerably thickened. When highlighted with silver stains, the GBM reveals two distinct basement membranes separated by a clear zone. This hallmark finding is commonly referred to as the double contour appearance, GBM splitting, or the classic tram track appearance.
*   **Renal tubules:** The tubular epithelial cells may demonstrate vacuolation and contain eosinophilic hyaline droplets.
*   **Renal interstitium:** The interstitial space may harbor scattered chronic inflammatory cells alongside finely granular foam cells.
*   **[[Blood vessels]]:** Prominent vascular changes (such as arteriolosclerosis) become evident in patients who subsequently develop [[systemic hypertension]].

> [!warning] Diagram Alert
> light microscopic view of a glomerulus stained with silver stain demonstrating the classic tram track appearance or double contour of the thickened glomerular basement membrane alongside mesangial cell proliferation

*Electron Microscopy (EM) and Immunofluorescence (IF)*
The precise ultrastructural and immunofluorescent characteristics depend on the specific subtype of the MPGN pattern:
*   **Type I MPGN:** Characterized predominantly by subendothelial deposits. Immunofluorescence reveals irregular, granular deposition of [[IgG]], C3, and C4.
*   **Type II MPGN ([[dense deposit disease]]):** Defined by the presence of intramembranous dense deposits within the GBM. Immunofluorescence typically shows isolated deposition of C3.
*   **Type III MPGN:** Features a combination of both subendothelial deposits and subepithelial deposits. Immunofluorescence highlights granular deposits of IgG, C3, and properdin.

**Summary of MPGN Subtypes**

| MPGN Subtype | Electron Microscopy Findings | Immunofluorescence Findings |
| :--- | :--- | :--- |
| **Type I** | Subendothelial deposits | Granular IgG, C3, C4 |
| **Type II** | Intramembranous dense deposits | C3 |
| **Type III** | Subendothelial deposits & subepithelial deposits | Granular IgG, C3, properdin |

**Helpful Mnemonic**
To easily recall the cardinal microscopic features of MPGN, remember the acronym **TRAM**:
*   **T** – **T**hickened GBM (presenting the tram track appearance)
*   **R** – **R**eduplication (splitting) of the basement membrane
*   **A** – **A**ccentuated lobular pattern
*   **M** – **M**esangial cellular proliferation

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
