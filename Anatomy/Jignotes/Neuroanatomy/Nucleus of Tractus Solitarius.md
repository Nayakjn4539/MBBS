---
status: pending
tags: []
subject: Anatomy
topic: Neuroanatomy
up: 974
---
# Nucleus of Tractus Solitarius

### Location and Topography

The Nucleus of Tractus Solitarius (NTS) is a purely sensory column of grey matter embedded deep within the reticular formation of the [[Medulla oblongata]]. Topographically, it extends throughout the length of the medulla. In the open part of the medulla, it is situated ventrolateral to the dorsal nucleus of the vagus, lying just beneath the floor of the fourth ventricle.

> [!warning] Diagram Alert
> transverse section of the medulla oblongata showing the location of the nucleus of tractus solitarius relative to the dorsal vagal nucleus and the floor of the fourth ventricle

### Functional Columns and Modalities

The NTS serves as the principal visceral sensory relay station within the brainstem. It receives two primary functional modalities:

1.  **Special visceral afferent (SVA):** Located primarily in the upper (rostral) part of the nucleus, often called the _gustatory nucleus_. It is entirely responsible for receiving and processing the special sensation of taste.
2.  **General Visceral Afferent (GVA):** Located in the lower (caudal) part of the nucleus. It processes general visceral sensations from the mucous membranes of the respiratory and digestive tracts, as well as baroreceptor and chemoreceptor signals from major blood vessels.

### Afferent Connections

The NTS serves as a common sensory nucleus for three cranial nerves: **Facial (CN VII)**, **Glossopharyngeal (CN IX)**, and **[[Vagus nerve]] (CN X)**.

| Cranial Nerve                      | Modality      | Anatomical Area Supplied                                                                                 |
| :--------------------------------- | :------------ | :------------------------------------------------------------------------------------------------------- |
| **Facial Nerve (CN VII)**          | SVA (Taste)   | Anterior two-thirds of the tongue and palate (via chorda tympani and greater petrosal nerve).            |
| **Glossopharyngeal Nerve (CN IX)** | SVA (Taste)   | Posterior one-third of the tongue, including the circumvallate papillae.                                 |
|                                    | GVA (General) | Posterior one-third of the tongue, tonsil, soft palate, pharynx, Carotid sinus, and carotid body.    |
| **Vagus Nerve (CN X)**             | SVA (Taste)   | Posterior-most part of the tongue (vallecula) and epiglottis.                                            |
|                                    | GVA (General) | Pharynx, larynx, trachea, esophagus, heart, lungs, foregut, and midgut (thoracic and abdominal viscera). |

_Mnemonic to remember the cranial nerves feeding into the NTS:_
**NTS = N**erves **T**asting **S**weetly (**VII, IX, X**).
_Alternatively, reverse the letters of **NTS** to **SNT**:_ **S**even, **N**ine, **T**en!

### Key Functions

- **Taste Perception:** Relays gustatory information to the thalamus (ventral posteromedial nucleus) and eventually to the sensory cortex for the conscious appreciation of taste.
- **Cardiovascular Reflexes:** Receives blood pressure and blood chemistry information from the carotid sinus (CN IX), carotid body (CN IX), aortic arch, and aortic bodies (CN X) to reflexively regulate heart rate and vasomotor tone.
- **Respiratory Reflexes:** Utilizes GVA inputs from the respiratory tract (CN X) to mediate reflexes such as coughing and the regulation of respiratory rate.
- **Gastrointestinal Reflexes:** Integrates sensory inputs from the foregut and midgut to trigger reflexes like vomiting, swallowing, and gastric motility.

### Clinical Anatomy

- **Lesions of the NTS:** Unilateral or bilateral damage to the upper part of the nucleus results in **ageusia** (loss of taste sensation) on the corresponding side(s) of the tongue and palate.
- **Loss of Visceral Reflexes:** Damage to the lower portion can abolish the afferent limb of the gag reflex (loss of sensation to the posterior pharynx) and severely disrupt autonomic cardiorespiratory stability.
- **Lateral Medullary (Wallenberg) Syndrome:** Caused by thrombosis of the posterior inferior cerebellar artery (PICA) or vertebral artery. Ischemia to the lateral medulla often damages the NTS along with the nucleus ambiguus, spinal nucleus of the trigeminal nerve, and descending sympathetic fibers. This results in an ipsilateral loss of taste, severe dysphagia, absent gag reflex, and autonomic dysfunction (Horner's syndrome).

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
