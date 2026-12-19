---
status: pending
tags: []
subject: Anatomy
topic: Ear
up: 1189
---
# Tensor Tympani

### Tensor Tympani Muscle

The **tensor tympani** is a small but crucial skeletal muscle located within the middle ear cavity. It plays a vital role in the protective acoustic reflex mechanism, safeguarding the delicate structures of the Internal ear from damage caused by loud noises. 

#### Anatomical Location and Attachments
The muscle lies in a bony semicanal situated just superior to the auditory tube (pharyngotympanic or Eustachian tube). 

| Feature | Description |
| :--- | :--- |
| **Origin** | Arises from the cartilaginous part of the auditory tube and the adjoining part of the greater wing of the sphenoid bone. |
| **Course** | Travels posteriorly through its bony semicanal. Its tendon emerges, bends laterally around a bony pulley, and crosses the tympanic cavity. |
| **Insertion** | Inserts into the upper part of the handle of the Malleus. |

#### Nerve Supply
Unlike most facial and ear muscles, the tensor tympani is innervated by the **Mandibular nerve (V3)**.
* Specifically, it receives its motor supply from the **nerve to the medial pterygoid**. 
* These motor fibers pass through the [[Otic ganglion]] *without* relaying (no synapse) before reaching the muscle. 

#### Action and The Tympanic Reflex
The primary function of the tensor tympani is to **dampen excessive sound vibrations**.
* **Mechanism:** When the muscle contracts, it pulls the handle of the malleus medially.
* **Effect:** This action stretches and tightly tenses the [[Tympanic membrane]] (eardrum), which significantly reduces the amplitude of its oscillations. 
* **Reflex Pathway:** When exposed to loud noises, or immediately before speaking, a reflex contraction of both the tensor tympani and the stapedius muscles takes place. This stiffness prevents forceful, damaging vibrations from being transmitted through the ossicular chain. 

#### Embryological Development
The tensor tympani develops from the mesoderm of the **1st Pharyngeal arch** (Mandibular arch). Because it is a 1st arch derivative, it is innervated by the post-trematic nerve of that arch, which is the mandibular division of the trigeminal nerve.

---

#### 🧠 Mnemonics for Exam Preparation

To remember the muscles derived from the 1st pharyngeal arch (all supplied by the Mandibular Nerve - V3), use the mnemonic **"M.D. My TV"**:
* **M** = Muscles of **M**astication (Masseter, Temporalis, Medial & Lateral Pterygoids)
* **D** = **D**igastric (Anterior belly)
* **My** = **My**lohyoid
* **T** = **T**ensor **T**ympani
* **V** = Tensor **V**eli palatini

> [!warning] Diagram Alert
> coronal section of the middle ear showing the tensor tympani muscle running in its semicanal above the auditory tube and its tendon attaching to the handle of the malleus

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
