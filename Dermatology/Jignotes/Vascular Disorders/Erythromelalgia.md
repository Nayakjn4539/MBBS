---
status: pending
tags: []
subject: Dermatology
topic: Vascular Disorders
up: 161
---

# Erythromelalgia

### Definition and Overview
Erythromelalgia is a rare, life-altering neurovascular disorder characterized by episodic, intense burning pain, marked erythema, and increased skin temperature. It is a condition of abnormal neurovascular function that shares some overlapping features with [[Raynaud phenomenon]], and the two conditions can sometimes occur together. 

### Classification and Etiology
Erythromelalgia can be broadly classified into three main categories:
1. **Primary Erythromelalgia**: Occurs idiopathically without an identifiable underlying illness.
2. **Familial Erythromelalgia**: An inherited form of the disease with specific genetic mutations.
3. **Secondary Erythromelalgia**: Often seen by dermatologists as a neurologic disorder. It is heavily associated with various neurologic conditions or diseases that cause neurologic sequelae, including:
   * Peripheral neuropathy
   * Myelitis
   * [[Multiple sclerosis]]
   * Autoimmune small-fiber axonopathy
   * [[Diabetes mellitus]]

### Pathogenesis and Genetics
The pathogenesis of erythromelalgia is largely rooted in ion channel dysfunction and autoimmunity:
* **Channelopathy:** Familial and some primary cases are driven by gain-of-function mutations in the SCN9A gene, which encodes the NaV1.7 sodium channel. This mutation alters the pathologic gating properties of the channel, leading to hyperexcitability of pain-sensing neurons.
* **Autoimmunity:** In cases associated with autoimmune conditions, patients may develop autoantibodies directed against the NaV1.7 sodium channel. 

> [!warning] Diagram Alert
> Flowchart illustrating the pathogenesis of erythromelalgia, showing the SCN9A gene mutation leading to NaV1.7 sodium channel dysfunction, resulting in neuronal hyperexcitability and subsequent vasodilation/pain

### Clinical Features
* **Classic Presentation:** Patients present with a triad of intense burning pain, visible erythema, and warmth.
* **Sites of Involvement:** Most commonly affects the lower extremities, but can also involve the hands, face, and ears (often referred to as red ear syndrome).
* **Triggers:** Symptoms are frequently provoked by heat, exercise, or dependency of the limb, while cooling brings relief.

### Diagnosis
* The diagnosis is primarily clinical. 
* While a routine neurologic examination may appear normal, careful neurologic testing will reveal evidence of a small-fiber neuropathy in the majority of cases.

### Treatment and Management
Management of erythromelalgia is notoriously challenging. Because no more than 50% of patients with neuropathic-type erythromelalgia respond to any single medication, treatment must be highly individualized, and combination therapy is frequently required. 

| Modality | Specific Agents/Interventions | Clinical Notes |
| :--- | :--- | :--- |
| **Supportive & Behavioral** | Immersion in cool water, Biofeedback | Simple cooling can stop pain crises; referral to specialized clinics for [[Anaesthesia and Pain Relief#Pain Management\|pain management]] or pain rehabilitation is highly recommended. |
| **Topical Therapy** | Topical amitriptyline 1% and ketamine 0.5% gel | Extremely safe and effective option; particularly ideal for thin-skinned affected areas like the face or ears where medication penetration is optimal. |
| **Systemic Therapy** | Amitriptyline, nortriptyline, [[sertraline]], [[venlafaxine]] | Oral antidepressants are utilized to manage the neuropathic pain component. |
| | Pregabalin, [[carbamazepine]], [[gabapentin]] | Anticonvulsants; carbamazepine is sometimes combined with gabapentin for synergistic effects. |
| | [[Mexiletine]] | An oral antiarrhythmic agent; specifically chosen because it has a normalizing effect on the pathologic gating properties of the mutated NaV1.7 sodium channel. |
| **Immunomodulatory** | Intravenous immune globulin (IVIG) | Used successfully in patients whose erythromelalgia is driven by an underlying autoimmune disease. |
| **Surgical** | Neurosurgical intervention | Reserved exclusively for the most severely affected, carefully selected patients who have completely failed medical management. |

**Mnemonic for Erythromelalgia Clinical Triad & Triggers:**
Remember the word **BURN**:
* **B**urning pain (intense and neuropathic)
* **U**ncomfortable warmth (increased skin temperature)
* **R**edness (marked erythema)
* **N**europathy (associated with small-fiber neuropathy and NaV1.7 channel mutations)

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
