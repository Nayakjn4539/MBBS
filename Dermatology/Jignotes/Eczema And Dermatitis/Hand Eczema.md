---
status: pending
tags: []
subject: Dermatology
topic: Eczema And Dermatitis
up: 26
---

# Hand Eczema

### Epidemiology and Significance
Hand eczema is a highly prevalent and impactful inflammatory skin condition. 
*   **Prevalence:** Approximately 10% of the population experiences at least one episode annually, and about 4% of the population is actively affected at any given time.
*   **Occupational Impact:** It represents the most common occupational skin condition, accounting for greater than 80% of all occupational dermatitides, affecting approximately 1 per 1000 workers annually.
*   **Demographics:** Women are at a notably increased risk, specifically experiencing a "spike" in incidence between ages 20 and 29 due to increased environmental exposures (e.g., childcare, housecleaning). 
*   **Risk Factors:** Tobacco smoking and alcohol consumption are *not* identified as risk factors for the development of the condition.
*   **Comorbidities:** Severe or chronic hand eczema significantly diminishes the patient's quality of life and is strongly associated with symptoms of depression.

### Etiology and Pathogenesis
The precise genetic risk factors for general hand dermatitis remain largely unknown. However, distinct genetic patterns exist within specific subgroups:
*   **Atopic Diathesis:** Adult females with a history of [[atopic dermatitis]] are highly susceptible to developing hand dermatitis.
*   **Genetic Mutations:** Atopic patients possessing the FLG null mutation often manifest a highly specific phenotypic variant. This variant is characterized by:
    *   Dorsal hand and finger dermatitis.
    *   Volar wrist involvement.
    *   Hyperlinear palms.
    *   *Sparing* or limited palmar dermatitis.

### Classification of Hand Eczema
The evaluation and management of hand eczema are frequently complicated by overlapping morphological features and uniform histological findings (chronic dermatitis) independent of the underlying cause. 

*Mnemonic to remember the 7 clinical types of Hand Eczema:* 
**A**n **I**tchy **A**nd **V**ery **H**ard **P**almar **N**uisance

*   **A**llergic: [[Allergic contact dermatitis]] (with or without an additional irritant component).
*   **I**rritant: Irritant hand dermatitis.
*   **A**topic: Atopic hand eczema (with or without an additional irritant component).
*   **V**esicular: Recurrent vesicular hand eczema (or vesiculobullous).
*   **H**yperkeratotic: Hyperkeratotic hand eczema.
*   **P**ulpitis: Pulpitis (chronic fingertip dermatitis).
*   **N**ummular: Nummular dermatitis.

### Clinical Presentations of Specific Subtypes

#### Chronic Vesiculobullous Hand Eczema (Pompholyx / Dyshidrotic Eczema)
*   **Acute Flares:** Characterized by intensely pruritic 1-2 mm deep-seated vesicles, often likened to a "sago grain appearance," most pronounced along the lateral aspects of the fingers.
*   **Chronic Phase:** Lesions evolve to become hyperkeratotic, scaling, and fissured. The classic "dyshidrosiform" vesicular pattern may only be recognizable during acute exacerbations.
*   **Distribution:** Typically bilateral and roughly symmetric.
*   **Complications:** Long-standing cases frequently lead to secondary nail dystrophy.

#### Pulpitis (Chronic Fingertip Dermatitis)
*   **Morphology:** Hyperkeratotic and fissuring eczema that primarily affects the fingertips, occasionally extending to merge with palmar eczema. Vesiculation can sometimes occur.
*   **Distribution Clues:**
    *   *Dominant hand (3 fingers):* Strongly suggests [[Acute Eczematous Dermatitis|contact dermatitis]] (either irritant or allergic) related to grasping or occupational tasks.
    *   *Nondominant hand:* Suggests exposure to food items during preparation, such as holding garlic or vegetables for cutting.

> [!warning] Diagram Alert
> flowchart distinguishing etiology of pulpitis based on dominant versus nondominant hand involvement

### Diagnostic Evaluation
A thorough clinical evaluation is critical because the clinical appearance of palmar skin eruptions can be nearly identical across different etiologies.

| Diagnostic Step | Rationale & Key Findings |
| :--- | :--- |
| **Comprehensive History** | Assess occupational exposures, household duties, hobbies, and personal/family history of atopy. |
| **Full Body Examination** | Check for signs of generalized atopic dermatitis or [[psoriasis]]. Note: Palmar/plantar psoriasis can show spongiosis histologically and closely mimic hand dermatitis. |
| **Patch Testing** | Considered **essential** and universally recommended in all patients with chronic hand eczema to prevent missing cases of allergic contact dermatitis. Testing must utilize broad screens of common allergens (e.g., shower gels, shampoos, topical medications, occupational chemicals). |

### Management and Treatment
Treatments must be practical and preserve the patient's functional ability to work in and out of the home. 

#### 1. Preventive & General Measures
*   **Occupational Counseling:** Identify individuals at high risk and counsel them to avoid high-risk occupations when possible. Implement occupation-specific strategies to improve established disease and prevent recurrence.
*   **Basic Skin Care:** Institute simple soaking and greasing regimens. Regular application of thick [[emollients]] (e.g., white petrolatum) is highly effective.

#### 2. First-Line Pharmacotherapy
*   **Topical Corticosteroids:** Once or twice-daily application of potent or superpotent Corticosteroids. Ointment vehicles are generally more effective than creams, and occlusion therapy may be necessary to enhance penetration.
*   **Symptomatic Relief:** Provide a sedating antihistamine, [[doxepin]], or [[gabapentin]] at bedtime to promote sleep and reduce nocturnal scratching.

#### 3. Management of Complications
*   **Secondary Infection:** Hand dermatitis lesions are frequently colonized with [[Staphylococcus aureus]]. If secondary staphylococcal infection is present, a course of targeted oral antibiotics is warranted.

#### 4. Refractory Disease Interventions
For patients unresponsive to standard topical regimens, escalation of therapy is required:
*   **Steroid Adjustments:** Intralesional corticosteroid therapy or short courses of systemic corticosteroids.
*   **Phototherapy:** Highly effective options include narrowband UVB (NB UVB), or bath (soak) and oral PUVA therapy.
*   **Topical Alternatives:** Addition of topical tar preparations, such as 2% crude coal tar or 20% liquor carbonis detergens (LCD), can be beneficial for stubborn plaques.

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
