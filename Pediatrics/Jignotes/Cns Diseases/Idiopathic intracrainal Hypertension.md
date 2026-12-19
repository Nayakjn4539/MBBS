---
status: pending
tags: []
subject: Pediatrics
topic: Cns Diseases
up: 415
---

# Idiopathic intracrainal Hypertension

### Idiopathic Intracranial Hypertension (IIH)

**Synonyms:** Pseudotumor cerebri, Benign intracranial hypertension.

**Definition** 
Idiopathic intracranial hypertension is a neurological condition characterized by signs and symptoms of severely elevated intracranial pressure without any obvious structural cause, intracranial mass lesion, or frank hydrocephalus. It is characteristically defined by normal or reduced ventricular size and completely normal CSF chemistry.

**Epidemiology**
*   **Age and Gender**: Most commonly affects adults and adolescents, with a very strong predilection for [[Trichomoniasis#Females|females]].
*   **Body Habitus**: Demonstrates a robust association with obesity. 

**Pathophysiology**
The exact pathophysiology of the disease remains unclear. However, the proposed mechanisms driving the elevated intracranial pressure include:
*   Increased CSF production.
*   Decreased CSF absorption at the level of the arachnoid granulations.
*   Increased cerebral venous pressure.

**Risk Factors and Associated Conditions**
Though considered "idiopathic," several systemic conditions and medications are known triggers or highly associated factors:
*   **Systemic Conditions**: Obesity, underlying endocrinopathy, and [[Definition and Classification of Anemia|anemia]].
*   **Medications and Toxins**: Use of vitamin A derivatives (or hypervitaminosis A), [[tetracyclines]], steroids, and [[hormonal contraceptives]].

> **Mnemonic:** To remember the common drug associations, think of **CATS**:
> **C**ontraceptives (Hormonal)
> Vit **A** derivatives
> **T**etracyclines
> **S**teroids

**Clinical Manifestations**
The clinical presentation mirrors that of any space-occupying lesion due to the elevated pressure dynamics:
*   **Symptoms of raised ICP**: The patient typically complains of a severe headache, [[diplopia]], squint, and blurred vision.
*   **Signs**:
    *   **[[Papilledema]]**: A hallmark sign. Its presence along with visual deficits mandates immediate and prompt evaluation to prevent permanent vision loss.
    *   **Sixth cranial nerve palsy**: Often manifests as a false localizing sign due to the stretching of the abducens nerve against the clivus.
    *   **Infant presentation (rare)**: In infants with open sutures, it may present as a bulging anterior fontanel.

**Diagnosis**
The diagnosis is largely one of exclusion (ruling out secondary causes of intracranial hypertension):
*   **Neuroimaging (CT/MRI)**: Brain imaging is mandatory. It typically reveals normal or reduced ventricular size with no evidence of masses, hydrocephalus, or venous sinus thrombosis. 
*   **[[Lumbar puncture]]**: Essential for measuring the opening pressure (which will be elevated). In IIH, the CSF chemistry and cellularity must be strictly normal.
*   **Ophthalmologic Evaluation**: Critical for diagnosing and grading papilledema and charting baseline visual fields.

> [!warning] Diagram Alert
> Flowchart detailing the diagnostic algorithm for a patient presenting with symptoms of raised intracranial pressure leading to the diagnosis of idiopathic intracranial hypertension

**Management**
The primary goal of therapy is the preservation of vision and alleviation of symptoms, mainly the debilitating headaches. 
*   **Medical Therapy**:
    *   Oral [[acetazolamide]] (a carbonic anhydrase inhibitor that reduces CSF production).
    *   [[Glycerol]].
    *   Corticosteroids.
*   **Procedural and Surgical Therapy**: 
    *   **Repeated lumbar puncture**: Used occasionally to physically drain CSF and temporarily relieve pressure. 
    *   **Surgical decompression**: Indicated in refractory cases, rapid visual deterioration, or failed medical management. Procedures include optic nerve sheath decompression and shunt surgery (e.g., lumboperitoneal or ventriculoperitoneal shunting).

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
