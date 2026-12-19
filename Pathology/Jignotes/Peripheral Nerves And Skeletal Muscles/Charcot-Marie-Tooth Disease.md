---
status: pending
tags: []
subject: Pathology
topic: Peripheral Nerves And Skeletal Muscles
up: 999
---

# Charcot-Marie-Tooth Disease

The provided sources do not contain any information about Charcot-Marie-Tooth (CMT) disease. Therefore, the following comprehensive overview is based entirely on external medical knowledge, which you may want to independently verify.

**Charcot-Marie-Tooth (CMT) Disease**

**Overview**
Charcot-Marie-Tooth disease, also known as Hereditary Motor and Sensory Neuropathy (HMSN), encompasses a clinically and genetically heterogeneous group of inherited disorders that affect the peripheral nervous system. It is the most common inherited peripheral neuropathy and typically presents with progressive distal muscle weakness and sensory loss.

**Classification and Genetics**
CMT is broadly divided into two main pathophysiologic categories based on nerve conduction studies and nerve pathology: demyelinating and axonal. 

*   **CMT Type 1 (Demyelinating):** This is the most common type and is inherited in an autosomal dominant pattern. It is characterized by primary pathology of the myelin sheath. The most frequent subtype, **CMT1A**, accounts for the majority of all CMT cases and is caused by a duplication of the *PMP22* (peripheral myelin protein 22) gene on chromosome 17. 
*   **CMT Type 2 (Axonal):** This type is characterized by primary axonal degeneration. The myelin sheath is largely intact, but the axon itself dies back. It is generally autosomal dominant and associated with mutations in various genes, such as *MFN2* (mitofusin 2), which regulates mitochondrial dynamics.
*   **CMTX (X-linked):** The second most common form of CMT overall. It is caused by mutations in the *GJB1* gene, which codes for connexin 32, a gap junction protein expressed in Schwann cells. 
*   **CMT Type 4:** This classification encompasses the rarer, autosomal recessive forms of CMT, which can feature either demyelinating or axonal pathology.

**Pathology and Morphology**
In the past, nerve biopsies (typically of the sural nerve) were commonly used to diagnose CMT. Though largely replaced by genetic testing today, they reveal classic histopathologic hallmarks:
*   **"Onion Bulb" Formations (CMT1):** The hallmark of demyelinating CMT is the presence of "onion bulbs" around axons. These form due to repetitive, ongoing cycles of segmental demyelination and remyelination. Proliferating Schwann cell processes and concentric layers of collagen wrap around the axon, creating a laminated structure resembling the cross-section of an onion. 
*   **Axonal Loss (CMT2):** Axonal forms display a prominent loss of myelinated axons and Wallerian degeneration, generally lacking the hyperplastic "onion bulb" Schwann cell response.
*   **Skeletal Muscle Changes:** Because the peripheral nerves fail to properly stimulate the muscles, the skeletal muscles undergo secondary denervation atrophy. Muscle biopsies would show "group atrophy" (clusters of shrunken, angulated muscle fibers) and fibrosis replacing the healthy muscle tissue.

**Clinical Features**
The clinical presentation usually begins in childhood, adolescence, or early adulthood. Because it is a length-dependent neuropathy, the longest nerves (those supplying the feet and legs) are affected first:
*   **Muscle Weakness and Wasting:** Weakness begins in the intrinsic muscles of the feet and the peroneal muscles of the lower leg. Wasting of the calf muscles combined with preserved thigh muscle bulk gives the legs a classic "stork leg" or "inverted champagne bottle" appearance. As the disease progresses, it often begins to affect the intrinsic muscles of the hands.
*   **Foot Deformities:** Due to the progressive imbalance between weak and strong muscles in the developing foot, patients classically develop *pes cavus* (abnormally high arches) and hammer toes. 
*   **Sensory Deficits:** Patients experience a gradual loss of pain, temperature, and vibratory sensation in a distal-to-proximal "stocking-glove" distribution. 
*   **Hyporeflexia/Areflexia:** Deep tendon reflexes are characteristically diminished or completely absent, frequently starting with the Achilles tendon reflex.

**Diagnosis**
*   **Clinical Evaluation:** Recognition of the classic physical phenotype alongside a detailed family pedigree.
*   **Nerve Conduction Studies (NCS) & Electromyography (EMG):** NCS is used to classify the variant. Demyelinating CMT (CMT1) shows significantly slowed nerve conduction velocities (< 38 m/s in the upper limbs). Axonal CMT (CMT2) shows normal or near-normal conduction velocities but a severely decreased amplitude of the action potentials.
*   **Genetic Testing:** The definitive diagnostic tool, utilizing targeted gene panels or whole-exome sequencing to identify the exact causative mutation (e.g., the *PMP22* duplication).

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
