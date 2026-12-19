---
status: pending
tags: []
subject: Pediatrics
topic: Development
up: 21
---

# Vision and Hearing

### Vision and Hearing Development 

The development of the special senses, specifically [[vision]] and hearing, is a critical component of overall child development. Intact sensory pathways are mandatory for the acquisition of normal fine motor skills, speech, language, and cognitive abilities.

#### Development of Vision
A child's visual system undergoes rapid maturation during the first few years of life. At birth, the [[visual acuity]] is approximately 6/45, but it progressively matures to the adult level of 6/6 by 6 to 7 years of age. The development of normal vision relies heavily on the intact maturation of the [[optic nerve]], the fovea, and normal binocular interaction.

**Visual Milestones**
The most effective stimulus for checking visual behavior in a newborn is the primary caregiver's face. 

| Age | Visual Milestone Achieved |
| :--- | :--- |
| **Birth** | Can fixate and follow a moving person or dangling ring held 8–10 inches away up to a range of 45°. |
| **4 weeks (1 month)** | Fixates on the mother as she talks; visual following increases to 90°. |
| **6 weeks** | Binocular vision begins. |
| **12 weeks (3 months)** | Visual following extends up to 180°. |
| **3 to 4 months** | Binocular vision is well established. The infant fixates intently on an object shown to them (a phenomenon termed **"grasping with the eye"**) as if wanting to reach for the object. |
| **6 months** | Adjusts body position to follow objects of interest. |
| **1 year** | Can smoothly track and follow rapidly moving objects. |
| **6 to 7 years** | Visual acuity achieves the normal adult level of 6/6. |

> [!warning] Diagram Alert
> flowchart showing the progressive maturation of visual fields and visual acuity from birth to 7 years

**Clinical Pearls in Visual Development:**
*   **Visual Menace Reflex:** The presence of vision can be clinically tested in a young child after about 12 months of age by eliciting this reflex (blinking in response to a rapidly approaching object).
*   **Red Flags:** Poor eye contact by 8 weeks, uncoordinated eye movements beyond 3 months, or the presence of a white pupillary reflex ([[leukocoria]]) always warrant urgent referral to a pediatric ophthalmologist.
*   **[[Amblyopia]] ("Lazy Eye"):** Deficient development of the visual cortex due to impaired stimulation of the fovea in the first few years of life. It can result from [[refractive errors]], [[strabismus]], or media opacities like [[congenital cataract]].

---

#### Development of Hearing
Hearing is fundamental for normal speech and language development. Hearing impairment in infancy can lead to severe delays in expressive and receptive communication. 

**Hearing Localization Milestones**
Newborns respond to sounds by startling, blinking, crying, or quieting down. As neuromotor control improves, the infant learns to localize sound accurately in space. To properly test this clinically, the sound (e.g., a bell) should be produced quietly at a distance of 1.5 to 2 feet, completely out of the child's field of vision.

| Age | Hearing and Sound Localization Milestone |
| :--- | :--- |
| **Birth** | Responds to sounds by startling, blinking, crying, or quieting down; intact startle reflex. |
| **1 month** | Alerts to sound. |
| **3 to 4 months** | Turns the head toward the sound. |
| **5 to 6 months** | Turns the head to the side, and *then* downwards to a sound produced below the ear level. |
| **7 months** | Localizes sounds made above the level of the ears (turns side, *then* up). |
| **10 months** | Directly looks at the source of the sound diagonally. |

> **Mnemonic for Hearing Localization:**
> To remember the sequence of spatial sound localization, remember: **"S-D-U-D"** (**S**ome **D**ogs **U**nderstand **D**irections)
> *   **S**ide: 3-4 months
> *   **D**own: 5-6 months
> *   **U**p: 7 months
> *   **D**iagonal: 10 months

**Screening and Diagnosis of Hearing Impairment**
Targeted and universal screening strategies are critical to catch [[sensorineural hearing loss]] early. 
*   **The "1-3-6" Rule in Hearing Screening:** This is a vital guideline for neonatal hearing programs. 
    1.  Screen all newborns for hearing loss by **1 month** of age.
    2.  Complete secondary diagnostic testing for infants who fail the first screening by **3 months** of age.
    3.  Ensure early intervention (e.g., hearing aids, cochlear implant) by **6 months** of age to enable normal language development.
*   **Tools for Screening:** 
    *   **Automated otoacoustic emissions (OAE):** Evaluates cochlear function and can be done at any age (routine neonatal screening).
    *   **Automated auditory brainstem response (AABR):** Measures the integrity of the [[cochlea]], auditory nerve, and brainstem.
*   **Red Flags:** Lack of vocalization or babbling by 6 months, failure to orient to sound, or loss of acquired speech at any age requires immediate evaluation utilizing brainstem evoked response audiometry (BERA).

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
