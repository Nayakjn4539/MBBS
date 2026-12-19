---
status: pending
tags: []
subject: Pediatrics
topic: Opthalmic Disorders
up: 484
---

# Pediatric Eye Screening

### Goals and Principles of Pediatric Eye Screening
The primary goal of pediatric eye screening is to detect visual disorders and eye diseases or their risk factors in infants and young children who are unable to articulate their visual difficulties. Early detection and treatment of potentially blinding conditions limit ocular morbidity and prevent irreversible [[blindness]]. The process aims to identify children needing referral for a comprehensive ophthalmic evaluation, confirmation of diagnosis, and appropriate medical management.

> [!warning] Diagram Alert
> Flowchart demonstrating the principles of eye health care flow with priority areas, detailing health education, primary/secondary eye care, tertiary care, and neonatal services for retinopathy of prematurity.

### Indications for Comprehensive Ophthalmic Evaluation
Children presenting with specific risk factors require referral for detailed evaluation. These indications are broadly divided into three categories:

#### 1. General Health Conditions and Systemic Diseases
*   Extreme prematurity (gestational age $\le 30$ weeks) or suspected [[retinopathy of prematurity]].
*   Intrauterine growth retardation and perinatal complications.
*   Neurological disorders and craniofacial abnormalities.
*   Juvenile rheumatoid arthritis and thyroid disease.
*   [[Diabetes mellitus]] or syndromes with known [[Phakomatoses#Ocular Manifestations|ocular manifestations]].
*   Chronic [[Common pre-operarive problems and management#Steroid Therapy|steroid therapy]] or use of medications known to affect the eyes (e.g., hydroxychloroquine).
*   Suspected child abuse.

#### 2. Family History
*   [[Retinoblastoma]], childhood cataract, or childhood glaucoma.
*   [[Refractive errors]] manifesting in early childhood.
*   Retinal dystrophy or retinal degeneration.
*   [[Strabismus]] (squint) and/or [[amblyopia]] (lazy eye).
*   [[Sickle cell disease]] or non-traumatic childhood blindness.

#### 3. Signs or Symptoms
*   Defective ocular fixation or poor visual interactions.
*   Abnormal appearance of the eyes, misalignments, head tilt, or [[nystagmus]].
*   Squinting or a tendency to close one eye.
*   Large and/or cloudy eyes. 
    *   *Mnemonic for causes of cloudy/hazy cornea:* **STUMPED** (Sclerocornea, Trauma from birth, [[Secondary Skin Lesions#Ulcer|Ulcer]], Mucopolysaccharidosis, Peters anomaly, Endothelial dystrophy/dysfunction from congenital glaucoma, and Dermoid).
*   Drooping of the eyelids ([[ptosis]]) or lumps/swelling around the eyes.
*   Persistent tearing, sticky discharge, redness, itching, or photophobia.
*   Learning disabilities or dyslexia.

### Preliminary Assessment and Environment
Gather comprehensive background information from past medical records, referral notes, and parental history. The examiner should observe the child's behavior, fixation, movement, and general awareness of the surroundings. Children should be examined in a comfortable, friendly environment, often remaining on their mother's lap. Older children can be distracted using toys or colorful pictures.

### Age-Specific [[Visual Acuity]] Assessment
A child's general mobility does not necessarily reflect their visual function, making age-appropriate visual testing essential.

*   **Infants (0-6 months):**
    *   Steady fixation and alignment usually develop in the first 4-6 weeks.
    *   Testing relies on observing if the child fixes and follows a light or target.
    *   Other methods include preferential looking, observing visual behavior (returning a smile), and evaluating the vestibulo-ocular reflex (good vision suppresses this reflex when gently spinning the child). 
    *   Visual evoked potentials can provide an objective assessment.
*   **Older Infants (7-12 months):**
    *   Assess the ability to follow and reach out for colorful objects.
    *   More objective tests include pattern-induced visual evoked response and optokinetic response (OKN) using a striped rotating drum.
*   **Toddlers (1-3 years):**
    *   Use Cardiff acuity cards or Teller acuity cards for preferential looking tests.
    *   Observe the ability to pick up small objects like candy beads.
    *   Test for unilateral visual loss by observing if the child resists closure or occlusion of one eye.
*   **Pre-School Children (3-5 years):**
    *   Assessed using picture tests and matching cards, such as Kay's pictures, tumbling E chart, or HOTV card tests.
*   **Primary School Children ($\ge$ 5 years):**
    *   Standard Snellen visual acuity chart can be utilized, employing alphabets, tumbling E symbols, or Landolt C symbols.

### Clinical Examination Components

#### 1. Ocular Motility and Alignment
*   Assess for latent strabismus or manifest strabismus using the cover test and alternate cover test. 
*   Move a target of interest or light into the 9 cardinal directions of gaze to evaluate the 6 [[extraocular muscles]].
*   Further quantification is done using prism bars.

#### 2. Other Visual Functions
*   **Colour Vision:** Tested using Ishihara plates (red-green defects), Lanthony plates (blue-yellow defects), or the City University test.
*   **Binocular Depth Perception (Stereopsis):** Tested using the Titmus fly test and Randot test (with polarized lenses) for older children, or the Lang test and Frisby test for children under 5 years.

#### 3. Refractive Error
*   Resting accommodative tone is high in children; therefore, accurate assessment of refractive error must always be performed after full cycloplegia using drops like 1% cyclopentolate or [[atropine]].
*   Measured using [[retinoscopy]] and trial lenses.

#### 4. External and Fundus Examination
*   **Anterior Segment:** Perform external examination with a torch light, assessing pupillary reactions. Digital assessment of intraocular pressure or slit-lamp biomicroscopy may be selectively used.
*   **Red Reflex Testing (Bruckner's test):** Shine a direct ophthalmoscope into both eyes simultaneously in a darkened room to detect symmetrical red reflexes; absence (leukocoria) suggests [[cataract]] or retinoblastoma.
*   **Fundus Examination:** The [[optic disc]] and [[macula]] can be evaluated with a direct ophthalmoscope through an undilated pupil. Detailed examination of the retinal periphery requires a dilated pupil (using 2.5% [[Vasopressor Agents#Phenylephrine|phenylephrine]], 0.5% tropicamide, or 1% cyclopentolate) and an indirect ophthalmoscope.
*   If the child is uncooperative and a severe pathology is suspected, examination under anesthesia may be necessary.

---

```dataviewjs
const current = dv.current();

// 1. TEMPLATE PROTECTION
if (current.file.folder.toLowerCase().includes("template")) {
    dv.paragraph("❄️ *Template View: Navigation disabled.*");
} else {
    const upValue = parseFloat(current.up);

    // 2. CHECK FOR VALID NUMBER
    if (!isNaN(upValue)) {
        
        // 3. GET SUBJECT FOLDER
        const subjectFolder = current.file.folder.split("/")[0];

        // 4. FETCH AND SORT NOTES
        const series = dv.pages(`"${subjectFolder}"`)
            .where(p => p.up !== undefined && !isNaN(parseFloat(p.up)))
            .sort(p => parseFloat(p.up), 'asc');

        // 5. FIND NEIGHBORS
        const currentIndex = series.findIndex(p => p.file.path === current.file.path);

        const prevPage = currentIndex > 0 ? series[currentIndex - 1] : null;
        const nextPage = currentIndex < series.length - 1 ? series[currentIndex + 1] : null;

        // 6. RENDER CLICKABLE LINKS (Pure Markdown)
        let nav = "---\n**";
        
        if (prevPage) {
            nav += `← [[${prevPage.file.path}|${prevPage.up}. ${prevPage.file.name}]]`;
        } else {
            nav += `⏺ Start of Subject`;
        }

        // Add spacing and a divider between the links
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
