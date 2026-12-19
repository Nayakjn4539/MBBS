---
status: pending
tags: []
subject: Pathology
topic: Heart
up: 428
---

# Restrictive Cardiomyopathy

**Definition**
Restrictive cardiomyopathy (RCM) is a primary myocardial disease characterized by a decrease in ventricular compliance, which restricts normal ventricular filling during diastole. This leads to profound diastolic dysfunction, whereas the systolic (contractile) function of the ventricles typically remains normal or near-normal. 

#### Etiology and Classification
RCM can occur as an idiopathic disorder or secondary to systemic infiltrative and fibrotic diseases affecting the myocardium. 

**Funny/Easy Mnemonic for Causes of RCM**: **"C-HAIRS M.E."**
*   **C** – [[Stomach - Carcinoid Syndrome|Carcinoid syndrome]] (affects right-sided heart valves and endocardium)
*   **H** – Haemochromatosis (iron overload)
*   **A** – [[Amyloidosis]] (most common overall cause)
*   **I** – Idiopathic restrictive cardiomyopathy
*   **R** – Radiation-induced fibrosis
*   **S** – [[Sarcoidosis]] / [[Scleroderma]]
*   **M** – Metastatic cancer (neoplastic infiltration)
*   **E** – Endocardial fibroelastosis / Endomyocardial fibrosis / Eosinophilic (Loeffler) endocarditis

#### Pathophysiology
> [!warning] Diagram Alert
> Flowchart demonstrating a rigid, non-compliant ventricular wall leading to impaired diastolic filling -> rising end-diastolic pressure -> retrograde congestion -> severe biatrial dilation and right heart failure

*   The underlying infiltrative or fibrotic process renders the ventricular myocardium excessively stiff and rigid.
*   This rigidity limits diastolic expansion, leading to reduced end-diastolic volume and markedly elevated ventricular end-diastolic pressure.
*   The elevated pressures are transmitted backward into the atria and venous system, leading to prominent biatrial dilation and severe systemic venous congestion.

#### Morphologic Features

**Gross Pathology**
*   **Ventricles**: The ventricular cavities are of normal size or slightly enlarged but are **not** notably dilated. 
*   **Myocardium**: The muscle wall is characteristically firm, rubbery, and non-compliant.
*   **Atria**: Pronounced biatrial dilation is the gross anatomic hallmark, occurring secondary to chronic high filling pressures and poor ventricular compliance. 

**Microscopic Pathology**
The histological features vary based on the specific underlying etiology:

| Underlying Disease | Characteristic Microscopic Findings |
| :--- | :--- |
| **Cardiac amyloidosis** | Extracellular deposition of hyaline, eosinophilic proteinaceous material in the interstitium, conduction tissue, and valves. Stains positive with **Congo red stain** and exhibits characteristic **apple-green birefringence** under polarizing microscopy. |
| **Haemochromatosis** | Deposition of excessive iron (hemosiderin) within cardiac myocytes. Confirmed using **Prussian blue stain** (Perl's stain). |
| **Sarcoidosis** | Non-caseating (naked) granulomas containing multinucleated giant cells infiltrating the myocardial interstitium. |
| **Loeffler endocarditis** | Dense endocardial fibrosis accompanied by a prominent eosinophilic infiltrate and the potential formation of mural thrombi. |

#### Special Entity Highlight: Cardiac Amyloidosis
*   May occur as part of systemic amyloidosis (e.g., AL type from [[multiple myeloma]]) or localized senile cardiac amyloidosis (associated with normal or mutant transthyretin/ATTR).
*   **Gross Appearance**: The endocardial surface (especially the left atrium) may show small, semi-translucent nodules resembling "drips of wax".
*   **Vascular & Conduction Impact**: Amyloid deposits often infiltrate the cardiac conduction system (leading to [[Common pre-operarive problems and management#Arrhythmias|arrhythmias]] or heart block) and surround small intramural coronary arteries, compressing them and inducing small-vessel myocardial ischaemia.

#### Clinical Features
*   **Right-Sided Heart Failure**: Patients predominantly present with severe systemic congestion, demonstrating elevated jugular venous pressure, [[Chronic Liver Disease|hepatomegaly]], [[ascites]], and peripheral edema.
*   **Exertional Dyspnea**: Caused by the inability to increase [[cardiac output]] adequately due to fixed ventricular volumes.
*   **Arrhythmias**: Frequently observed due to infiltrative disruption of the conduction pathways. 

#### Laboratory and Diagnostic Findings
*   **Echocardiography**: Demonstrates normal or slightly thickened ventricles, normal systolic ejection fraction, but massive biatrial enlargement and impaired diastolic relaxation.
*   **Endomyocardial biopsy**: Often the definitive diagnostic modality of choice to establish the specific aetiological pattern (e.g., detecting amyloid fibrils or iron deposits).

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
