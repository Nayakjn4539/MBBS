---
status: pending
tags: []
subject: Pathology
topic: Heart
up: 417
---


*Note: While the provided sources briefly identify mitral annular calcification as a pathologic finding often noted alongside conditions like myxomatous degeneration of the mitral valve, comprehensive details on its pathogenesis, morphology, and clinical features have been supplemented from outside medical knowledge to provide a complete, exam-ready response. You may want to independently verify this supplementary information.*

# Mitral Annular Calcification (MAC)

### 1. Definition and Overview
Mitral Annular Calcification is a chronic, non-inflammatory, degenerative process characterized by the progressive deposition of calcium salts within the fibrous ring (annulus) of the mitral valve. It is essentially a form of dystrophic calcification that occurs at sites of long-standing mechanical stress. 

### 2. Etiology and Risk Factors
MAC primarily affects the elderly population and is strongly associated with cardiovascular wear-and-tear. 

| Category | Associated Conditions / Risk Factors |
| :--- | :--- |
| **Demographics** | Advanced age (>60 years), Female gender |
| **Hemodynamic Stress** | [[Systemic hypertension]], [[aortic stenosis]], [[hypertrophic cardiomyopathy]] |
| **Metabolic Disorders** | [[Diabetes mellitus]], [[chronic renal failure]] (leading to hyperphosphatemia), [[hypercalcemia]] |
| **Structural Valve Disease** | Frequently coexists with myxomatous degeneration of the mitral valve |
| **Vascular Disease** | [[Atherosclerosis]] (shares similar pathogenic mechanisms) |

### 3. Morphology
The morphological features of MAC are distinct and help differentiate it from other post-inflammatory valvular diseases (like [[rheumatic heart disease]]).

**Gross Pathology:**
*   Presents as irregular, stony hard, pale calcific nodules (usually 2-5 mm in thickness).
*   Typically located at the base of the leaflets, most commonly affecting the posterior mitral leaflet.
*   **Key distinguishing feature:** The calcification spares the free margins of the valve leaflets and the chordae tendineae (which remain thin and delicate). 

> [!warning] Diagram Alert
> Gross illustration of the mitral valve viewed from the atrium, showing irregular, hard, pale calcific nodules specifically clustered along the posterior C-shaped fibrous annulus, with completely normal and unaffected free leaflet margins and chordae tendineae.

**Microscopic Features:**
*   Characterized by amorphous, basophilic, granular calcium deposits within the fibrous stroma of the valve annulus.
*   There is an **absence** of active inflammatory cell infiltrates or neovascularization.
*   Occasionally, the calcium deposits may undergo heterotopic ossification (formation of actual bone tissue with marrow spaces).

### 4. Clinical Significance and Complications
Most patients with MAC are asymptomatic, and the condition is usually an incidental finding on chest radiography (seen as a dense, C-shaped ring of calcium) or echocardiography. However, severe cases can lead to significant cardiovascular complications.

*   **Mitral Regurgitation:** The rigid, heavily calcified annulus prevents normal sphincteric contraction during ventricular systole, resulting in a failure of the valve leaflets to coapt completely.
*   **[[Heart Disease in Pregnancy#Mitral Stenosis|Mitral Stenosis]]:** Rarely, massive, bulky calcific nodules can protrude directly into the valve orifice or restrict the hinging movement of the leaflets, impairing ventricular filling.
*   **[[Common pre-operarive problems and management#Arrhythmias|Arrhythmias]] and Conduction Blocks:** The calcium deposits can penetrate deep into the interventricular septum, compressing or destroying the atrioventricular node (AV node) or the bundle of His, leading to heart block or [[atrial fibrillation]].
*   **Nidus for [[Infective Endocarditis]]:** The irregular nodules can ulcerate the overlying endocardium, providing a roughened surface suitable for bacterial seeding and vegetation formation.
*   **Systemic Embolization:** Ulcerated nodules can also promote thrombus formation or break off directly as calcium emboli, posing a high risk for [[Stroke and Rheumatic Heart Disease|stroke]].

### 5. Differential Diagnosis: MAC vs. Rheumatic Heart Disease
It is highly testable to contrast the degenerative findings of MAC with the inflammatory sequelae of chronic rheumatic heart disease.

| Feature | Mitral Annular Calcification | Rheumatic Heart Disease |
| :--- | :--- | :--- |
| **Primary Process** | Degenerative / Mechanical wear-and-tear | Post-inflammatory / Immunologic |
| **Location of Calcium** | Fibrous annulus (base of the valve) | Free margins of the valve leaflets |
| **Leaflet Free Edges** | Normal, thin, delicate | Thickened, fibrotic, fused commissures ("fish mouth") |
| **Chordae Tendineae** | Normal | Thickened, shortened, and fused |
| **Microscopic Findings**| Acellular basophilic calcium | Organization of inflammation, fibrosis, neovascularization |

### 6. Quick Review Mnemonic
To easily remember the major clinical consequences of this condition, remember that **MAC** causes **MAC**:
*   **M** – **M**itral incompetence (Mild regurgitation, or occasionally stenosis)
*   **A** – **A**rrhythmias / AV block (due to septal extension)
*   **C** – **C**lots (Thrombi) and **C**alcific emboli / **C**onducive to endocarditis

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
