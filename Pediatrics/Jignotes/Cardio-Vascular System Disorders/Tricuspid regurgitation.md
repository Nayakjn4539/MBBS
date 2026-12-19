---
status: pending
tags: []
subject: Pediatrics
topic: Cardio-Vascular System Disorders
up: 351
---

### Tricuspid Regurgitation

#### Etiology and Classification
Tricuspid regurgitation (TR) is characterized by the systolic backflow of blood from the right ventricle to the right atrium. TR is broadly classified into two categories based on its underlying mechanism:
*   **Organic TR**: Caused by direct structural involvement of the tricuspid valve. 
    *   Commonly caused by a rheumatic process; features of TR are seen in 20% to 50% of children with [[rheumatic heart disease]] in endemic regions. 
    *   Other organic causes include [[Ebstein anomaly]] (downward displacement and tethering of the tricuspid leaflets) and [[infective endocarditis]] (which can cause perforation of valve cusps).
*   **Functional TR**: Occurs secondary to [[pulmonary arterial hypertension]] or severe dilation of the right ventricle, leading to an incompetent valve without primary structural leaflet deformity.

#### Hemodynamics and Pathophysiology
*   The incompetent valve allows a systolic leak, resulting in the backflow of blood from the high-pressure right ventricle to the low-pressure right atrium.
*   This abnormal flow creates a massive volume load on both the right atrium and the right ventricle.
*   The systolic backflow under pressure is directly transmitted to the systemic venous circulation, resulting in a prominent systolic wave (V wave) in the [[jugular venous pulse]] and the liver.

> [!warning] Diagram Alert
> flowchart showing the hemodynamic consequences of tricuspid regurgitation leading to right atrial volume overload and systemic venous congestion

#### Clinical Features
**Symptoms**
*   TR itself does not have highly specific symptoms, and its presentation is often dictated by the underlying or associated conditions.
*   *Paradoxical Relief*: The onset of TR may actually relieve dyspnea to some extent in patients suffering from concurrent [[Heart Disease in Pregnancy#Mitral Stenosis|mitral stenosis]] (as the failing right heart decreases blood flow to the congested pulmonary bed).
*   Pain in the right hypochondrium due to a rapidly stretching and congested liver.
*   Fatigue and easy fatigability secondary to a decrease in systemic output.

**Physical Signs**
*   **Venous and Hepatic Signs**: 
    *   Prominent V wave in the jugular venous pulse.
    *   Enlarged, tender liver exhibiting distinct systolic pulsations.
*   **Cardiac Palpation**: In severe cases (especially when associated with mitral stenosis), marked dilatation of the right ventricle occurs. The entire anterior surface of the heart, including the cardiac apex, may be formed by the enlarged right ventricle.
*   **Auscultation**:
    *   A systolic murmur is heard over the tricuspid area.
    *   A diastolic murmur may also be present due to increased flow across the valve during diastole.
    *   **Diagnostic hallmark**: Both the systolic and diastolic murmurs at the tricuspid valve characteristically become **louder during inspiration** (due to increased venous return to the right side of the heart).

> **Mnemonic for Tricuspid Regurgitation Signs:**
> Remember **TR PAVES**:
> **T**ricuspid **R**egurgitation
> **P**ulsatile liver
> **A**mplitude of murmurs increases with inspiration
> **V** waves in the JVP
> **E**nlarged right ventricle and right atrium
> **S**ystemic output decrease (fatigue)

#### Investigations
| Investigation | Key Findings |
| :--- | :--- |
| **Electrocardiogram (ECG)** | Often reveals severe right ventricular hypertrophy and signs of right atrial enlargement. |
| **Echocardiography and Color Doppler** | The gold standard to document the defect, identify its exact nature (organic vs. functional), and accurately quantitate the severity of the regurgitation. |

#### Management
*   **Medical Management**:
    *   The use of decongestive measures (such as [[Classification and mechanism of action of diuretics|diuretics]]) is the first-line therapy to help reduce the severity of TR and manage signs of systemic congestion.
*   **Surgical Management**:
    *   Further surgical decisions are heavily dependent on the associated mitral valve lesion.
    *   Functional TR may completely and spontaneously resolve following successful interventions like a mitral valvotomy.
    *   For patients requiring open-heart surgery for mitral regurgitation or other defects, the tricuspid valve is directly inspected.
    *   If significant structural issues or annular dilation is present, a tricuspid annuloplasty or direct repair is performed.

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
