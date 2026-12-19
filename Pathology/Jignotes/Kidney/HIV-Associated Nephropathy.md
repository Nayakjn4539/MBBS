---
status: pending
tags: []
subject: Pathology
topic: Kidney
up: 688
---

# HIV-Associated Nephropathy

### HIV-Associated Nephropathy (HIVAN)

HIV-Associated Nephropathy is a severe renal complication observed in patients infected with the [[Human immunodeficiency virus]] ([[HIV  AIDS|HIV]]). It is a specific, rapidly progressive form of kidney disease that classically manifests morphologically as [[Focal segmental glomerulosclerosis]] (FSGS). 

#### Pathogenesis and Classification
Unlike post-infectious glomerulonephritis which is immune-complex mediated, the glomerular injury in HIV is classified under **non-immunological mechanisms** of kidney disease. 
*   The renal damage is driven primarily by the infectious disease process (viral infection of the renal epithelial cells and podocytes) rather than autoantibodies or circulating immune complexes.
*   The resulting structural damage leads to altered glomerular permeability and heavy protein loss.

> [!warning] Diagram Alert
> flowchart showing the pathogenesis of human immunodeficiency virus infecting renal podocytes leading to foot process effacement and focal segmental glomerulosclerosis

#### Causes of Secondary FSGS
Focal segmental glomerulosclerosis can be idiopathic (primary) or secondary to other systemic conditions. HIV is one of the classic secondary causes. 

**Mnemonic to remember the classic secondary causes of FSGS:**
Think of the acronym **HSH**:
*   **H** - Human immunodeficiency virus (HIV)
*   **S** - [[Sickle cell disease]] (or Sickle cell trait)
*   **H** - Heroin abuse

#### Morphologic Features
The definitive diagnosis of HIV-Associated Nephropathy is made via renal biopsy. The pathological changes are identical to other forms of Focal segmental glomerulosclerosis, often presenting as a specific "collapsing" variant.

| Diagnostic Modality | Characteristic Findings |
| :--- | :--- |
| **Light Microscopy** | Demonstrates focal (affecting some glomeruli) and segmental (involving only a part of the glomerulus) sclerosis on H&E stain. |
| **Electron Microscopy** | Shows diffuse effacement of the foot processes of the podocytes. |
| **[[Immunofluorescence]]** | Typically negative for immune complex deposits (no significant granular or linear staining). |

#### Clinical Features and Prognosis
*   **Presentation:** Patients typically present with a [[General Medicine/Jignotes/Renal/Nephrotic Syndrome]], characterized by massive [[proteinuria]], [[Plasma Proteins|hypoalbuminemia]], and [[edema]]. 
*   **Treatment Response:** Unlike [[Minimal change disease]], HIV-Associated Nephropathy and other forms of Focal segmental glomerulosclerosis show a extremely poor response to [[Topical and Systemic Corticosteroids|corticosteroids]].
*   **Progression:** The disease is highly aggressive and, if left untreated or poorly managed, rapidly progresses to [[chronic renal failure]] (end-stage renal disease).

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
