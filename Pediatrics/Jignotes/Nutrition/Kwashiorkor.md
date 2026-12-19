---
status: pending
tags: []
subject: Pediatrics
topic: Nutrition
up: 72
---

# Kwashiorkor

### Definition and Epidemiology
*   **Meaning:** The term originates from the Ga language of West Africa, meaning "the disease of the deposed child" (the child who develops the disease after being weaned with starchy gruels following the birth of a sibling). It is also referred to as meaning "red body".
*   **Age of Onset:** Typically affects children between **1 to 4 years** of age.
*   **Primary Deficit:** It is primarily a [[proteins#Protein Deficiency|protein deficiency]] accompanied by a relatively lesser calorie deficit. 

### Pathophysiology
*   Kwashiorkor is considered a **maladaptive response** (dysadaptation) to protein and calorie deprivation, unlike [[Marasmus]] which is an adapted state.
*   The severe deficiency of dietary protein leads to decreased hepatic synthesis of [[albumin]] and beta-lipoprotein.
*   The reduction in blood albumin levels lowers the plasma oncotic pressure, leading to fluid extravasation and **[[edema]]**.
*   The failure to produce adequate beta-lipoprotein results in impaired fat transport, leading to the accumulation of fat in the liver and subsequent **[[Chronic Liver Disease|hepatomegaly]]** (fatty liver).

### Clinical Features
The clinical presentation is characterized by an essential triad along with several systemic manifestations. 

#### Essential Triad
1.  **Growth retardation:** Present but often hidden due to the masking effect of tissue swelling.
2.  **Edema:** A hallmark feature. It is pitting in nature, usually starting in the legs and feet (pedal edema) and progressing to the hands, face, and potentially causing ascites. Fluid accumulation can represent 5–20% of the child's body weight.
    *   *Grades of edema:*
        *   I: Pedal edema
        *   II: Facial edema
        *   III: Paraspinal and chest edema
        *   IV: Ascites.
3.  **Mental changes:** The child is characteristically apathetic, miserable, and irritable. There is a loss of interest in the surroundings, regression of social smile, and a sad, intermittent cry.

#### Systemic Manifestations
*   **Appearance:** Children often display a **"fat sugar baby"** appearance or a "moon face" due to edema.
*   **Muscles:** Muscle wasting is always present but obscured by edema. The child is hypotonic, weak, and often unable to stand or walk.
*   **Skin Changes:** Lesions are common at sites of friction/pressure (buttocks, perineum, upper thigh).
    *   *Flaky paint dermatoses:* Hyperpigmented patches that peel off to expose raw or hypopigmented underlying skin, often resembling burn lesions.
    *   *Crazy pavement dermatoses:* Cracked lesions in flexures, groins, and buttocks that frequently become infected and ulcerated.
    *   Petechiae may also be seen over the abdomen.
*   **Hair Changes:** Hair becomes sparse, dry, easily pluckable, and loses its characteristic curls (more prominent over the temple and occipital regions).
    *   *Flag sign:* Alternate bands of hypopigmented and normally pigmented hair, reflecting intermittent periods of good and poor nutritional intake/growth spurts.
*   **Mucous Membranes:** Features include glossitis, cheilosis, angular stomatitis, and occasionally Herpes simplex stomatitis.
*   **Gastrointestinal:** Severe loss of appetite (anorexia), vomiting, and abdominal distension. Stools may be watery or semisolid, bulky, with a low pH, and may contain unabsorbed sugars.
*   **Liver:** Firm hepatomegaly occurs due to extensive fatty infiltration.
*   **Cardiovascular:** Manifestations include microcardia or cardiomegaly, tachycardia or bradycardia, hypotension, and cold, pale extremities resulting from diminished cardiac output and circulatory insufficiency.
*   **Renal:** Diminished glomerular filtration rate (GFR) and renal plasma flow. Associated with aminoaciduria and inefficient excretion of the acid load.
*   **Hematological:** Nutritional anemia is almost universally present. Bleeding and purpura can also occur.
*   **Neurological:** Tremors (known as "Kwashi shakes") may appear during the nutritional recovery phase.

*Mnemonic for Kwashiorkor features: **MEALS***
*   **M**uscle wasting / Mental changes (Apathy)
*   **E**dema
*   **A**nemia / Anorexia
*   **L**iver enlargement (Fatty liver)
*   **S**kin and Hair changes (Flaky paint, Flag sign)

### Investigations
*   **Serum Albumin:** Markedly decreased.
*   **Hemoglobin:** Normal or decreased due to associated anemia.
*   **[[Liver biopsy]]:** Shows profound fatty changes/infiltration.

### Differences between Marasmus and Kwashiorkor

| Feature | Marasmus | Kwashiorkor |
| :--- | :--- | :--- |
| **Deficit** | Severe calorie deficit | Severe protein deficiency (with relatively less calorie deficit) |
| **Age of onset** | 0–3 years | 1–4 years, |
| **Meaning of Term** | "Wasting" | "Red body" / "Deposed child", |
| **Physiological Response** | Adaptive response | Maladaptive response (Dysadaptation), |
| **Edema** | Absent | Present (Lower limbs to generalized/Ascites) |
| **Muscle Wasting** | Gross, obvious ("skin and bones") | Present, but hidden due to edema |
| **Growth Retardation** | Obvious | Hidden |
| **Facial Appearance** | "Old man" look / Monkey facies, | "Fat sugar baby" / Moon face, |
| **Mental Changes** | Apathetic but alert | Markedly irritable, apathetic |
| **Appetite** | Hungry (preserved) | Poor (anorexia) |
| **Hepatomegaly** | Absent | Present (fatty liver) |
| **Skin Changes** | Less common | Common (Flaky paint, crazy pavement dermatoses) |
| **Hair Changes** | Rare | Common (Sparse, depigmented, Flag sign) |
| **Serum Albumin** | Normal | Markedly decreased |
| **Liver Biopsy** | Normal | Fatty changes |

> [!warning] Diagram Alert
> Flowchart detailing the pathogenesis of Kwashiorkor starting from protein deficiency to the development of edema and fatty liver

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
