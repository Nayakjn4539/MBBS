---
status: pending
tags: []
subject: Ophthalmology
topic: Recent Advances And Therapeutics
up: 244
---

# Botulinum Toxin in Ophthalmology

Botulinum toxin (BTX) is a neurotoxin produced by the bacterium *Clostridium botulinum*. In ophthalmology, it is utilized as a therapeutic agent for various disorders involving ocular motility and eyelid position.

### Mechanism of Action
*   **Site of Action:** Neuromuscular Junction.
*   **Physiology:** It inhibits the release of **Acetylcholine** (ACh) from the pre-synaptic nerve terminals.
*   **Result:** It causes temporary chemical denervation and paralysis of the injected muscle (Chemodenervation).

---

### Therapeutic Indications in Ophthalmology

#### 1. Strabismus (Squint)
Botulinum toxin is used as an alternative to surgery or as an adjunct in specific types of strabismus.

*   **Paralytic Strabismus:**
    *   **Indication:** Used during the recovery period of ocular motor nerve palsy (e.g., VI nerve palsy).
    *   **Action:** Injected into the **contralateral antagonist muscle** (e.g., Medial Rectus in Lateral Rectus palsy) to weaken it.
    *   **Benefit:** Prevents contracture of the antagonist muscle while waiting for the paralyzed muscle to recover.
*   **Restrictive Strabismus:**
    *   Used in **Thyroid Eye Disease (TED)** or Dysthyroid Ophthalmopathy to address diplopia caused by muscle restriction, often as a temporary measure before definitive surgery.

#### 2. Eyelid Disorders

**A. Blepharospasm**
*   **Definition:** Involuntary, sustained, and forceful closure of eyelids (Essential Blepharospasm).
*   **Treatment:** Botulinum toxin is the **treatment of choice** for essential blepharospasm.
*   **Technique:** Injected subcutaneously over the Orbicularis Oculi muscle.
*   **Effect:** Blocks the neuromuscular junction, relieving the spasm. Effects are temporary, and repeat injections are required.

**B. Eyelid Retraction (Thyroid Eye Disease)**
*   **Pathology:** Lid retraction (Dalrymple's sign) due to overaction/fibrosis of elevators.
*   **Treatment:** Chemodenervation of the **Levator Palpebrae Superioris (LPS)** or **Muller's muscle**.
*   **Application:** Often used as a temporary measure before definitive eyelid surgery.

**C. Spastic Entropion**
*   **Pathology:** Inward turning of the eyelid due to spasm of the orbicularis muscle.
*   **Treatment:** Botulinum toxin injection into the overriding pre-septal orbicularis muscle can provide temporary relief.

**D. Protective Ptosis (Chemical Tarsorrhaphy)**
*   **Indication:** To induce temporary ptosis to protect the cornea in cases of exposure keratopathy (e.g., Facial nerve palsy/Lagophthalmos).

---

### Summary of Targets and Indications

| Indication | Target Muscle for Injection | Goal |
| :--- | :--- | :--- |
| **Essential Blepharospasm** | Orbicularis Oculi | Relieve spasm and forced closure |
| **Lid Retraction (TED)** | Levator Palpebrae Superioris / Muller's Muscle | Lower the upper eyelid |
| **Spastic Entropion** | Orbicularis Oculi (Pre-septal) | Weaken inward rotation forces |
| **Paralytic Squint** | Contralateral Antagonist EOM | Prevent muscle contracture |
| **Protective Ptosis** | Levator Palpebrae Superioris | Induce ptosis to cover cornea |

---

### Clinical Implications and Side Effects

*   **Temporary Effect:** The effect of the toxin is transient. Muscle function typically returns after a few months, necessitating repeat injections.
*   **Complications:**
    *   **Ptosis:** If the toxin spreads to the levator muscle during injections for blepharospasm.
    *   **Diplopia:** If the toxin affects extraocular muscles unintentionally.
    *   **Exposure Keratopathy:** If the blink reflex is excessively inhibited.
    *   **Lagophthalmos:** Inability to close the eye completely.

> [!warning] Diagram Alert
> Injection sites for Blepharospasm around the orbicularis oculi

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
