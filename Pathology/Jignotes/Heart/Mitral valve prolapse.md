---
status: pending
tags: []
subject: Pathology
topic: Heart
up: 418
---

# Mitral valve prolapse

### Mitral Valve Prolapse (Myxomatous Degeneration of the Mitral Valve)

**Definition and Overview**
Mitral valve prolapse (MVP) is a valvular anomaly characterized by "floppy" mitral valve leaflets that balloon or protrude (prolapse) back into the left atrium during ventricular systole. It is the most common cause of mitral regurgitation in developed countries and is morphologically characterized by myxomatous degeneration of the valve. 

**Epidemiology**
*   **Prevalence:** Affects approximately 2% to 3% of adults in the United States.
*   **Gender:** More commonly seen in women.
*   **Presentation:** Most often discovered as an incidental finding on physical examination.

**Etiology and Pathogenesis**
*   **Primary/Idiopathic:** In the vast majority of cases, the exact etiologic basis for the tissue changes that weaken the valve leaflets and associated structures remains unknown.
*   **Secondary/Syndromic:** Uncommonly, MVP is associated with heritable disorders of connective tissue, most notably [[Marfan syndrome]].
    *   **Molecular Mechanism in Marfan Syndrome:** Caused by mutations in the fibrillin-1 (*FBN1*) gene. This mutation alters cell-matrix interactions and leads to dysregulation of [[Cytokines|TGF-β signaling]]. 
    *   Excessive TGF-β activity is directly linked to the characteristic structural laxity and myxomatous changes seen in these valves.
*   *Note:* MVP or myxomatous degeneration can also occur secondarily as a consequence of mitral regurgitation resulting from other etiologies, such as [[ischemic heart disease]].

### Morphology

> [!warning] Diagram Alert
> Gross and microscopic appearance of a myxomatous mitral valve showing ballooning (hooding) of leaflets into the left atrium and expansion of the spongiosa layer

**Gross (Macroscopic) Features**
*   **Leaflet Changes:** The hallmark anatomical change is the ballooning (hooding) of the mitral leaflets. The leaflets become enlarged, redundant, thick, and rubbery. 
*   **Associated Structures:** The chordae tendineae may be elongated, thinned, or ruptured, and the mitral annulus may be dilated.
*   **Other Valves:** Although predominantly affecting the mitral valve, similar changes can simultaneously affect the tricuspid valve, aortic valve, or pulmonary valve.
*   **Secondary Trauma-Induced Changes:** Due to the friction and stress of the hypermobile, billowing leaflets, the following secondary features often develop:
    *   Fibrous thickening of the valve leaflets where they rub against each other.
    *   Linear fibrous thickening of the left ventricular endocardial surface (where abnormally long snapping cords rub against it).
    *   Thickening of the mural endocardium of the left ventricle or left atrium.
    *   Formation of thrombi on the atrial surfaces of the leaflets or the atrial walls.
    *   Focal calcifications at the base of the posterior mitral leaflet.

**Microscopic Features**
*   **Spongiosa Expansion:** The key histological change is marked myxomatous degeneration of the spongiosa layer of the valve. This manifests as increased deposition of a highly sulfated hydrophilic matrix (abundant mucopolysaccharide material/myxoid material).
*   **Fibrosa Attenuation:** The collagenous fibrosa layer of the valve, which normally provides structural integrity, is severely attenuated and disorganized.

### Clinical Features and Diagnosis
*   **Asymptomatic Presentation:** The great majority of individuals diagnosed with MVP are entirely asymptomatic.
*   **Auscultatory Findings:** Discovered incidentally by the auscultation of a characteristic **mid-systolic click**. 
    *   *Pathophysiology of click:* Caused by abrupt tension placed on the redundant valve leaflets and chordae tendineae as the valve attempts to close.
    *   This click may or may not be followed by a late systolic murmur (indicating associated valvular insufficiency).
*   **Symptomatic Presentation:** A minority of patients present with atypical, non-exertional chest pain (mimicking angina) or dyspnea, which is presumably related to valvular insufficiency.
*   **Confirmatory Test:** Diagnosis is definitively confirmed via echocardiography.

### Complications
While most patients experience no untoward effects, approximately 3% will develop one of the following serious complications. 

*Mnemonic to remember MVP Complications:* **MESA**
*   **M**itral Insufficiency: Progressive mitral regurgitation, sometimes acutely worsened by chordal rupture.
*   **E**ndocarditis: Increased risk for superimposed [[infective endocarditis]].
*   **S**troke & Systemic Embolization: Due to the dislodgment of leaflet thrombi formed on the damaged valve surfaces.
*   **A**rrhythmias: Both ventricular and atrial [[Common pre-operarive problems and management#Arrhythmias|arrhythmias]] can occur. Rarely, MVP is the only finding in cases of sudden cardiac death from fatal [[Ventricular Arrythmias#Ventricular Arrhythmias|ventricular arrhythmias]].

**Treatment:**
Symptomatic patients, or those at an increased risk for significant complications, are typically managed with valve repair surgery or valve replacement surgery.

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
