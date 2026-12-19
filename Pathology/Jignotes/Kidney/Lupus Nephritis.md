---
status: pending
tags: []
subject: Pathology
topic: Kidney
up: 696
---

# Lupus Nephritis

**Lupus Nephritis** (LN) is a major complication and a defining characteristic of renal involvement in **[[Systemic Lupus Erythematosus]]** (SLE), a systemic autoimmune disease. It occurs secondarily due to the deposition of **immune complexes** in the **kidney** tissues, leading to varied patterns of **glomerular injury**. 

#### Pathophysiology
The fundamental mechanism of damage in **Lupus Nephritis** is the deposition of circulating or locally formed **immune complexes**. These immune complexes activate the **[[complement system]]**, leading to an intense inflammatory response, influx of leukocytes, and subsequent proliferation of indigenous **glomerular cells** (endothelial, mesangial, and epithelial).

#### Clinical Features
Patients with **Lupus Nephritis**, especially the diffuse proliferative types, are highly symptomatic and present with the following classical findings:
*   **[[Hematuria]]** (presence of blood in urine).
*   **[[Proteinuria]]** (presence of excess serum proteins in urine).
*   **[[Cardiovascular Diseases|Hypertension]]**.
*   Mild to severe **renal insufficiency** or **[[acute renal failure]]**.
*   Presence of a **telescoped urinary sediment** (a classic urinary finding containing red blood cells, white blood cells, oval fat bodies, and all types of casts).

#### Classification of Lupus Nephritis
The morphologic patterns of **Lupus Nephritis** are divided into six grades or classes based on the extent and type of glomerular involvement:

| Grade / Class | Morphologic Pattern | Key Characteristics |
| :--- | :--- | :--- |
| **Grade I** | **Minimal mesangial lupus nephritis** | Earliest and mildest form; normal by light microscopy but deposits seen on IF/EM. |
| **Grade II** | **Mesangioproliferative lupus nephritis** | Mesangial hypercellularity with mesangial matrix expansion. |
| **Grade III** | **Focal proliferative lupus nephritis** | Involves less than 50% of glomeruli. Includes active or inactive focal necrotizing lesions. |
| **Grade IV** | **Diffuse proliferative lupus nephritis** | Most common and most severe form. Involves >50% of glomeruli. Associated with maximum **wire loop lesions**. |
| **Grade V** | **Membranous lupus nephritis** | Characterized by diffuse thickening of the capillary walls, similar to idiopathic membranous nephropathy. |
| **Grade VI** | **Advanced sclerosing lupus nephritis** | End-stage kidney disease with global sclerosis (scarring) of >90% of glomeruli. |

#### Morphologic and Microscopic Features
The diagnosis of **Lupus Nephritis** relies heavily on a **renal biopsy** analyzed via light microscopy, electron microscopy, and immunofluorescence.

**1. Light Microscopy (LM):**
*   **Proliferation:** Marked proliferation of **[[Mechanisms maintining Fluidity of Blood|endothelial cells]]**, **mesangial cells**, and sometimes **[[Simple diffusion|epithelial cells]]**.
*   **Cellular crescents:** Epithelial proliferation can produce crescents that fill **Bowman’s space**.
*   **Wire loop lesions:** Extensive subendothelial immune complex deposits cause prominent circumferential thickening of the **capillary wall**. These are best visualized using a **Periodic acid-Schiff stain** (PAS stain). 
*   **Scarring:** Advanced lesions progress to complete **glomerular scarring** (sclerosis).

**2. Electron Microscopy (EM):**
*   Reveals large, electron-dense deposits representing the **immune complexes**.
*   Deposits are predominantly seen in the **mesangium** and **subendothelial region** (the latter strictly corresponds to the "wire loops" seen on light microscopy).

**3. Immunofluorescence Microscopy (IF):**
*   Demonstrates a granular deposition pattern along the capillary walls and mesangium.
*   *Pathognomonic finding:* Shows the **Full-house effect**, meaning it tests positive for a broad spectrum of immunoglobulins and complement components (IgG, IgA, IgM, C3, and C1q).

> [!warning] Diagram Alert
> Microscopic features of Diffuse Proliferative Lupus Nephritis (Class IV) demonstrating prominent "wire loop" lesions on PAS stain, subendothelial electron-dense deposits on EM, and the granular "full-house" pattern on Immunofluorescence

> **Mnemonic for IF "Full-House Effect" in Lupus Nephritis:**
> **MAGIC**
> **M** - Ig**M**
> **A** - Ig**A**
> **G** - Ig**G**
> **I** - **I**mmunofluorescence shows it all
> **C** - **C**omplements (**C**3, **C**1q)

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
