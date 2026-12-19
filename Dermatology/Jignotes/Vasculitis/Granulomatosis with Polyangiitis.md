---
status: pending
tags: []
subject: Dermatology
topic: Vasculitis
up: 174
---

# Granulomatosis with Polyangiitis

### Granulomatosis with Polyangiitis ([[Giant Cell Arteritis|Wegener's Granulomatosis]])

Granulomatosis with Polyangiitis (GPA), historically known as Wegener's granulomatosis, is a multisystem disorder defined by a classic clinical triad: necrotizing granulomas of the upper and lower respiratory tract, a generalized necrotizing angiitis that affects small and medium-sized blood vessels, and a focal necrotizing glomerulitis. 

#### Epidemiology and Demographics
This life-threatening form of vasculitis most frequently presents in patients between 40 and 50 years of age. The disease exhibits a slight male predominance, with a male-to-female ratio of 1.3:1.

> [!warning] Diagram Alert
> illustration showing the ELK triad of granulomatosis with polyangiitis detailing upper respiratory lower respiratory and renal involvement

#### Clinical Manifestations

Patients often present with generalized constitutional symptoms, including fever, weight loss, and severe malaise. The localized clinical features are highly destructive and can be broken down by organ system.

**Classic ELK Mnemonic for GPA:**
Remember the **ELK** to recall the classic triad of organ involvement in GPA:
*   **E** = **E**NT / Upper Respiratory (Severe sinusitis, saddle-nose)
*   **L** = **L**ungs / Lower Respiratory (Cough, infiltrates)
*   **K** = **K**idneys (Glomerulonephritis)

| Organ System | Clinical Findings & Characteristics |
| :--- | :--- |
| **Upper Respiratory (ENT)** | The most common initial manifestation, occurring in 90% of patients, includes rhinorrhea, severe sinusitis, and nasal mucosal ulcerations. A diagnosis of GPA should be strongly suspected when a patient fails to respond to conventional treatment for sinusitis. Granulomatous nodules often form in the nose, larynx, or trachea, which frequently ulcerate, bleed, and can cause sinus obstruction. Severe cartilage destruction from nasal and palatal involvement can lead to a classic saddle-nose deformity. |
| **Lower Respiratory** | Parenchymal lung involvement commonly produces a cough, dyspnea, and chest pain. Radiographic evaluation reveals pulmonary infiltrates in 71% of affected patients. |
| **Oral Cavity** | Granulomas can occur in the mouth, leading to a necrotic alveolar ridge, as well as perforated ulcers on the palate and tongue. The development of hypertrophic gingivitis, clinically referred to as strawberry gums, is a highly distinctive sign. |

#### Cutaneous Findings
Skin involvement is common and occurs in approximately 45% of patients with GPA. 
*   **Nodules:** Patients may develop crops of firm, slightly tender, flesh-colored or violaceous subcutaneous nodules that frequently ulcerate. These predominantly appear along the extensor surfaces of the extremities and can be mistaken for ulcerating [[Orthopaedics/Jignotes/Joint Disorders/Rheumatoid Arthritis|rheumatoid nodules]].
*   **Vascular Eruptions:** The necrotizing angiitis often manifests in the skin as palpable purpura, petechiae, or a hemorrhagic pustular eruption. Interestingly, unlike in other forms of vasculitis, [[livedo reticularis]] is a rare finding in GPA. 
*   **Atypical Presentations:** Patients may present with large ulcerations resembling [[Adnexal Tumours|pyoderma gangrenosum]], a presentation historically labeled as "malignant pyoderma" before its reclassification as GPA. Occasionally, the disease may present with features mimicking temporal arteritis. 

#### Diagnosis
*   **Tissue Biopsy:** A biopsy of affected tissues is crucial; for example, a biopsy of the characteristic strawberry gums can be diagnostic. 
*   **Laboratory Testing:** The disease is strongly linked to specific autoantibodies. The detection of Antiproteinase 3 antineutrophil cytoplasmic antibodies (PR3-ANCA or c-ANCA) correlates closely with disease activity in Wegener's granulomatosis. Note that the use of adulterated substances, such as [[levamisole]]-contaminated cocaine, can induce a vasculopathy that mimics GPA and also produces positive PR3-ANCA titers.

#### Prognosis and Treatment
Without medical intervention, GPA is a highly fatal disease, carrying a mean survival time of only 5 months and a 90% mortality rate over 2 years. 

*   **Immunosuppressive Therapy:** The introduction of [[cyclophosphamide]] therapy has dramatically changed and improved the long-term prognosis. 
*   **Alternative and Maintenance Agents:** Contemporary management of [[Vasculitis|ANCA-associated vasculitis]] also extensively utilizes [[rituximab]], [[mycophenolate mofetil]], and [[azathioprine]] for remission induction and maintenance. 
*   **Complications:** While immunosuppression is life-saving, therapy-related adverse events are severe; these complications currently account for more deaths in the first year following diagnosis than the underlying vasculitis itself.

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
