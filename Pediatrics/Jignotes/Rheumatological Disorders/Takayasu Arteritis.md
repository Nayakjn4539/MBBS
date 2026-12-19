---
status: pending
tags: []
subject: Pediatrics
topic: Rheumatological Disorders
up: 447
---

# Takayasu Arteritis

### **Overview and Pathophysiology**
Takayasu arteritis (TA), also known as "pulseless disease," is a rare but severe form of predominately large vessel [[vasculitis]]. It is characterized by a segmental inflammatory panarteritis that primarily affects the aorta and its major branches. 

*   **Epidemiology**: It is significantly more common in female adolescents. 
*   **Pathology**: The persistent inflammation results in progressive stenosis and the formation of aneurysms in the affected blood vessels. 
*   **Hemodynamics**: Narrowing of the aorta, its major vessels, or the development of [[Renal Artery Stenosis]] leads to severe [[systemic hypertension]] and, in some cases, [[pulmonary hypertension]]. It may also be a cause of [[aortic regurgitation]]. 

### **Clinical Manifestations**
The disease often has an insidious onset, evolving from a systemic inflammatory phase to a later pulseless/occlusive phase. 

*   **Constitutional Symptoms**: Affected patients frequently present with non-specific systemic manifestations including lethargy, [[fever]], weight loss, and early fatigue.
*   **Musculoskeletal Symptoms**: Myalgia, arthralgia, and occasionally frank [[arthritis]] can be observed during the inflammatory phase.
*   **Cardiovascular & Ischemic Features**: As vessel stenosis progresses, patients develop breathlessness, [[Common Respiratory symptoms#Dyspnea|dyspnea]], headaches, and palpitations secondary to severe systemic hypertension. 
*   **Examination Findings**:
    *   **Absent or weak pulses**: Examination of the peripheries reveals diminished or completely absent arterial pulses.
    *   **Vascular Bruits**: Auscultation over major blood vessels frequently reveals bruits over the aorta and its major branches.
    *   **Blood Pressure Discrepancies**: A significant difference in [[blood pressure]] between the upper and lower limbs or between the left and right arms is a hallmark sign.

### **Classification of Takayasu Arteritis**
TA is anatomically classified according to the specific site of vessel involvement.

| Classification Type | Anatomical Site of Involvement |
| :--- | :--- |
| **Type I** | Aortic arch |
| **Type IIa** | Ascending aorta, aortic arch, and its branches |
| **Type IIb** | Ascending aorta, aortic arch and its branches, plus the descending thoracic aorta |
| **Type III** | Descending thoracic aorta, abdominal aorta, and/or renal arteries |
| **Type IV** | Abdominal aorta and/or renal arteries |
| **Type V** | A combination of features from **Type IIb** and **Type IV** |

> [!warning] Diagram Alert
> Anatomical classification of Takayasu Arteritis showing Types I to V involving the aorta and its branches

### **Diagnostic Criteria (Childhood Takayasu Arteritis)**
The diagnosis of TA relies on specific classification criteria designed for pediatric patients.

**Mandatory Essential Criterion:**
*   Angiographic abnormalities (detected via conventional angiography, CT angiography, or MR angiography) of the aorta, its main branches, and/or pulmonary arteries.

**Plus at least ONE of the following five features:**
1.  Decreased peripheral artery pulse (or pulses) and/or claudication of the extremities.
2.  Blood pressure difference of >10 mm Hg between any of the four limbs.
3.  Presence of bruits over the aorta and/or its major branches.
4.  Systemic hypertension.
5.  Elevated acute phase reactants (an ESR (ESR) > 20 mm/hr or [[C-Reactive Protein#C-Reactive Protein|C-reactive protein]] (CRP) above the upper limit of normal).

> **Mnemonic for TA Diagnostic Criteria: APPLES**
> **A**ngiographic abnormality (Mandatory) + 
> **P**ulses decreased / claudication
> **P**ressure difference (>10 mm Hg)
> **L**aboratory markers elevated (ESR/CRP)
> **E**xtra sounds (Bruits)
> **S**ystemic hypertension

### **Investigations**
*   **Imaging**: The diagnosis is confirmed radiologically. CT angiography is the modality of choice to visualize stenosis, aneurysms, and the extent of vessel involvement. 
*   **Laboratory Tests**: Elevated acute-phase inflammatory markers (ESR and CRP) reflect ongoing active vascular inflammation. 
*   **Infectious Workup**: Children with TA often demonstrate a strongly positive tuberculin reaction (Mantoux test), which should be evaluated.

### **Management**
*   **Medical Therapy**: The core of medical management relies on [[immunosuppression]] to halt the inflammatory panarteritis and prevent further vascular damage. 
*   **Antihypertensive Therapy**: Aggressive control of systemic hypertension is critical to prevent secondary complications like heart failure.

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
