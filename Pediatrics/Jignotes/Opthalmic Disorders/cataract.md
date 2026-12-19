---
status: pending
tags: []
subject: Pediatrics
topic: Opthalmic Disorders
up: 494
---

# cataract

### Definition
A cataract is defined as a visible lenticular opacity in the eye. In the pediatric population, it can be congenital (present at birth), developmental (appearing later during growth), or traumatic (following an episode of ocular trauma). It is one of the most critical causes of treatable visual impairment and requires urgent management to prevent irreversible sensory deprivation amblyopia.

### Etiology
The cause of most pediatric cataracts is unknown (idiopathic). However, when an etiology is identified, they are most commonly inherited in an autosomal dominant pattern, though X-linked and autosomal recessive types exist. Unilateral cataracts are usually not metabolic or genetic in origin, whereas bilateral cataracts warrant thorough systemic investigation.

**Common Causes of Pediatric Cataracts:**
*   **Genetic/Chromosomal:** Trisomy 13, Trisomy 18, and [[Chromosomal Abnormalities|Trisomy 21]] (Down syndrome).
*   **Metabolic Disorders:** Neonatal hypoglycemia, galactosaemia.
*   **Intrauterine Infections:** [[Congenital Malformations of Newborn#TORCH Infections|TORCH infections]] (e.g., [[congenital rubella syndrome]]).
*   **Syndromes:** Alport's syndrome, Lowe's syndrome.
*   **Iatrogenic/Trauma:** Direct ocular trauma, chronic use of Corticosteroids or systemic [[Common pre-operarive problems and management#Steroid Therapy|steroid therapy]].

*Mnemonic for common causes:* **"M-I-N-T"**
*   **M**etabolic (galactosaemia)
*   **I**nfections (TORCH infections)
*   **N**ucleus abnormalities/Chromosomal (Trisomy 21)
*   **T**rauma/Toxins (steroid-induced cataract)

### Morphological Classification
The onset, location, and morphology of cataracts provide essential clues regarding their etiology and the likely visual outcome post-surgery.

> [!warning] Diagram Alert
> morphological classification of pediatric cataracts showing the cross-section of a lens with anterior, lamellar, nuclear, and posterior opacities

#### 1. Anterior Cataracts
*   **Anterior polar cataract:** Presents as a small, white, discrete opacity at the center of the anterior capsule. Usually non-progressive and visually insignificant. One-third are bilateral.
*   **Anterior pyramidal cataract:** A white conical opacity at the anterior pole. Typically bilateral and not associated with systemic diseases.
*   **Anterior subcapsular cataract:** Lies immediately beneath the anterior capsule. May be idiopathic, traumatic, or associated with Alport's syndrome (which also features bilateral anterior lenticonus).

#### 2. Lamellar Cataracts
*   Occupy specific zones in the lens cortex and have spoke-like radial opacities.
*   Often progressive and visually significant, requiring surgery.
*   Bilateral cases are frequently autosomal dominant or caused by metabolic diseases like neonatal hypoglycemia and galactosaemia.

#### 3. Nuclear Cataracts
*   Located within the embryonic or fetal nucleus of the lens.
*   Can be associated with intrauterine infections (e.g., [[rubella]]) or inherited in an autosomal dominant pattern.

#### 4. Posterior Cataracts
*   **Posterior lenticonus:** Almost always unilateral and can cause severe myopia and astigmatism.
*   **[[Persistent hyperplastic primary vitreous]] (PHPV):** Caused by failure of regression of the primitive hyaloid vascular system. Sporadic, usually unilateral, and associated with microphthalmia and a retrolenticular fibrovascular membrane.
*   **Posterior subcapsular cataracts:** Often stellate or rosette-shaped, commonly secondary to trauma or steroid therapy.

### Clinical Evaluation

| Assessment Component | Key Details & Findings |
| :--- | :--- |
| **History Taking** | Ascertain onset, family history (autosomal dominant or X-linked patterns), history of trauma, or maternal infections during pregnancy. |
| **Bruckner's test** | Examination of the red reflex in a darkened room using a direct ophthalmoscope shone into both eyes simultaneously. Absence or asymmetry of the reflex (a white pupil or [[leukocoria]]) strongly indicates a cataract or [[retinoblastoma]]. |
| **Visual Significance** | Any central opacity or surrounding cortical distortion > 3 mm is considered visually significant. |
| **Laboratory Tests** | Indicated primarily for *bilateral* cataracts: Urine test for reducing substances (to rule out galactosaemia), TORCH titre, [[Syphilis\|VDRL test]], urine amino acids, serum calcium, and phosphorus. |

### Management Principles

Treatment aims to clear the visual axis as soon as possible (ideally by 6–8 weeks of age) to prevent irreversible [[amblyopia]].

#### Surgical Intervention
*   **Timing:** Surgical treatment should be performed as soon as possible after birth. Functional success is highest if operated within the first few weeks.
*   **Technique:** Removal of lens matter through an anterior capsulorhexis or a lensectomy via a posterior approach. 

#### Optical Rehabilitation
Rehabilitation of the aphakic state is critical to avoid sensory deprivation amblyopia.
*   **Children > 2 years of age:** Primary [[intraocular lens implantation]] ([[Manual Small Incision Cataract Surgery|IOL]]) is recommended. 
*   **Children < 2 years of age:** IOL implantation is generally avoided due to rapid eyeball growth and the high risk of complications like [[glaucoma]] and severe intraocular inflammation. Instead, a capsular rim is left for secondary IOL implantation later, and temporary rehabilitation is achieved via aphakic spectacles or [[contact lenses]].

#### Amblyopia Management
*   Crucial for both unilateral and bilateral cases, but especially in unilateral cataracts due to severe rivalry between the two eyes.
*   Managed via strictly monitored patching therapy (occlusion of the normal/better eye) to stimulate visual cortical development in the affected eye.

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
