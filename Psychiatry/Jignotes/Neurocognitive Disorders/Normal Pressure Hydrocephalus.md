---
status: pending
tags: []
subject: Psychiatry
topic: Neurocognitive Disorders
up: 102
---

# Normal Pressure Hydrocephalus

# Normal Pressure Hydrocephalus (NPH)

**Normal Pressure Hydrocephalus (NPH)** is a highly significant neurocognitive disorder because it is one of the few potentially reversible causes of dementia. 

## Pathophysiology and Etiology
NPH is fundamentally a disorder of cerebrospinal fluid (CSF) drainage. In this condition, the intracranial pressure does not continue to rise continuously as it does in acute hydrocephalus; instead, it stabilizes at the upper end of the normal pressure range. 

Because the fluid cannot drain effectively, the cerebral ventricles dilate. These pathologically dilated ventricles exert outward physical pressure on the adjacent brain parenchyma, most notably the frontal lobes and their descending subcortical white matter tracts. 

*   **Primary/Idiopathic NPH**: Arises without a clear precipitating event, typically affecting older adults.
*   **Secondary NPH**: Develops following events that scar the arachnoid granulations and impair CSF resorption, such as a prior head injury, encephalitis, subarachnoid hemorrhage, or meningitis.

## Clinical Presentation: The Classic Triad
The clinical hallmark of NPH is a classic triad of symptoms. 

*Mnemonic to easily remember the NPH Triad:* **Wacky, Wobbly, and Wet**

1. **Gait Disturbance ("Wobbly")**
*   This is almost uniformly present and is classically the earliest and most prominent symptom to appear.
*   The gait is often described as *apraxic, shuffling, or magnetic*.
*   Patients walk as if their feet are glued to the floor, exhibiting short steps and a wide base, which can mimic Parkinsonian disorders.

2. **Cognitive Impairment / Dementia ("Wacky")**
*   Presents typically as a subcortical dementia characterized by extreme psychomotor slowing.
*   Patients exhibit executive dysfunction, apathy, and memory impairment.
*   In its clinical presentation, the dementia of NPH may be nearly indistinguishable from Alzheimer's disease.

3. **Urinary Incontinence ("Wet")**
*   Urinary sphincter disturbances develop due to disrupted frontal lobe inhibitory control over the bladder.
*   This initially presents as urinary urgency and frequency, eventually progressing to full urinary incontinence.

## Diagnostic Evaluation
Prompt recognition is crucial because early intervention prevents permanent neuronal damage. 

| Diagnostic Tool | Key Findings & Clinical Significance |
| :--- | :--- |
| **Neuroimaging (CT or MRI)** | <ul><li>Readily visualizes pathologically dilated cerebral ventricles (ventriculomegaly).</li><br><li>Ventricular dilation is usually out of proportion to cerebral atrophy (sulcal widening).</li><br><li>Essential to rule out other space-occupying lesions or strokes.</li></ul> |
| **Neuropsychological Testing** | <ul><li>Identifies subcortical dementia patterns.</li><br><li>Demonstrates pronounced psychomotor slowing and executive dysfunction rather than primary cortical aphasia or agnosia.</li></ul> |
| **High-Volume CSF Tap (Tap Test)** | <ul><li>A large volume of CSF (30-50 cc) is removed via lumbar puncture.</li><br><li>Dramatic improvement in gait and cognition shortly after fluid removal strongly predicts a positive response to surgical shunting.</li></ul> |

## Differential Diagnosis
Differentiating NPH from other neurocognitive disorders requires careful attention to the timeline and nature of symptoms. 

| Disorder | Differentiating Features from NPH |
| :--- | :--- |
| **Alzheimer's Disease** | <ul><li>Cognitive decline (memory loss) is the primary and earliest symptom, whereas gait changes occur late.</li><br><li>Neuroimaging shows global cortical atrophy rather than isolated ventriculomegaly.</li></ul> |
| **Parkinson's Disease Dementia** | <ul><li>Presents with resting tremor, rigidity, and bradykinesia that typically respond to levodopa.</li><br><li>Dementia generally develops late in the disease course.</li></ul> |
| **Frontotemporal Dementia** | <ul><li>Presents with profound early personality changes, disinhibition, or aphasia.</li><br><li>Lacks the characteristic magnetic gait and incontinence triad initially.</li></ul> |

## Management and Treatment
NPH is highly significant in psychiatry and neurology because it represents a fully **treatable** neurocognitive disorder. 

*   **Surgical Shunting**: The definitive treatment is the surgical placement of a cerebrospinal fluid shunt (most commonly a ventriculoperitoneal or VP shunt) to continuously drain excess fluid.
*   **Prognosis and Reversibility**: Relief of the increased CSF pressure through shunting can completely restore both gait and mental functioning. Symptom regression and cognitive recovery are highly possible following appropriate and prompt treatment. 
*   **Clinical Pearl**: Gait dysfunction tends to be the most responsive symptom to shunting, whereas long-standing cognitive deficits may be less reversible if treatment is delayed. Early identification is therefore imperative.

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
