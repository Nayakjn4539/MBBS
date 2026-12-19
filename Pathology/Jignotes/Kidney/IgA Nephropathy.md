---
status: pending
tags: []
subject: Pathology
topic: Kidney
up: 693
---

# IgA Nephropathy

*(Note: To provide comprehensive, exam-ready notes, some foundational pathophysiological and clinical details below are drawn from standard medical knowledge beyond the provided text. You may want to independently verify this supplementary information. All text-derived facts are strictly cited.)*


**1. Introduction & Classification**
*   **IgA nephropathy** is classified as a **primary glomerular disease**. 
*   *Supplementary Context:* Also known as Berger disease, it is the most common cause of glomerulonephritis worldwide.

**2. Clinical Features**
*   Patients classically present with **recurrent haematuria** accompanied by mild **[[proteinuria]]**.
*   *Supplementary Context:* The macroscopic hematuria typically occurs concurrently with or within a few days of an upper respiratory or gastrointestinal infection (synpharyngitic hematuria). This timing helps differentiate it from post-streptococcal glomerulonephritis, where hematuria usually occurs weeks after the infection.

**3. Etiopathogenesis**
*   The exact pathogenesis remains unknown, but evidence points towards an **alternate pathway disease**.
*   The presence of **C3** and **properdin** confirms the activation of the alternative complement pathway.
*   *Supplementary Context:* It is an **immune complex-mediated disease** driven by the production of abnormally glycosylated IgA1 (**galactose-deficient IgA1**). The body forms autoantibodies against this abnormal IgA, forming immune complexes that deposit in the kidney's mesangium.

> [!warning] Diagram Alert
> Illustration of a glomerulus highlighting mesangial expansion and the exact location of electron-dense immune deposits within the mesangial matrix

**4. Pathology and Morphology**
The morphological diagnosis of **IgA nephropathy** relies on a combination of microscopy techniques:

*   **Light Microscopy (LM):**
    *   The histologic appearance is highly variable, but it most commonly manifests as **focal proliferative glomerulonephritis**.
    *   *Supplementary Context:* Depending on the severity, patterns can range from entirely normal-appearing glomeruli to diffuse **mesangioproliferative glomerulonephritis** or even crescentic glomerulonephritis.
*   **Electron Microscopy (EM):**
    *   Ultrastructural evaluation characteristically reveals **electron-dense deposits** strictly localized to the mesangium, recognized as **mesangial deposits**.
*   **Immunofluorescence Microscopy (IFM):**
    *   The diagnostic hallmark is the demonstration of prominent mesangial deposits primarily composed of **[[IgA]]**.
    *   These may be seen with or without co-deposits of **[[IgG]]**, **C3**, and **properdin**.

> [!warning] Diagram Alert
> Immunofluorescence microscopy slide showing brilliant, granular, green fluorescent staining of IgA localized specifically to the mesangial regions of the glomerular tuft

**5. Summary Table of Microscopic Findings**

| Diagnostic Modality | Characteristic Findings |
| :--- | :--- |
| **Light Microscopy** | Variable; predominantly **focal proliferative glomerulonephritis** |
| **Electron Microscopy** | **Mesangial deposits** appearing as distinct **electron-dense deposits** |
| **Immunofluorescence Microscopy** | Granular mesangial deposits of **IgA** ± **IgG**, **C3**, **properdin** |

**6. Quick Review Mnemonic**
To easily recall the core features of IgA Nephropathy, remember **"IGA"**:
*   **I** – **I**mmunofluorescence shows **I**gA deposits / **I**nfection-triggered (synpharyngitic hematuria).
*   **G** – **G**lomerulonephritis (commonly focal proliferative).
*   **A** – **A**lternate pathway disease (with C3 and properdin) / **A**lternating (recurrent) haematuria.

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
