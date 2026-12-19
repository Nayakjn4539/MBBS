---
status: pending
tags: []
subject: Pediatrics
topic: Cns Diseases
up: 418
---

# Paraplegia and Quadriplegia

Paraplegia refers to the neurological weakness of the trunk and both lower limbs, whereas Quadriplegia denotes the weakness of all four limbs. These presentations are the result of lesions occurring at various anatomical levels of the nervous system, broadly categorised into Cerebral disorders, Spinal cord disorders, Peripheral nerve disorders (polyneuropathies), Neuromuscular junction disorders, and Muscle disorders. 

Determining the anatomical level of the lesion is critical. Cerebral disorders generally manifest with Upper motor neuron (UMN) signs, Spinal cord lesions can cause either UMN or Lower motor neuron (LMN) weakness depending on the exact site, while peripheral nerves, neuromuscular junction, and muscle disorders exhibit LMN signs.

> **Mnemonic:** To remember the anatomical localizations for paralysis, remember **C-SPIN**:
> **C**erebral 
> **S**pinal cord 
> **P**olyneuropathy 
> **I**nterface (Neuromuscular junction)
> **N**uscle (Muscle disorders)

> [!warning] Diagram Alert
> Flowchart demonstrating the approach to a child presenting with weakness, branching into UMN and LMN disorders, and further localizing to the anterior horn cell, peripheral nerves, neuromuscular junction, and muscles

### 1. Cerebral Disorders
Lesions in the cerebrum typically produce Upper motor neuron signs, including spasticity, brisk Deep tendon reflexes, and an extensor plantar response.

*   **[[Cerebral palsy]] (CP):** The most common chronic motor disability in childhood.
    *   ***Spastic quadriplegia:*** The most severe form, causing marked motor impairment of all four extremities. It is frequently caused by [[Perinatal asphyxia]] or Hypoxic ischemic encephalopathy. Often associated with Intellectual disability, [[Seizures]], and Pseudobulbar palsy.
    *   ***Spastic diplegia:*** Affects the lower limbs much more severely than the upper limbs. It is classically associated with Prematurity and Periventricular leukomalacia.
*   **Degenerative brain disorders:** These neurodegenerative conditions are usually progressive and cause a gradual decline in motor function, often leading to quadriplegia.
*   **[[Hydrocephalus]]:** Can compress motor pathways leading to bilateral weakness.

### 2. Spinal Cord Disorders
Spinal cord pathologies can cause either paraplegia or quadriplegia depending on whether the lesion is below or above the cervical spine. Reflexes are characteristically lost precisely at the level of the lesion. Acute destructive lesions can induce [[Spinal shock]], presenting initially as complete flaccid paralysis below the lesion level before spasticity sets in.

#### Acute Spinal Cord Lesions
*   **Transverse myelitis:** An acute demyelinating condition that presents with sudden, symmetrical leg weakness, loss of reflexes, and loss of sensation below a specific spinal level. It is strongly associated with Bladder dysfunction and Bowel dysfunction. 
*   **Trauma and Hematomyelia:** Direct physical injury or hemorrhage within the spinal cord.
*   **Acute infarction of the cord:** Interruption of vascular supply (e.g., anterior spinal artery syndrome).
*   **Infections and Inflammations:** [[Poliomyelitis]], Epidural abscess, Encephalomyelitis, and Herpes zoster myelitis. 
*   **Lupus myelopathy:** Spinal cord involvement secondary to [[Systemic lupus erythematosus]].

#### Chronic Progressive Cord Lesions
*   **Malformations:** Chiari malformation, Meningomyelocele, Tethered cord (e.g., Diastematomyelia), and Atlantoaxial dislocation.
*   **Spinal cord tumors:** Such as [[Astrocytoma]], [[Ependymoma]], [[Ewing sarcoma]], [[Neuroblastoma]], and [[Metastasis]].
*   **[[Spinal muscular atrophy]] (SMA):** A genetic disorder causing degeneration of the Anterior horn cells. Type 1 presents soon after birth with flaccid quadriplegia, profound hypotonia, and absent reflexes.
*   **Other Chronic Lesions:** [[Syringomyelia]], Tuberculosis of the spine, Familial spastic paraplegia, and Adrenomyeloneuropathy.

### 3. Polyneuropathy (Peripheral Nerve Disorders)
Polyneuropathies cause LMN-type weakness, characterized by flaccidity, absent reflexes, and eventual muscle atrophy.

*   **Guillain-BarrÃ© syndrome (GBS):** The most common acquired polyneuropathy causing [[Acute flaccid paralysis]]. It is a postinfectious, immune-mediated disorder presenting with acute, symmetrical ascending paralysis and early, complete loss of Deep tendon reflexes. It can dangerously involve thoracic muscles, leading to Respiratory insufficiency.
*   **Hereditary motor sensory neuropathies:** (e.g., [[Charcot-Marie-Tooth disease]]). Unlike GBS, these are typically chronic and slowly progressive.

### 4. Neuromuscular Junction Disorders
Disorders at the interface between the nerve and muscle cause pure motor syndromes with a characteristic pattern of fatigability.

*   **[[Myasthenia gravis]]:** An autoimmune condition (often involving antibodies against [[Acetylcholine receptors]]) that typically presents with ptosis and extraocular weakness that worsens later in the day. It can progress to generalized weakness and quadriplegia. A Repetitive nerve stimulation test reveals a decremental response.
*   **Botulism:** Toxin-mediated blockade of acetylcholine release, leading to descending flaccid paralysis. 

### 5. Muscular Weakness & Pseudoparalysis
For completeness, profound muscle disease or pain can mimic paraplegia/quadriplegia.
*   **Muscle Disorders:** Conditions like [[Muscular dystrophies]] (e.g., Duchenne) and Myopathy cause proximal weakness, but deep tendon reflexes are usually preserved until late in the disease.
*   **Pseudoparalysis:** Apparent paralysis due to extreme pain upon movement. Causes include Infections Of Bone, surgical interventions, Fractures, and Myositis.

### Summary of Causes by Anatomical Location

| Anatomical Level | Key Clinical Characteristics | Primary Examples |
| :--- | :--- | :--- |
| **Cerebral disorders** | UMN signs, altered consciousness, seizures, cognitive impairment | Cerebral palsy, Hydrocephalus, Degenerative brain disorders |
| **Spinal cord disorders** | Sensory level, bowel/bladder dysfunction, UMN/LMN mix, spinal shock | Transverse myelitis, Spinal cord tumors, Spinal muscular atrophy, Trauma |
| **Polyneuropathy** | LMN signs, distal to proximal ascending weakness, areflexia, sensory changes | Guillain-BarrÃ© syndrome, Charcot-Marie-Tooth disease |
| **Neuromuscular junction disorders** | Fatigable weakness, diurnal variation, ocular/bulbar involvement | Myasthenia gravis, Botulism |
| **Muscle disorders** | Proximal weakness, preserved reflexes initially | Muscular dystrophies, Myopathy |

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
