---
status: pending
tags: []
subject: Anatomy
topic: Cranial Nerves
up: 1026
---
# Vagus Nerve

# Vagus Nerve (Cranial Nerve X)

The vagus nerve is the tenth cranial nerve and has the most extensive distribution of all cranial nerves, wandering through the head, neck, thorax, and abdomen. It is a mixed nerve containing both motor and sensory nerve fibers.

### Functional Components and Nuclei

The vagus nerve originates from several nuclei located in the medulla oblongata.

| Component                           | Function                       | Nucleus                            | Target Distribution                                                                                             |
| :---------------------------------- | :----------------------------- | :--------------------------------- | :-------------------------------------------------------------------------------------------------------------- |
| **Special Visceral Efferent (SVE)** | Motor                          | [[Nucleus ambiguus]]               | Striated muscles of the pharynx, soft palate, and larynx.                                                       |
| **General Visceral Efferent (GVE)** | Parasympathetic (Secretomotor) | Dorsal motor nucleus of vagus      | Smooth muscle and glands of the respiratory tract, heart, and gastrointestinal tract up to the splenic flexure. |
| **General Visceral Afferent (GVA)** | Visceral Sensory               | Nucleus tractus solitarius         | Sensation from thoracic and abdominal viscera; baroreception (aortic arch) and chemoreception (aortic bodies).  |
| **Special Visceral Afferent (SVA)** | Taste                          | Nucleus tractus solitarius         | Taste sensations from the posteriormost part of the tongue and the epiglottis.                                  |
| **General Somatic Afferent (GSA)**  | General Sensory                | Spinal nucleus of trigeminal nerve | Sensation from the auricle, external acoustic meatus, tympanic membrane, and posterior cranial fossa dura.      |

### Sensory Ganglia

The vagus nerve bears two sensory ganglia located in or just below the jugular foramen:

- **Superior (Jugular) Ganglion:** Rounded shape, associated with general somatic afferent (GSA) fibers.
- **Inferior (Nodose) Ganglion:** Cylindrical shape, associated with visceral afferent (GVA and SVA) fibers.

### Course and Relations

The vagus nerve has a long, asymmetrical pathway depending on the side of the body.

- **Intracranial Course & Exit:** The nerve emerges from the medulla oblongata in the postolivary sulcus (lateral to the olive) as a series of rootlets. It exits the cranial cavity by passing through the middle part of the Jugular foramen.
- **In the Neck:** It descends vertically within the [[Carotid sheath]], safely positioned deep between the internal jugular vein (lateral) and the internal and common carotid arteries (medial).
- **In the Thorax:**
  - _Right Vagus:_ Crosses the right subclavian artery, inclines medially behind the brachiocephalic vessels to the right side of the trachea, and descends posterior to the root of the right lung. It continues as the posterior vagal trunk.
  - _Left Vagus:_ Passes between the left common carotid and left subclavian arteries, crosses the left side of the aortic arch, and descends posterior to the root of the left lung. It continues as the anterior vagal trunk.
- **In the Abdomen:** Both trunks enter the abdomen through the esophageal opening of the diaphragm. The anterior vagal trunk supplies the stomach, liver, upper duodenum, and head of the pancreas. The posterior vagal trunk supplies the stomach, kidneys, and intestines down to the distal third of the transverse colon.

> [!warning] Diagram Alert
> Course and relations of the vagus nerve from the brainstem descending through the neck, thorax, and into the abdomen, detailing its major branches

### Major Branches in the Head and Neck

- **Meningeal Branch:** Supplies the dura mater of the posterior cranial fossa.
- **Auricular Branch (Arnold's Nerve):** Supplies the skin of the auricle, external auditory meatus, and tympanic membrane.
- **Pharyngeal Branch:** Joins the pharyngeal plexus to supply the muscles of the pharynx and soft palate.
- **Carotid Sinus Branch:** Carries visceral afferents from the carotid body and sinus.
- **Superior Laryngeal Nerve:** Divides into two functional branches:
  - _Internal Laryngeal Nerve:_ Sensory to the larynx above the vocal folds.
  - _External Laryngeal Nerve:_ Motor to the cricothyroid muscle.
- **Recurrent laryngeal nerve (RLN):** Originates differently on each side. The right RLN hooks underneath the right subclavian artery, while the left RLN hooks under the arch of the aorta. Both ascend in the tracheo-esophageal groove to supply all intrinsic muscles of the larynx (except the cricothyroid) and provide sensory coverage to the glottis and subglottis.

> **Mnemonic for Vagus Nerve Branches in the Neck:**
> **M**any **A**ngry **P**irates **C**all **S**ailors **R**ascals
> (_Meningeal, Auricular, Pharyngeal, Carotid, Superior laryngeal, Recurrent laryngeal_)

### Clinical Anatomy

- **Gag Reflex & Dysphagia:** Bilateral or severe unilateral lesions of the vagus nerve can abolish the gag reflex, leading to dysphagia (difficulty swallowing) and an absent cough reflex.
- **Deviation of the Uvula:** In the event of a unilateral vagus nerve lesion, the uvula deviates _away_ from the affected side (towards the normal side) upon phonation ("Say Ahh") due to unopposed action of the intact levator veli palatini.
- **Ear Cough Reflex:** Due to the sensory distribution of the auricular branch, irritation in the external ear canal (e.g., ear wax, syringing) can provoke a reflex cough, vomiting, or, dangerously, sudden cardiac inhibition.
- **Hoarseness of Voice:** The recurrent laryngeal nerve is exceptionally vulnerable to iatrogenic injury during thyroid gland surgeries (thyroidectomy) because of its close relationship with the inferior thyroid artery. Unilateral injury results in hoarseness and vocal cord paralysis.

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
