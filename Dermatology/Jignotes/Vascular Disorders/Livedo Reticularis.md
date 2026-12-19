---
status: pending
tags: []
subject: Dermatology
topic: Vascular Disorders
up: 162
---


# LIVEDO RETICULARIS & LIVEDO RACEMOSA

### Definition & Pathophysiology
Livedo reticularis is a physical exam finding characterized by a reticular (net-like), mottled, cyanotic (red-blue) discoloration of the skin. It occurs due to altered cutaneous blood flow, which leads to the pooling of deoxygenated blood within the cutaneous venous plexuses. The underlying pathology generally falls into three categories: [[vasculitis]] (primary vessel wall inflammation causing secondary thrombosis), vasculopathy (primary thrombosis and occlusion), or vascular emboli.

> [!warning] Diagram Alert
> A flowchart demonstrating the pathogenesis of livedo reticularis comparing the pathways of vasculitis (inflammation -> thrombosis) versus vasculopathy (hypercoagulable state -> thrombosis -> secondary inflammation) leading to impaired cutaneous blood flow and cyanotic mottling.

---

### Classification
Livedo is broadly classified into physiologic, primary, and secondary (pathologic) forms. 

*   **Physiological Livedo Reticularis (Cutis Marmorata):** A transient, diffuse, and symmetric mottling evoked by cold exposure that resolves completely upon rewarming. It represents a reversible vasospasm and is most common in infants and young women.
*   **Primary/Idiopathic Livedo Reticularis:** Persistent but benign. It is not associated with underlying systemic disease.
*   **Secondary Livedo / Livedo Racemosa:** Fixed, persistent, widespread, and typically composed of irregular, broken circular segments (non-closed rings). It does not resolve with warming and is highly indicative of significant underlying systemic disease.

---

### Etiology of Secondary Livedo Racemosa
When a patient presents with fixed, non-resolving livedo (especially livedo racemosa), a broad differential diagnosis must be evaluated.

| Category | Associated Conditions & Clinical Pearls |
| :--- | :--- |
| **Connective Tissue Diseases** | [[Systemic lupus erythematosus]] (SLE), [[dermatomyositis]], [[Orthopaedics/Jignotes/Joint Disorders/Rheumatoid Arthritis]], [[Sjögren syndrome]], [[systemic sclerosis]]. |
| **Vasculitis** | [[Polyarteritis nodosa]] (PAN), cutaneous polyarteritis nodosa (CPAN), [[microscopic polyangiitis]] (MPA) (livedo is seen in up to 2/3 of MPA patients with skin lesions), [[Giant Cell Arteritis\|Wegener's granulomatosis]]. |
| **Thrombotic / Vasculopathy** | [[Antiphospholipid antibody syndrome]] (APS), type I cryoglobulinemia, [[Thrombotic Thrombocytopenic Purpura]] (TTP), [[hemolytic uremic syndrome]] (HUS), disseminated intravascular coagulation (DIC), factor V Leiden mutation, cryofibrinogenemia. |
| **Embolic Diseases** | **Cholesterol emboli:** Typically occurs in older men with severe atherosclerosis (e.g., abdominal aorta) following vascular surgery or left-sided heart catheterization (occurs in ~1%). Presents with dependent livedo, blue toes, [[Hemorrhagic Disorders\|purpura]], [[acute renal failure]] (up to 75%), and [[Pulmonary Eosinophilia\|eosinophilia]] (80%). |
| **Neurologic Disorders** | Brain injury, [[multiple sclerosis]], [[poliomyelitis]], [[Parkinson's disease]]. Altered innervation leads to localized changes in skin blood flow. |
| **Metabolic / Systemic** | Oxalosis (deposition of oxalate crystals in blood vessel walls), [[calciphylaxis]] (calcium deposits in vessels), [[Graves Disease\|Graves' disease]], atrial myxoma. |
| **Infections** | [[Syphilis]], [[Tuberculosis]] (vascular-based tuberculid), [[Hepatitis C]]. |

#### Drug-Induced Livedo Reticularis
Several medications are classically implicated in causing livedo:
*   **[[Amantadine]]** (Classic and most common).
*   **[[Minocycline]]** (Important: Can be a marker for the development of a p-ANCA positive vasculitis).
*   **Pharmacology/Jignotes/Cvs-Antiarrythmic Drugs/Quinidine / [[Quinine]]** (Causes a photosensitivity reaction that appears livedoid, but biopsy shows interface dermatitis).
*   **[[Heparin]]** (Can be associated with heparin-induced thrombocytopenia / HIT antibodies).
*   **[[Gemcitabine]], Interferon-beta, Bismuth.**

**Mnemonic to remember major drug causes:**
**"A M H Q"** (*A Mottled Hue Quickly*)
**A** - Amantadine
**M** - Minocycline
**H** - Heparin
**Q** - Quinidine/Quinine

---

### Important Associated Syndromes
*   **[[Sneddon syndrome]]:** Characterized by the triad of livedo racemosa and cerebrovascular infarcts (strokes). Typically occurs in young to middle-aged women. Often associated with antiphospholipid antibodies (up to 85% of patients) and may overlap with SLE. Prognosis is generally poor. Headache or "migraine" may be the initial presenting symptom.
*   **Moyamoya disease:** A rare, chronic cerebrovascular occlusive condition causing progressive stenosis of the arteries in the circle of Willis. Patients present with ischemic strokes or cerebral hemorrhages. May be associated with factor V Leiden mutation.
*   **Divry-van Bogaert syndrome:** Characterized by livedo racemosa, seizures, and significant CNS disease. Believed to be related to Moyamoya or Sneddon syndrome.

---

### Diagnostic Evaluation
1. **Clinical Assessment:** Differentiate between temperature-dependent complete rings (benign/physiologic) versus fixed, broken rings (pathologic). Note any associated ulcerations, purpura, or [[Cyanosis in newborn|cyanosis]].
2. **Systemic Workup:** Check for underlying causes. Initial screening should include CBC, basic metabolic panel, urinalysis, streptococcal throat culture, [[Rheumatic Fever|ASO titer]], [[hepatitis B]] and hepatitis C serologies, antinuclear antibodies (ANA), and rheumatoid factor (RF). Depending on the clinical picture, add ANCA, cryoglobulins, antiphospholipid antibodies, serum protein electrophoresis, and serum complements.
3. **Skin Biopsy:**
    *   *Technique:* A deep punch or incisional/wedge biopsy must be performed to reach the deep dermis and subcutaneous fat. Standard shallow biopsies will miss the affected medium-sized vessels. Multiple biopsies or step sections may be required as vascular involvement is often focal.
    *   *Interpretation:* Essential to differentiate between true vasculitis (inflammatory cell infiltration into the vessel wall with leukocytoclasis) versus vasculopathy (hyalinized, thickened vessels with focal thrombosis and fibrin deposition, lacking true primary inflammation). 
    *   *Special finding:* In suspected cholesterol emboli, frozen-section evaluation using polarized microscopy is highly sensitive for identifying characteristic cholesterol clefts within thrombi.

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
