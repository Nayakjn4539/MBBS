---
status: pending
tags: []
subject: Pediatrics
topic: Infections And Infestations
up: 196
---

# Multi-system inflammatory disorder in children

### Multisystem Inflammatory Syndrome in Children (MIS-C)

**Multisystem inflammatory syndrome in children (MIS-C)** is a severe, life-threatening condition characterized by systemic hyperinflammation and shock, which occurs following exposure to or infection with [[COVID-19|SARS-CoV-2]] (COVID-19). It shares considerable clinical overlap with [[Kawasaki disease]] but has distinct immunological and clinical features, particularly profound cardiovascular involvement.

#### Clinical Features
The clinical presentation of MIS-C can be rapid and severe, often progressing to multiorgan failure. 

*   **Systemic Features**: 
    *   High-grade, unrelenting fever.
    *   Severe systemic hyperinflammation.
    *   Vasoplegia resulting in profound [[Postural Hypotension|hypotension]] and multiorgan dysfunction.
*   **Cardiovascular Manifestations**:
    *   **Myocardial involvement**: Severe ventricular dysfunction leading to [[cardiogenic shock]].
    *   **Coronary vessels**: Coronary artery dilation and development of giant coronary artery aneurysm.
    *   **Rhythm abnormalities**: Rhythm disorders including complete heart block and sinus node dysfunction.
    *   **Vascular**: High risk of thrombotic complications.
*   **Overlap Features**: Mucocutaneous signs similar to Kawasaki disease (e.g., rash, conjunctivitis, mucosal changes).

#### Investigations and Biomarkers
Patients with MIS-C exhibit a characteristic pattern of deranged laboratory parameters reflecting intense inflammation, coagulopathy, and cardiac injury.

| Category | Key Biomarkers and Findings |
| :--- | :--- |
| **Inflammatory Markers** | Elevated [[C-Reactive Protein#C-Reactive Protein\|C-reactive protein]] (CRP), procalcitonin (PCT), [[ESR\|erythrocyte sedimentation rate]] (ESR), [[Iron Storage\|ferritin]], and [[Cytokines\|interleukin-6]] (IL-6). |
| **Coagulation Profile** | Significantly altered coagulation with increased D-dimer and [[fibrinogen]]. |
| **Cardiac Biomarkers** | Elevated brain natriuretic peptide (BNP), creatine kinase-MB (CK-MB), and [[troponin]]. |
| **Imaging & Adjuncts** | Echocardiography (to assess ventricular ejection fraction and coronary artery caliber) and electrocardiogram (ECG). |

> [!warning] Diagram Alert
> Flowchart detailing the stepwise diagnostic workup and biomarker elevation cascade in suspected MIS-C

#### Management Protocol
Timely institution of aggressive supportive therapy and immunomodulation is often life-saving. The management approach is multipronged:

**1. Hemodynamic and Respiratory Support**
*   **Intensive Care**: Prompt admission to the pediatric intensive care unit (PICU).
*   **Vasopressor Support**: Administration of inotropes to counteract vasoplegia and cardiogenic shock.
*   **Ventilation**: Mechanical ventilation for children with impending respiratory failure or severe shock.
*   **Advanced Life Support**: Extracorporeal membranous oxygenation (ECMO) is indicated when standard measures fail to restore adequate tissue perfusion.

**2. Immunomodulation Therapy**
*   **First-line agents**: [[Immunoglobulins|Intravenous immunoglobulin]] (IVIG) used alone or in combination with steroids (e.g., high-dose methylprednisolone).
*   **Biologic drugs**: Reserved for severely ill children refractory to first-line management. Options include:
    *   Tocilizumab (IL-6 receptor antagonist)
    *   Anakinra (IL-1 receptor antagonist)
    *   [[Infliximab]] (TNF-alpha inhibitor)

**3. Anticoagulation and Antiplatelet Therapy**
*   **Indications for full anticoagulation**: Abnormal coagulation profile (e.g., D-dimer ≥3 mg/mL), documented [[thrombosis]], severe ventricular dysfunction, or presence of a giant coronary artery aneurysm.
*   **Agents used**: Unfractionated heparin or low molecular weight heparin, followed by oral [[anticoagulants]] in selected cases.
*   **Antiplatelet therapy**: Long-term antiplatelet therapy (e.g., low-dose aspirin) is indicated for children with persistent coronary artery dilation.

#### Monitoring and Follow-Up
Because recovery can be delayed and incomplete, strict and continuous outpatient follow-up is mandatory.
*   **Serial Imaging**: Regular echocardiography is required to track the resolution of ventricular dysfunction and monitor for late-onset coronary artery dilation.
*   **Electrical monitoring**: Serial electrocardiogram tracings to rule out resolving or evolving rhythm disorders.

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
