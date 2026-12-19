---
status: pending
tags: []
subject: Anatomy
topic: Cranial Nerves
up: 1028
---
# Hypoglossal Nerve

### Hypoglossal Nerve (Cranial Nerve XII)

The hypoglossal nerve is the 12th cranial nerve. It is a purely motor nerve composed exclusively of General Somatic Efferent (GSE) fibers. It serves as the primary motor nerve of the tongue, controlling its shape and movement for vital functions such as speech, mastication, and deglutition. 

#### 1. Nucleus and Origin
*   **Hypoglossal Nucleus:** The nerve originates from the hypoglossal nucleus, an elongated column of motor neurons located in the [[Medulla oblongata]]. 
*   **Location:** It lies near the midline, deep to the hypoglossal triangle in the floor of the fourth ventricle. 
*   **Emergence:** The nerve fibers course anteriorly through the medulla and emerge as a series of 10 to 15 rootlets in the anterolateral sulcus, which is the groove located between the **pyramid** and the **olive**.

> [!warning] Diagram Alert
> cross section of the medulla oblongata showing the hypoglossal nucleus and the emergence of rootlets between the pyramid and the olive

#### 2. Course and Relations
The course of the hypoglossal nerve is extensive and can be divided into intracranial, cranial, and extracranial segments. 

**Intracranial and Cranial Course:**
1.  The rootlets unite to form the main trunk of the nerve in the posterior cranial fossa.
2.  It pierces the dura mater and exits the skull through the Hypoglossal canal (anterior condylar canal) in the occipital bone.

**Extracranial Course (Neck):**
1.  Immediately upon exiting the skull, the nerve lies deep to the internal jugular vein (IJV).
2.  It spirals downwards and laterally, passing *between* the internal jugular vein and the internal carotid artery (ICA), lying anterior to the vagus nerve (CN X).
3.  It descends to the lower border of the posterior belly of the digastric muscle, where it hooks around the occipital artery (specifically its inferior sternocleidomastoid branch).
4.  It courses forward, crossing superficial to the internal and external carotid arteries and the loop of the lingual artery.
5.  It passes deep to the posterior belly of the digastric and the stylohyoid muscles.
6.  Finally, it runs anteriorly resting on the superficial (lateral) surface of the hyoglossus muscle, passing deep to the mylohyoid muscle to enter the substance of the tongue.

> [!warning] Diagram Alert
> course and relations of the hypoglossal nerve in the anterior triangle of the neck

#### 3. Branches and Distribution
The branches of the hypoglossal nerve can be functionally divided into two groups: its *true* hypoglossal fibers, and the *hitchhiking* fibers from the first cervical spinal nerve (C1).

| Fiber Origin | Branch Name | Structures Supplied |
| :--- | :--- | :--- |
| **CN XII (True Fibers)** | Muscular branches to Intrinsic Muscles | Superior longitudinal, inferior longitudinal, transverse, and vertical muscles of the tongue. |
| **CN XII (True Fibers)** | Muscular branches to Extrinsic Muscles | Genioglossus, hyoglossus, and styloglossus muscles. |
| **C1 Spinal Nerve (Hitchhiking)** | Meningeal branch | Sensory supply to the dura mater in the posterior cranial fossa. |
| **C1 Spinal Nerve (Hitchhiking)** | Superior root of [[Ansa cervicalis]] (Descendens hypoglossi) | Descends to supply the superior belly of the omohyoid, the sternohyoid, and the sternothyroid muscles. |
| **C1 Spinal Nerve (Hitchhiking)** | Nerve to Thyrohyoid | Thyrohyoid muscle. |
| **C1 Spinal Nerve (Hitchhiking)** | Nerve to Geniohyoid | Geniohyoid muscle. |

*Note:* The **palatoglossus** is the *only* extrinsic muscle of the tongue NOT supplied by the hypoglossal nerve. It is innervated by the cranial root of the accessory nerve (CN XI) via the vagus nerve (pharyngeal plexus).

> **Mnemonic:** To remember the tongue muscle exception, think: *"Palatoglossus is a **Pal** of the Vagus nerve."*

#### 4. Clinical Anatomy and Testing
The integrity of the hypoglossal nerve is evaluated clinically by asking the patient to stick their tongue straight out. 

**Types of Lesions:**

*   **Lower Motor Neuron (LMN) Lesion (Nerve damage):**
    *   *Features:* Flaccid paralysis, severe atrophy, and fasciculations (twitching) on the affected side of the tongue.
    *   *Protrusion Test:* The tongue deviates *towards* the paralyzed side. This occurs because the intact contralateral [[Genioglossus muscle]] pushes the tongue forward and medially unopposed. 
*   **Upper Motor Neuron (UMN) Lesion (Supranuclear damage):**
    *   *Features:* Spastic paralysis, no significant atrophy, sluggish movements, and defective speech (dysarthria).
    *   *Protrusion Test:* The tongue deviates *away* from the side of the cortical lesion. This is because the genioglossus receives crossed corticonuclear fibers from the motor cortex.

**Vascular Syndrome involving CN XII:**

| Clinical Syndrome | Vascular Cause | Neurological Deficits |
| :--- | :--- | :--- |
| Medial medullary syndrome (Dejerine Syndrome) | Thrombosis of the anterior spinal artery (or vertebral artery branches) | 1. Ipsilateral CN XII palsy (tongue deviates to the lesion side). <br> 2. Contralateral hemiplegia (pyramidal tract damage). <br> 3. Contralateral loss of conscious proprioception, vibration, and fine touch (medial lemniscus damage). |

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
