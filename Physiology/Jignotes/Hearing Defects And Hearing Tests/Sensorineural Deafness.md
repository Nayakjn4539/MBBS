---
status: pending
tags: []
subject: Physiology
topic: Hearing Defects And Hearing Tests
up: 1476
---

# Sensorineural Deafness

### Definition
Sensorineural deafness (also known as [[sensorineural hearing loss]]) is a type of hearing impairment caused by diseases, degeneration, or damage to the [[cochlea]] (inner ear), the vestibulocochlear nerve (8th cranial nerve), or the central auditory pathways within the central nervous system. It is the most common type of [[hearing loss]] in humans. 

### Etiology and Risk Factors
The causes of sensorineural deafness can be broadly classified into acquired and genetic factors.

#### Acquired Causes
*   **[[Ototoxicity]] (Drug-induced):** Certain medications cause toxic degeneration of hair cells (especially outer hair cells) or the stria vascularis. Offending agents include:
    *   Aminoglycoside antibiotics (*streptomycin*, *kanamycin*, *gentamicin*)
    *   [[Loop diuretics]] (*furosemide*)
    *   Platinum-based chemotherapeutic agents (*cisplatin*)
    *   [[Aspirin (Acetyl Salicylic Acid)|Salicylates]] and *quinine* 
*   **[[Presbycusis]]:** Senile degeneration of hair cells and neurons secondary to the normal aging process. It typically presents as a gradual loss of sensitivity to high-frequency sounds and affects over one-third of individuals older than 75 years.
*   **Noise Exposure:** Prolonged or excessive exposure to loud noises (e.g., loud music, jet engines) damages the outer hair cells. It often begins with a loss of sensitivity for high-intensity sounds.
*   **Tumors:** [[Acoustic Neuroma and CPA Tumors|Acoustic neuroma]] (a benign tumor of the [[Leprosy|Schwann cells]] of the 8th cranial nerve) or other tumors located in the cerebellopontine angle can compress or damage auditory nerve fibers.
*   **Infections and Inflammations:** Conditions such as labyrinthitis or autoimmune disorders.
*   **[[Meniere's disease]]:** Characterized by episodic vertigo, deafness, and tinnitus, stemming from inner ear fluid imbalances.
*   **Trauma:** Fractures at the base of the skull directly impacting inner ear structures.
*   **Vascular Damage:** Infarctions or ischemia affecting the medulla or central auditory pathways.

#### Genetic Causes
Approximately 0.1% of newborns have genetic mutations leading to deafness. These mutations can be inherited in autosomal dominant, autosomal recessive, X-linked, or mitochondrial patterns.
*   **Nonsyndromic Deafness (Isolated hearing loss):**
    *   **Connexin 26 mutation:** The most common congenital cause. It prevents the normal recycling of K+ through supporting sustentacular cells.
    *   **Nonmuscle myosin mutations:** Defects in myosin-VIIa (associated with actin in hair cells), myosin-Ib (part of the "adaptation motor" adjusting tip links), and myosin-VI (essential for cilia formation).
    *   **α-tectin mutation:** Affects the major protein of the tectorial membrane.
*   **Syndromic Deafness (Associated with systemic abnormalities):**
    *   **Pendred syndrome:** Mutation in a multifunctional anion exchanger, leading to both deafness and goiter.
    *   **Long QT syndrome:** Mutation in the K+ channel protein KVLQT1. In the stria vascularis, this protein is essential for maintaining high K+ in the endolymph; its defect causes deafness along with dangerous ventricular arrhythmias.
    *   **Bartter syndrome:** Mutation in the membrane protein *barttin* can cause deafness alongside renal manifestations.

### Pathophysiology
The fundamental defect lies in the inability to convert mechanical sound waves into electrical neural action potentials, or a failure to transmit those potentials to the brain. 
*   **Ototoxic mechanism:** Drugs like [[aminoglycosides]] physically block the mechanosensitive channels in the stereocilia of hair cells, leading to cellular degeneration. 
*   **Central deafness:** Arises from lesions in the [[cochlear nuclei]] or their ascending central connections.

> [!warning] Diagram Alert
> Flowchart detailing the pathogenesis of sensorineural hearing loss from hair cell damage to failure of auditory nerve transmission

### Clinical Diagnosis & Audiometry
A clinical assessment includes physical tuning fork tests and electronic [[audiometry]] to distinguish sensorineural deafness from conductive deafness.

| Test | Normal Finding | Finding in Sensorineural Deafness |
| :--- | :--- | :--- |
| **Rinne test** | Air Conduction (AC) > Bone Conduction (BC) | **AC > BC** (Both are diminished equally, so the normal ratio is maintained) |
| **Weber test** | Sound is heard equally in both ears | **Lateralizes to the normal/better ear** (The diseased ear cannot sense the bone-conducted vibrations) |
| **Schwabach test** | Bone conduction matches a healthy examiner | **Shortened** (Patient stops hearing the vibration before a normal examiner does) |

**Audiogram Characteristics:**
*   Demonstrates a simultaneous loss in both air conduction and bone conduction.
*   **High-frequency loss:** Typically seen with damage to the base of the cochlea (common in presbycusis and certain ototoxicities).
*   **Low-frequency loss:** Can occasionally occur from excessive, prolonged exposure to very loud sounds, which can heavily damage the [[organ of Corti]].

### Treatment and Management
Sensorineural deafness is generally permanent as hair cells and auditory neurons do not spontaneously regenerate. Management focuses on amplification and neural stimulation:
*   **Hearing Aids:** Digital aids can be specifically programmed to amplify only the frequencies to which the patient has lost sensitivity. They are effective for patients with significant residual hearing.
*   **Cochlear Implants:** Utilized for severe to profound sensorineural hearing loss. These devices bypass the damaged [[cochlear hair cells]] completely and directly stimulate the remaining auditory nerve fibers with electrical impulses representing environmental sounds.

> **Mnemonic for Causes of Sensorineural Deafness: "NOISE"**
> **N** - **N**oise-induced / **N**eoplasms (*Acoustic neuroma*)
> **O** - **O**totoxins (*Aminoglycosides, loop diuretics*)
> **I** - **I**nfections / **I**mmunologic (*Meniere's, Labyrinthitis*)
> **S** - **S**enility (*Presbycusis*)
> **E** - **E**ndocrine/Genetics (*Pendred syndrome, Connexin mutations*)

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
