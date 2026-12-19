---
status: pending
tags: []
subject: Pathology
topic: Kidney
up: 683
---

# Diffuse Proliferative Glomerulonephritis

### Definition & Overview
Diffuse Proliferative Glomerulonephritis (DPGN) is the most severe and the most common form of [[lupus nephritis]], officially designated as WHO Class IV. By definition, this pathology involves a diffuse proliferation of cells that affects the majority of the glomeruli, specifically greater than 50%. It can be further subclassified based on the pattern of glomerular involvement into Class IV segmental (IV-S) or Class IV global (IV-G). 

### Etiology & Pathogenesis
While DPGN is the classic hallmark of renal involvement in [[Systemic Lupus Erythematosus]] (SLE), similar patterns of subendothelial deposits can also be seen in [[membranoproliferative glomerulonephritis]]. The disease is driven by a Type III hypersensitivity reaction, in which circulating autoantibodies and antigens form an immune complex that deposits within the glomerulus. This deposition aggressively activates the complement cascade, triggering an influx of inflammatory cells and stimulating the resident glomerular cells to proliferate.

### Clinical Features
Patients with DPGN are usually highly symptomatic. The clinical presentation is dominated by both nephritic and nephrotic spectrum symptoms:
*   **[[Hematuria]]** (including red blood cell casts) and **[[proteinuria]]**.
*   **[[Cardiovascular Diseases|Hypertension]]**.
*   Mild to severe **renal insufficiency**.
*   If untreated, the active proliferative inflammatory lesions rapidly progress to extensive **glomerular scarring** and end-stage renal disease.

### Morphologic Features
> [!warning] Diagram Alert
> light microscopy electron microscopy and immunofluorescence findings in diffuse proliferative glomerulonephritis highlighting wire loop lesions and subendothelial deposits

**1. Light Microscopy (LM)**
*   **Hypercellularity:** Affected glomeruli exhibit a marked increase in cellularity throughout the tuft. This is driven by the diffuse proliferation of **[[Mechanisms maintining Fluidity of Blood|endothelial cells]]**, **mesangial cells**, and sometimes **[[Simple diffusion|epithelial cells]]**.
*   **Crescent Formation:** The proliferating epithelial cells can produce cellular crescents that fill **Bowman's space**.
*   ***"Wire Loop" Lesions:*** This is a classic and highly tested hallmark of DPGN. Massive subendothelial immune complex deposits cause prominent, circumferential thickening of the **capillary wall**. Under light microscopy (especially with a Periodic acid-Schiff stain), these rigid, thickened capillary loops look like wire loops.

**2. Electron Microscopy (EM)**
*   EM confirms that the "wire loops" seen on LM correspond to large, electron-dense **subendothelial deposits**. 
*   Electron-dense **mesangial deposits** are also frequently noted alongside the subendothelial ones.

**3. Immunofluorescence (IF)**
*   IF demonstrates a distinct **granular pattern** of immune complex deposition along the capillary walls.
*   ***"Full-House" Effect:*** IF is vividly positive for a wide array of immune reactants. It typically shows concurrent deposition of **[[IgG]]**, **[[IgA]]**, **[[IgM]]**, **C3**, and **C1q**.

### Mnemonic for DPGN
To easily remember the defining features of DPGN in Lupus, remember the word **WIFE**:
*   **W** - **Wire loop lesions** (thickened capillary walls seen on LM).
*   **I** - **Immune complex** deposition (specifically Subendothelial).
*   **F** - **Full-house effect** (IgG, IgA, IgM, C3, C1q positive on IF).
*   **E** - **Endothelial and Epithelial** cell proliferation.

### Summary of Pathological Findings

| **Modality** | **Key Findings in DPGN** |
| :--- | :--- |
| **Light Microscopy** | Diffuse proliferation of endothelial cells and mesangial cells; cellular crescents filling Bowman's space; thickened capillary walls forming classic **Wire loop lesions**. |
| **Electron Microscopy** | Large, electron-dense **subendothelial deposits** and **mesangial deposits**. |
| **Immunofluorescence** | Granular pattern with a **Full-house effect** (concurrent positivity for IgG, IgA, IgM, C3, and C1q). |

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
