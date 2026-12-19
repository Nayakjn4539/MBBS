---
status: pending
tags: []
subject: Psychiatry
topic: Substance Use
up: 186
---

# Wernicke-Korsakoff Syndrome

# Wernicke-Korsakoff Syndrome (WKS)

**Wernicke-Korsakoff Syndrome** is a devastating neuropsychiatric condition comprising two distinct but overlapping phases: an acute, potentially reversible phase known as **Wernicke's Encephalopathy (WE)**, and a chronic, largely irreversible phase known as **Korsakoff's Syndrome (KS)** (or Korsakoff Psychosis). 

## Pathophysiology and Aetiology

*   **Primary Cause**: The syndrome is caused by a severe deficiency of **Thiamine (Vitamin B1)**. 
*   **Underlying Triggers**: The most common etiology is chronic alcohol dependence (alcoholism), which leads to poor nutritional intake, impaired gastrointestinal absorption, and reduced hepatic storage of thiamine. Other causes include conditions of severe malnutrition such as starvation, hyperemesis gravidarum, prolonged intravenous (IV) hyperalimentation without vitamin supplementation, hemodialysis, and gastric plication or bariatric surgeries.
*   **Mechanism**: Thiamine is a crucial cofactor for several key enzymes involved in glucose and lipid metabolism (e.g., transketolase, pyruvate dehydrogenase, and alpha-ketoglutarate dehydrogenase). Its deficiency leads to a failure in diffuse cerebral glucose utilization, widespread mitochondrial damage, and glutamate-mediated excitotoxicity. 
*   **Neuropathology**: Lesions typically present as symmetrical neuronal degeneration, hyperplasia of small blood vessels, and petechial hemorrhages. The key affected anatomical areas include the **mammillary bodies**, **dorsomedial nuclei of the thalamus**, hypothalamus, periaqueductal gray matter, midbrain, pons, medulla, fornix, and cerebellum.

## Wernicke's Encephalopathy (The Acute Phase)

Wernicke's Encephalopathy is an acute, life-threatening neurological emergency. It often has a precipitous onset, sometimes following a period of persistent vomiting or a heavy binge of drinking. 

**Clinical Features (The Classic Triad)**
To easily remember the classic triad, use the mnemonic **GOA**:
*   **G** - **Global Confusion**: Patients present with a clouded sensorium, profound disorientation, apathy, and severe distractibility. They often exhibit higher mental function disturbances.
*   **O** - **Ophthalmoplegia / Ocular Signs**: This is often the most highly specific sign. Manifestations include horizontal and vertical coarse nystagmus, bilateral external rectus (lateral rectus) paralysis, conjugate gaze palsies, anisocoria (unequal pupils), and a sluggish pupillary light reflex. 
*   **A** - **Ataxia**: Primarily a truncal and gait ataxia. The patient typically has a wide-based, unsteady stance and gait, making walking difficult or impossible without support.

*Clinical Pearl: Only about one-third of patients present with the complete classic triad, meaning a high index of clinical suspicion is required for any malnourished or alcoholic patient presenting with confusion*. *Peripheral neuropathy and severe malnutrition frequently coexist with these signs*.

## Korsakoff's Syndrome (The Chronic Phase)

If Wernicke's Encephalopathy is left untreated, approximately 85% of cases will progress to Korsakoff's Syndrome. This phase is characterized by a severe, persistent amnestic disorder in a patient who is otherwise alert and responsive, with a clear sensorium. 

**Core Clinical Features**
*   **Anterograde Amnesia**: A profound inability to encode, form, and retain *new* memories. This short-term memory impairment is incredibly severe and completely out of proportion to other cognitive domains.
*   **Retrograde Amnesia**: Loss of previously learned material or events. This typically presents with a temporal gradient, meaning recent memories are lost much more than distant or remote childhood memories.
*   **Confabulation**: A fascinating clinical sign where the patient unconsciously fills in memory gaps with imaginary, fabricated, or false events. The patient is not intentionally lying; rather, they lack insight into their deficit and are attempting to cover their profound memory loss. 
*   **Personality Changes**: Patients often develop frontal lobe-like personality changes, manifesting as profound apathy, passivity, loss of initiative, diminished spontaneity, and a striking lack of concern for their own condition.
*   **Preserved Functions**: Immediate memory (e.g., repeating a string of digits) and implicit/procedural memory (e.g., riding a bike) usually remain intact. 

## Differential Diagnosis

Wernicke-Korsakoff Syndrome must be differentiated from other acute and chronic neuropsychiatric conditions.

| Feature | Wernicke's Encephalopathy | Delirium Tremens (DTs) | Alzheimer's Dementia |
| --- | --- | --- | --- |
| **Onset** | Acute/Precipitous | Acute (usually 3-5 days post-alcohol cessation) | Insidious and gradual |
| **Consciousness** | Clouded/Confused | Severely altered with prominent and rapid fluctuations | Clear (until very late stages) |
| **Memory Deficit** | Global confusion | Poor attention limits registration of memory | Impaired encoding, retrieval, and semantic memory |
| **Hallucinations** | Rare | Extremely common (vivid visual/tactile, e.g., insects) | Rare in early stages |
| **Autonomic Signs** | Hypotension, hypothermia possible | Severe hyperactivity (tachycardia, hypertension, diaphoresis) | Normal |
| **Neurological Signs**| Ophthalmoplegia, prominent ataxia | Tremors (coarse), seizures possible | Normal motor exam until late disease |

## Management and Treatment

**Acute Phase (Wernicke's Encephalopathy)**
*   **Medical Emergency**: WE is a reversible medical emergency requiring immediate, aggressive intervention.
*   **Parenteral Thiamine**: The absolute cornerstone of treatment is high-dose Thiamine (Vitamin B1). It must be administered intravenously (IV) or intramuscularly (IM) because oral absorption is highly erratic and insufficient in chronic alcoholics. 
*   **Dosing Guidelines**: Administer 100 mg to 500 mg IV or IM, two to three times daily for 3 to 5 days. This should be followed by long-term oral maintenance (e.g., 100 mg PO daily for months) once the acute phase resolves.
*   **The Glucose-Thiamine Rule**: **NEVER** administer IV glucose or dextrose solutions before giving thiamine. Glucose metabolism rapidly consumes the brain's remaining thiamine stores. Administering a carbohydrate load first can acutely precipitate or irreversibly worsen Wernicke's Encephalopathy. If IV fluids containing glucose are required, always infuse the 100 mg of thiamine first or simultaneously within the fluid.

**Chronic Phase (Korsakoff's Syndrome)**
*   **Prognosis is Guarded**: Unlike the acute phase, Korsakoff's Syndrome is largely irreversible. Only about 20% to 25% of patients recover completely, while approximately 25% show absolutely no improvement despite aggressive treatment, often requiring long-term institutional or respite care.
*   **Maintenance**: Continue oral thiamine (100 mg bid/tid) for 3 to 12 months, combined with overall nutritional support, hydration, and a full vitamin B complex.
*   **Rehabilitation**: Cognitive and supportive rehabilitation focusing on memory aids and highly structured environments is crucial for long-term management.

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
