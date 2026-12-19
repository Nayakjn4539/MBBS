---
status: pending
tags: []
subject: Pediatrics
topic: Opthalmic Disorders
up: 492
---

# Strabismus and Ambylopia

### [[Strabismus]] (Squint)

**Definition and Pathophysiology**
Strabismus refers to a condition where the visual axes of the two eyes do not meet at the point of regard. It results from an imbalance in the function of the [[Extraocular Muscles]], causing a lack of synchronization between the motor and sensory alignment of the eyes and their resulting images in the Visual Cortex. Because the eyes do not function together, the child initially suffers from [[Diplopia]] (double vision). To adapt, the brain learns to suppress one image, which subsequently leads to the development of [[Amblyopia]] and the loss of binocularity and Stereopsis (depth perception).

**Classification**
Strabismus can be classified by its constancy, direction of deviation, and comitance (relationship to gaze position).

| Classification Category | Subtypes and Descriptions |
| :--- | :--- |
| **By Constancy** | - **Manifest (Tropia)**: The deviation is present constantly or intermittently without provocative testing. <br> - **Latent (Phoria)**: The deviation is hidden by the brain's ability to fuse images and is only brought out by dissociating the eyes (e.g., covering one eye). |
| **By Direction** | - **[[Esotropia]]**: Inward deviation. <br> - **[[Exotropia]]**: Outward deviation. <br> - **Hypertropia**: Upward deviation. <br> - **Hypotropia**: Downward deviation. |
| **By Comitance** | - **Concomitant Strabismus**: The magnitude of deviation remains similar in all positions of gaze (e.g., Congenital Esotropia). <br> - **Incomitant Strabismus**: The magnitude of deviation varies depending on the direction of gaze; typically associated with Cranial Nerve Palsy (3rd, 4th, or 6th nerves) or restrictive orbital pathology. |

> **Mnemonic: Direction of Strabismus**
> *   **E**sotropia = **E**ntering (turning in)
> *   e**X**otropia = e**X**iting (turning out)
> *   hyp**ER**tropia = **E**levated (turning up)
> *   hyp**O**tropia = l**O**w (turning down)

**Etiology and Risk Factors**
*   **Refractive errors**: Uncorrected refractive errors, particularly [[Hypermetropia]] (long-sightedness), commonly cause accommodative esotropia.
*   **Neurological/Paralytic**: Paralysis of extraocular muscles, cranial nerve palsies, or Orbital Space Occupying Lesions.
*   **Musculofascial abnormalities**: Restrictive conditions like Duane Retraction Syndrome or Brown's Syndrome.
*   **Systemic/Maternal**: Premature birth, positive family history, and other general developmental abnormalities.
*   *Red Flag*: Always check for a normal Red Reflex to exclude serious intraocular pathology presenting as a squint, such as a [[Cataract]] or [[Retinoblastoma]] (which may present as [[Leukocoria]] or a "white pupil").

**Clinical Assessment**
> [!warning] Diagram Alert
> Flowchart detailing the stepwise approach to clinical assessment of a pediatric squint, from corneal light reflection to cover and alternate cover testing

1.  **Corneal Light Reflection Test**: A bright light source (pen torch) is directed at the patient's eyes. In a normal alignment, the light reflection is centered in both pupils. In Strabismus, the reflection is displaced (outwards in convergent squints, inwards in divergent squints).
2.  **Cover Test** (Detects manifest squints/tropias): One eye is covered while the child focuses on a target. If the uncovered eye moves to take up fixation, a manifest squint is present in that eye.
3.  **Alternate Cover Test** (Detects latent squints/phorias): The cover is rapidly moved from one eye to the other to break binocular fusion. If the eye moves upon being uncovered, a latent squint is diagnosed.

---

### Amblyopia (Lazy Eye)

**Definition**
Amblyopia is a condition of subnormal vision resulting from deficient development of the visual brain. It is clinically defined as a visual acuity of two lines less than normal (or less than the fellow eye) on a visual acuity chart, with *no detectable anatomical cause* in the eye (i.e., clear media and a normal fundus). 

**Pathophysiology and the Critical Window**
Normal visual development requires clear, focused images to be formed on the Fovea of each eye from birth until about 6 to 7 years of age. Amblyogenic Factors disrupt this foveal stimulation, causing abnormal binocular interaction or sensory deprivation. The visual cortical neurons fail to develop normally, leading to visual impairment. *Crucially, these changes are potentially reversible if treated within the first decade of life but become permanent and irreversible later*. 

**Etiological Classification of Amblyopia**
1.  **Strabismic Amblyopia**: Misalignment of the visual axes causes the brain to receive conflicting images. To avoid Diplopia, the developing brain actively suppresses the image from the deviating eye.
2.  **Refractive Amblyopia (or [[Anisometropia]])**: A significant difference in the refractive power between the two eyes causes one eye to constantly receive a blurred image. The brain favors the eye with the clearer image, leading to impaired neuronal development for the blurred eye. 
3.  **Stimulus Deprivation Amblyopia**: Caused by any physical occlusion in front of the retina that blocks light and visual stimuli from reaching the fovea. Common causes include [[Congenital Cataract]], dense Corneal Opacity, or a severe [[Ptosis]]. 

> **Mnemonic: Causes of Amblyopia (SAD)**
> *   **S**trabismus (Misalignment)
> *   **A**nisometropia (Refractive asymmetry)
> *   **D**eprivation (Physical block like cataract or ptosis)

---

### Management of Strabismus and Amblyopia

Because Amblyopia is both a cause and a consequence of Strabismus, their management is heavily intertwined. Early identification and prompt initiation of therapy are vital to optimize visual outcomes.

*   **Optical Rehabilitation**: Accurate correction of any underlying Refractive Error using properly fitted Spectacles. 
*   **Removal of Visual Obstructions**: Surgical intervention for causes of stimulus deprivation (e.g., prompt extraction of a Congenital Cataract or repair of Ptosis).
*   **Patching Therapy (Occlusion Therapy)**: The mainstay treatment for Amblyopia. The better-seeing eye is patched (occluded) part-time or full-time to force the brain to utilize and develop the neural pathways of the 'lazy' amblyopic eye. *Caution: Practitioners must ensure they do not induce occlusion amblyopia in the good eye*.
*   **Vision Exercises**: Detailed visual tasks (like reading or drawing) while patched, or exercises designed to strengthen accommodative convergence and the fusional range.
*   **Surgical Realignment**: Strabismus Surgery is indicated to re-align the visual axes if non-surgical methods fail or as a primary treatment for certain deviations. It involves weakening (recession) or strengthening (resection) the appropriate Extraocular Muscles. Multiple surgeries may be required throughout childhood due to the dynamic nature of extraocular muscle balance.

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
